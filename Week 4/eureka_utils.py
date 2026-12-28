"""Helpers for the Eureka-lite project. This is the Week 3 code, collected in one file and made a bit more general.

You don't have to use it. You can copy parts, rewrite parts, or start from nothing. Read it first, since the
comparison in your project is only as good as the code behind it.

What is in here
    extract_code, build_reward_fn   turn an LLM answer into a python function
    RewardWrapper                   swaps the environment reward for compute_reward(obs, action, info)
    check_reward_fn                 tries a reward on a few random steps before we spend minutes training
    build_prompt, make_feedback     the text we send to the LLM
    reflect                         turns training results into text for the LLM
    evaluate_fitness, train_and_eval  train PPO with a reward and measure fitness on the real task
    eureka_loop                     the loop: sample, train, measure, feed back
    make_gemini_llm                 a function llm(prompt) -> text for the Gemini API
    run_seeds                       train one reward under several seeds
    record_clip                     render a trained policy to a video file (.mp4) or a .gif

The task is described by a dictionary `cfg`:
    cfg = dict(
        env_id="Walker2d-v5",
        env_kwargs={},                        # passed to gym.make, for example {"xml_file": "my_robot.xml"}
        desc="...",                           # what obs and action mean, for the LLM
        task="...",                           # what the robot should do, for the LLM
        fitness_fn=lambda info, steps: info["x_position"],   # higher is better. Gets the last info of an episode
        fitness_name="x_position at the end of an episode",
    )

A minimal run:
    llm = make_gemini_llm(api_key)
    trainer = lambda fn: train_and_eval(fn, cfg, steps=100_000)[:2]
    best, history = eureka_loop(llm, trainer, build_prompt(cfg["desc"], cfg["task"]), n_iters=3, k=4)
"""
import re, math
import numpy as np
import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor


def make_env(cfg, **extra):
    return gym.make(cfg["env_id"], **cfg.get("env_kwargs", {}), **extra)


def extract_code(text):
    """Pull the python code out of an LLM answer."""
    blocks = re.findall(r"```(?:python|py)?[ \t]*\n(.*?)```", text, flags=re.DOTALL)
    if not blocks:
        return None
    for b in blocks:
        if "def compute_reward" in b:
            return b.strip()
    return blocks[0].strip()


def build_reward_fn(code):
    """Turn a string of code into a callable compute_reward function."""
    namespace = {"np": np, "numpy": np, "math": math}
    exec(code, namespace)
    fn = namespace.get("compute_reward")
    if fn is None or not callable(fn):
        raise ValueError("code does not define compute_reward")
    return fn


class RewardWrapper(gym.Wrapper):
    """Replaces the env reward with reward_fn(obs, action, info) -> (reward, components).
    The reward terms are logged in comp_log, and the env's own reward is kept in info["true_reward"]."""

    def __init__(self, env, reward_fn):
        super().__init__(env)
        self.reward_fn = reward_fn
        self.comp_log = {}

    def step(self, action):
        obs, true_reward, terminated, truncated, info = self.env.step(action)
        reward, comps = self.reward_fn(obs, action, info)
        reward = float(reward)
        for name, value in comps.items():
            self.comp_log.setdefault(name, []).append(float(value))
        info["true_reward"] = true_reward
        return obs, reward, terminated, truncated, info


def check_reward_fn(reward_fn, cfg):
    """Run the reward function on a few random steps. Raises an error if something is wrong with it."""
    env = make_env(cfg)
    obs, _ = env.reset(seed=0)
    for _ in range(5):
        action = env.action_space.sample()
        obs, _, term, trunc, info = env.step(action)
        out = reward_fn(obs, action, info)
        if not (isinstance(out, tuple) and len(out) == 2):
            raise ValueError("compute_reward must return (total_reward, components)")
        total, comps = out
        if not isinstance(comps, dict):
            raise ValueError("components must be a dict")
        if not np.isfinite(float(total)):
            raise ValueError("reward is NaN or infinite")
    env.close()


def build_prompt(env_description, task):
    return f"""You are a reward engineer for reinforcement learning. Write the reward function for a simulated robot.

Environment:
{env_description}

Task: {task}

Write a python function with exactly this signature:

def compute_reward(obs, action, info):
    ...
    return total_reward, components

Rules:
- obs and action are numpy arrays, info is a dict.
- You can use numpy as np and math. Do not import anything else.
- components is a dict that maps a short name to the value of each term. total_reward is the sum of the terms.
- Keep the numbers small: the reward per step should usually be between -5 and 5.
- Answer with one python code block and nothing else.
"""


def make_feedback(code, summary):
    return f"""Last time the best reward function was:

```python
{code}
```

After training a robot with it, this is what we saw:
{summary}

Write a better compute_reward. Look at the numbers above: if a term is tiny, or one term is much bigger than the rest, or the robot is not doing the task, change the terms or their weights. Same rules and same answer format as before."""


def pick_best(results):
    ok = [r for r in results if r is not None and r.get("fitness") is not None]
    if not ok:
        return None
    return max(ok, key=lambda r: r["fitness"])


