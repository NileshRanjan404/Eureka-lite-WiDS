# Week 2 notes

Short notes to read alongside the videos. If something doesn't click, check the links in the [Week 2 README](./README.md).

## Why not just use Q-learning?

Q-learning stores a value for every (state, action). That works for a 4x4 grid. A robot has joint angles and velocities that are real numbers, and the actions (motor torques) are real numbers too. There are infinitely many states and actions, so there is no table to fill in.

The fix is to let a **neural network** be the policy. It takes the state in and gives the action out. Training means changing the network's weights so that the reward goes up.

## Policy gradient

Say the policy is a network with weights `theta`. For every step the agent takes, we know the return `G` that followed. The policy gradient says:

```
change theta in the direction of   grad log pi(a|s) * G
```

In plain words: if an action was followed by a big return, make that action more likely. If it was followed by a small return, make it less likely. REINFORCE is exactly this, and you write it in notebook 03.

Two things make this noisy:
- `G` for one episode is a very noisy number.
- You can only use each batch of data once.

## Reward-to-go

Action at step `t` can't have caused the rewards before step `t`. So we use the return from `t` onward, not the whole episode:

```
G_t = r_t + gamma*r_{t+1} + gamma^2*r_{t+2} + ... (until the episode ends)
```

Rollouts hold many episodes back to back, so you have to reset this at episode boundaries (Q1).

## Baseline, critic, advantage

If every return is big and positive, "make everything more likely" doesn't tell the agent much. So we subtract a baseline `V(s)`, a guess of how good the state already was:

```
advantage  A = G - V(s)
```

`A > 0` means the action was better than usual. `A < 0` means worse than usual. The network that predicts `V(s)` is called the **critic**. The policy is the **actor**. PPO is an actor-critic method.

The critic is trained to predict the returns (a simple squared error).

Normalising the advantages in each batch (mean 0, std 1) makes training much more stable (Q2).

## GAE

You can estimate the advantage in two extremes:
- one step: `delta_t = r_t + gamma*V(s_{t+1}) - V(s_t)`. Low noise, but it trusts the critic, so it is biased if the critic is bad.
- the full return minus `V`. Unbiased, but very noisy.

Generalised Advantage Estimation mixes them with a number `lambda` between 0 and 1:

```
A_t = delta_t + gamma*lambda*A_{t+1}
```

`lambda = 0` is the one-step version, `lambda = 1` is the full return. People usually use 0.95. You compute it backwards through the rollout (Q3).

Two details that cause lots of bugs:
- when an episode ends, there is no next state, so the bootstrap `V(s_{t+1})` must be switched off
- when a rollout is cut off in the middle of an episode, you *do* bootstrap from the critic's value of the last state

(To keep it simple we treat "terminated" and "truncated" the same way. Real implementations treat time-limit truncation more carefully.)

## Gaussian policy for continuous actions

The network outputs a mean for each action dimension, and there is a learned `log_std` too. To act, you sample `mean + std * noise`. To train, you need `log pi(a|s)`, the log-probability of the action you took:

```
log pi = sum over dims of [ -0.5*((a - mu)/sigma)^2 - log(sigma) - 0.5*log(2*pi) ]
```

The entropy of the Gaussian measures how random the policy is. A bit of extra entropy bonus keeps the robot exploring instead of locking into one habit.

## PPO

The problem with a plain policy gradient: if you take one step that is too big, the policy can get much worse, and then all your future data comes from that worse policy.

PPO's idea: after collecting a batch, compare the **new** policy with the **old** one that collected the data:

```
ratio = pi_new(a|s) / pi_old(a|s)
```

and use the clipped objective:

```
L = min( ratio * A ,  clip(ratio, 1-eps, 1+eps) * A )
```

- If `A > 0` and the ratio is already above `1 + eps`, the clipped term wins and the gradient is zero. We have already made that action more likely enough.
- If `A < 0` and the ratio is below `1 - eps`, same thing.
- If the policy has moved in the *wrong* direction, `min` picks the unclipped term so it can still fix the mistake.

`eps` is usually 0.2. Because of this clipping, you can safely reuse the same batch for several epochs, which is what makes PPO efficient.

The full loss adds the critic's squared error, and subtracts a small multiple of the entropy.

## One PPO iteration

1. run the current policy for `n_steps` steps and store everything (obs, actions, log-probs, rewards, dones, values)
2. compute the advantages with GAE and the returns for the critic
3. for a few epochs, split the data into minibatches and take gradient steps on the clipped loss
4. throw the data away and go back to 1

## Stable-Baselines3 settings you will meet

`n_steps` is how long each rollout is. `batch_size` is the minibatch size. `n_epochs` is how many passes over a rollout. `learning_rate`, `gamma`, `gae_lambda`, `clip_range` and `ent_coef` are what they sound like. The defaults are fine for Reacher and Hopper.

## The robots

**Reacher-v5**: a two-joint arm must touch a target. The reward each step is `-(distance to target) - sum(action^2)`. Random actions get around -43 per episode. PPO trained for 100k steps gets around -9, and a bit more training gets closer to -5.

**Hopper-v5**: a one-legged robot. The reward each step is `forward velocity + 1 (for not having fallen) - 0.001*sum(action^2)`. The episode ends when it falls.

Look at that Hopper reward again. There are three terms and someone picked their weights. If the "not fallen" bonus is too big, standing still forever is a great strategy. If it is too small, falling early can look fine. This is **reward hacking**, and in Part B you will see it on your own machine.

## Glossary

- **Rollout**: a chunk of experience collected with the current policy
- **Actor / critic**: the policy network / the value network
- **Advantage**: how much better an action was than the critic expected
- **GAE**: the standard way to compute advantages, with a lambda knob
- **Ratio**: new policy probability divided by old policy probability for the same action
- **Clipping**: capping how much the ratio can help the objective, so updates stay small
- **Entropy bonus**: a small reward for staying random, to keep exploring
