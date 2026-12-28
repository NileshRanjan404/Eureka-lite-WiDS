# Toolbox

Short notes for the parts of the project that we haven't covered in the weeks. Each snippet here has been run, but they are starting points, so change them. Official docs are always the better reference.

## 1. A tool you can run from the command line

A program with a config file is the simplest "tool". Settings live in a file, so a run can be repeated and written up.

```python
import json, argparse

p = argparse.ArgumentParser()
p.add_argument("--config", default="config.json")
p.add_argument("--steps", type=int, default=None)      # override one setting from the command line
args = p.parse_args()

cfg = json.load(open(args.config))
if args.steps is not None:
    cfg["steps"] = args.steps
```

`config.json`:
```json
{"env_id": "Walker2d-v5", "steps": 100000, "seeds": [0, 1, 2], "n_iters": 3, "k": 4}
```

Run it with `python run.py --config config.json --steps 20000`. Keep a small config that finishes in a few minutes for quick tests, and the real one for the final runs.

## 2. Save results as you go

Colab can disconnect in the middle of a long run. Write each result to a file the moment you have it, one JSON per line:

```python
import json, os
os.makedirs("results", exist_ok=True)

def save_result(record, path="results/history.jsonl"):
    with open(path, "a") as f:
        f.write(json.dumps(record) + "\n")

save_result({"iter": 0, "fitness": 1.5, "error": None})
```

Read it back with `[json.loads(l) for l in open("results/history.jsonl")]`. On Colab, mount Drive and save there, or download the files before you close the tab.

## 3. A dashboard

[Streamlit](https://docs.streamlit.io/get-started/fundamentals/main-concepts) turns a python script into a web page. `pip install streamlit`, save this as `app.py`, and run `streamlit run app.py`.

```python
import streamlit as st
import json, os

st.title("Eureka-lite")
task = st.text_area("Task for the robot", "Make the walker go forward as far as it can without falling.")
k = st.slider("Candidates per round", 1, 6, 3)
if st.button("Run the loop"):
    status = st.empty()
    bar = st.progress(0.0)
    for i in range(k):
        status.write(f"training candidate {i + 1} of {k} ...")   # replace with your real training call
        bar.progress((i + 1) / k)
    st.success("done")
if os.path.exists("results/history.jsonl"):
    rows = [json.loads(l) for l in open("results/history.jsonl")]
    st.dataframe(rows)
```

Things to know:
- Streamlit reruns your whole script every time you click something. Keep results in files or in `st.session_state`, not in plain variables.
- Training blocks the page while it runs. For a demo, a good approach is to start the run and also have a finished run saved that the page can show straight away.
- It runs on your own computer. For a notebook on Colab, [Gradio](https://www.gradio.app/guides/quickstart) is easier, because it can give you a shareable link from inside the notebook.

## 4. A different robot body

The Gymnasium MuJoCo environments take an `xml_file` argument. The robot is described in an XML file that ships with Gymnasium. Copy one, edit it, and pass the path.

```python
import gymnasium, os
assets = os.path.join(os.path.dirname(gymnasium.__file__), "envs", "mujoco", "assets")
print(os.listdir(assets))              # for example walker2d_v5.xml, half_cheetah.xml, hopper.xml

txt = open(os.path.join(assets, "walker2d_v5.xml")).read()
txt = txt.replace("<option ", '<option gravity="0 0 -5" ', 1)     # weaker gravity
open("my_walker.xml", "w").write(txt)

import gymnasium as gym
env = gym.make("Walker2d-v5", xml_file="my_walker.xml")
print(env.unwrapped.model.opt.gravity)
```

Other things you can change in the XML: the size and mass of a body, the `gear` of a motor (how strong it is), joint ranges, friction on a geom. The [MuJoCo XML reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html) lists every option, but it's huge, so search it for the word you need instead of reading it.

If you change the robot, tell the LLM in the description, and check that the observation and action sizes still match.

Some environments also take other arguments, for example the health limits of Walker2d. The page of each environment in the [Gymnasium MuJoCo docs](https://gymnasium.farama.org/environments/mujoco/) lists them. You can pass them in `cfg["env_kwargs"]` in `eureka_utils.py`.

## 5. A results plot with the seeds shown

```python
import numpy as np
import matplotlib.pyplot as plt

results = {"hand-written": [2.1, 1.7, 2.4], "LLM-written": [2.9, 1.2, 3.3]}   # fitness per seed
names = list(results)
fig, ax = plt.subplots(figsize=(5, 3.5))
ax.bar(names, [np.mean(results[n]) for n in names], yerr=[np.std(results[n]) for n in names],
       capsize=6, color=["tab:gray", "tab:blue"])
for i, n in enumerate(names):
    ax.scatter([i] * len(results[n]), results[n], color="black", zorder=3)   # one dot per seed
ax.set_ylabel("fitness")
fig.savefig("results/comparison.png", dpi=150, bbox_inches="tight")
```

The dots matter. A bar with an error bar hides how few runs there are, and the dots show it.

## 6. Recording the demo

Record your screen while the project runs, and talk while you do it.

- **Mac:** press Cmd + Shift + 5, choose "Record Selected Portion" or the whole screen, and under Options choose your microphone
- **Windows:** Win + G opens the Xbox Game Bar, which can record a window. [OBS Studio](https://obsproject.com/) is better if you need to record the whole screen
- **Linux:** OBS Studio
- A browser tab on Colab or Streamlit is easiest to record with one of the above, at a normal window size. Make the text bigger (Ctrl or Cmd and +) so it can be read in the video

Practice once first. Close other windows, notifications and anything private. Say what you're about to show before you show it.

**Training takes a long time, a video can't.** Record the training, then speed that part up. With ffmpeg, 4 times faster and without sound:

```
ffmpeg -i training.mp4 -filter:v "setpts=0.25*PTS" -an training_fast.mp4
```

Any video editor can do the same (CapCut, iMovie, DaVinci Resolve). Put a text on the screen when a part is sped up, so nobody thinks that it's real time.

To render the robot itself to a file, `record_clip` in `eureka_utils.py` writes an .mp4 of a trained policy. On Colab, run `%env MUJOCO_GL=egl` before importing gymnasium, and `pip install imageio-ffmpeg`.

## 7. Time and compute

- A training run on Colab's free CPU does around 700 to 1000 steps per second for these robots. 100k steps is about 2 minutes, 1M steps is about 20.
- Count your runs before you start. The loop (rounds times candidates), plus the final comparison (2 rewards times seeds), is your budget. Write it down, multiply by the time per run, and see if it fits in your week
- Test everything with tiny settings first (5k steps), and only then use the real ones
- The free Gemini quota is per minute and per day. If you hit it, the helper code waits and retries, so a run is just slower
- Use `nohup python run.py > log.txt &` to keep a run going on your own computer after you close the terminal