def reflect(comp_log, fitness, ep_len, fitness_name):
    lines = ["Reward components during training (value per step):"]
    for name, values in comp_log.items():
        v = np.asarray(values, dtype=float)
        lines.append(f"  {name}: mean={v.mean():.3f}, min={v.min():.3f}, max={v.max():.3f}")
    lines.append(f"Fitness after training ({fitness_name}): {fitness:.3f}")
    lines.append(f"Average episode length after training: {ep_len:.0f} steps")
    return "\n".join(lines)


def evaluate_fitness(model, cfg, n_episodes=5):
    """Measured on the real env, with cfg["fitness_fn"](last_info, n_steps) at the end of each episode.
    Returns (mean fitness, mean episode length)."""
    env = make_env(cfg)
    scores, lengths = [], []
    for ep in range(n_episodes):
        obs, _ = env.reset(seed=100 + ep)
        done, steps, info = False, 0, {}
        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, _, term, trunc, info = env.step(action)
            steps += 1
            done = term or trunc
        scores.append(cfg["fitness_fn"](info, steps)); lengths.append(steps)
    env.close()
    return float(np.mean(scores)), float(np.mean(lengths))


def train_and_eval(reward_fn, cfg, steps, seed=0, return_model=False):
    """Train PPO with reward_fn and measure fitness.
    Returns (fitness, summary_text, env_reward_per_episode) and the model if return_model=True.
    The Monitor sits inside the wrapper, so the per-episode numbers are the environment's own reward,
    the same yardstick for every reward function."""
    check_reward_fn(reward_fn, cfg)
    env = RewardWrapper(Monitor(make_env(cfg)), reward_fn)
    model = PPO("MlpPolicy", env, seed=seed, verbose=0)
    model.learn(total_timesteps=steps)
    fitness, ep_len = evaluate_fitness(model, cfg)
    curve = env.env.get_episode_rewards()
    print(f"   trained (seed {seed}): fitness {fitness:.3f}, episode length {ep_len:.0f}")
    out = (fitness, reflect(env.comp_log, fitness, ep_len, cfg["fitness_name"]), curve)
    return out + (model,) if return_model else out


def eureka_loop(llm, trainer, base_prompt, n_iters=3, k=3):
    """llm(prompt) -> text. trainer(reward_fn) -> (fitness, summary). Returns (best, history)."""
    history, best = [], None
    prompt = base_prompt
    for it in range(n_iters):
        results = []
        for j in range(k):
            text = llm(prompt)
            code = extract_code(text)
            if code is None:
                results.append(dict(iter=it, code=None, fitness=None, summary=None, error="no code block in the answer"))
            else:
                try:
                    reward_fn = build_reward_fn(code)
                    fitness, summary = trainer(reward_fn)
                    results.append(dict(iter=it, code=code, fitness=fitness, summary=summary, error=None))
                except Exception as e:
                    results.append(dict(iter=it, code=code, fitness=None, summary=None, error=f"{type(e).__name__}: {e}"))
        history.extend(results)
        best = pick_best(([best] if best else []) + results)
        if best is not None:
            prompt = base_prompt + "\n\n" + make_feedback(best["code"], best["summary"])
    return best, history


def make_gemini_llm(api_key, models=("gemini-3.6-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite")):
    """Returns llm(prompt) -> text. Tries a few model names, because Google renames them often."""
    import time
    from google import genai
    client = genai.Client(api_key=api_key)
    state = {"model": None}

    def llm(prompt):
        names = [state["model"]] if state["model"] else list(models)
        last_error = None
        for name in names:
            for attempt in range(3):
                try:
                    reply = client.models.generate_content(model=name, contents=prompt)
                    state["model"] = name
                    return reply.text
                except Exception as e:
                    last_error = e
                    if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                        time.sleep(20)      # free tier is rate limited, wait and try again
                    else:
                        break               # wrong model name or other problem: try the next name
        raise last_error

    return llm


def run_seeds(reward_fn, cfg, steps, seeds=(0, 1, 2)):
    """Train the same reward under several seeds. Returns {"fits": [...], "curves": [...]}.
    A single seed can't tell you if one reward is really better than another."""
    fits, curves = [], []
    for s in seeds:
        f, _, curve = train_and_eval(reward_fn, cfg, steps, seed=s)
        fits.append(f); curves.append(curve)
    return {"fits": fits, "curves": curves}


def record_clip(model, cfg, filename, max_frames=500):
    """Render one episode of a trained policy to a file. Use .mp4 for video (pip install imageio-ffmpeg) or .gif.
    Needs offscreen rendering. On Colab run `%env MUJOCO_GL=egl` before importing gymnasium."""
    import imageio
    env = make_env(cfg, render_mode="rgb_array")
    obs, _ = env.reset(seed=0)
    frames, done = [], False
    while not done and len(frames) < max_frames:
        action, _ = model.predict(obs, deterministic=True)
        obs, _, term, trunc, _ = env.step(action)
        frames.append(env.render()); done = term or trunc
    imageio.mimsave(filename, frames, fps=30)
    return len(frames)
