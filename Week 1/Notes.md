# Week 1 notes

These are short notes to read alongside the videos. They're a summary, so check the links in the [Week 1 README](./README.md) if something doesn't click.

## The RL loop

An agent acts in an environment. Every step, it sees a state, picks an action, and gets back a reward and the next state.

```
agent --- action ---> environment
  ^                        |
  +--- state, reward ------+
```

Nobody tells the agent which action was right. All it gets is the reward, and it has to work out which of its actions led to it.

In FrozenLake, for example, the state is which square you're on, the actions are left/down/right/up, and the reward is +1 only when you reach the goal.

## Return and gamma

The agent doesn't just want the biggest reward right now, it wants the biggest total over time. That total is the return:

```
G = r1 + gamma*r2 + gamma^2*r3 + ...
```

Gamma is between 0 and 1. Close to 0 means the agent only cares about the next reward. Close to 1 means it plans far ahead. It also stops the sum from blowing up and makes sooner rewards worth a bit more than later ones.

## Policy and Q-values

A policy is just the rule the agent follows, i.e. which action to take in which state.

Q(s, a) is how good it is to take action `a` in state `s`, assuming you play well afterwards. If you know Q for everything, the best policy is easy: in each state, pick the action with the biggest Q.

## Q-learning

Keep a table Q[state][action], start it at zero, and update it after every step (s, a, r, s'):

```
target = r + gamma * max(Q[s'])
Q[s][a] = Q[s][a] + alpha * (target - Q[s][a])
```

Alpha is the learning rate, i.e. how far you move toward the target each time.

One thing that trips people up: if s' is a terminal state, there is no future, so the target is just `r`. Forgetting this is a really common bug.

Q-learning uses the max over the next actions, no matter what the agent actually does next. That makes it off-policy. SARSA is the same except it uses the action the agent actually takes next, `target = r + gamma * Q[s'][a']`, so it's on-policy.

## Exploration

If the agent always picks the best-looking action, it can miss better ones. Epsilon-greedy handles this: with probability epsilon pick a random action, otherwise pick the best one. We usually start epsilon high and decay it as training goes on. If epsilon is always 0 the agent can get stuck, and if it's always 1 it never uses what it learned.

## Why the reward matters so much

The agent doesn't know what you meant, only what you rewarded. It will find the easiest way to collect reward, even if that's not what you wanted. This is called reward hacking.

A classic example is OpenAI's boat race game. The agent got points for hitting targets, so it drove in circles hitting them again and again and never finished the race.

With robots, a small mistake in the reward can give you a robot that jitters, flails, or falls over on purpose. In this week's assignment, if you only reward the arm for getting close to the target, it ends up using a lot more motor effort than it needs to, because nothing told it not to.

## Why this project exists

Writing a good reward for a real robot, with lots of joints and a balance between speed, energy and staying upright, takes a lot of trial and error. The Eureka paper asks whether an LLM can write the reward code and then improve it by looking at the training results. That's what weeks 2 to 4 build towards.

## Quick glossary

- **State:** what the agent sees right now
- **Action:** what it can do
- **Reward:** the immediate feedback number
- **Return:** total (discounted) future reward
- **Gamma:** discount factor
- **Alpha:** learning rate
- **Epsilon:** chance of taking a random action
- **Policy:** the agent's rule for picking actions
- **Episode:** one run from start to the end
- **Reward hacking:** getting a high reward by exploiting a flaw instead of doing the intended task
