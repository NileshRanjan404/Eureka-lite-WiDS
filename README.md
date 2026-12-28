# Eureka-lite

WiDS 6.0 project, mentored by Nilesh Ranjan Bharti (IIT Bombay, Metallurgy, 2nd year).

If you've ever trained an RL agent, you know the annoying part usually isn't the algorithm, it's writing the reward. You write something that looks reasonable, the robot finds a loophole (my favourite: a hopper that just falls forward, because that also counts as moving ahead), you patch it, and then it finds another one.

In 2023 NVIDIA put out a paper called [Eureka](https://arxiv.org/abs/2310.12931) where an LLM writes the reward code itself, looks at how training went, and rewrites it. This project is a small version of that. We'll start from the basics of RL, train some MuJoCo robots, and then try to get an LLM to do the reward writing for us.

Everything runs on Google Colab, so you don't need a robot or your own GPU.

## How the 4 weeks go

- **Week 1:** RL basics. You write Q-learning yourself, then break a robot on purpose with a bad reward.
- **Week 2:** PPO on MuJoCo robots (Reacher, Hopper, Ant) using Stable-Baselines3. Learning to read training curves and figure out when the reward is the problem.
- **Week 3:** The Eureka-style loop. Prompt an LLM with the environment code, run the reward it writes, train, feed the results back, repeat.
- **Week 4:** Final project, no new teaching. You pick a track (a tool around the loop, your own robot, hunting reward hacks, or a ROS 2 node), build it in your own repo, compare it against a hand-written reward, and record a demo video of at least 2 minutes.

All four weeks are up now. Each week's folder has its own README with the schedule and what to submit.

## How it works

Every week has some videos and reading, a couple of notebooks to go through, and an assignment with tests built into the notebook so you can check your own answers. Plan for about 5 to 7 hours a week for Weeks 1 to 3, and more like 15 to 20 for the Week 4 project. We'll have a call once a week for doubts.

You'll submit by pushing your notebooks to your own GitHub repo, one folder per week, and opening a submission issue here. Week 4 is a project, so you link your project repo instead.

## What you need

- A Google account for Colab
- A GitHub account
- A free Gemini API key, but only from Week 3

## Links

- [Eureka paper](https://arxiv.org/abs/2310.12931) (Ma et al., ICLR 2024)
- [DrEureka](https://arxiv.org/abs/2406.01967), the follow-up on sim-to-real
- [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html), the free RL book
- [Gymnasium](https://gymnasium.farama.org/), [Stable-Baselines3](https://stable-baselines3.readthedocs.io/), [MuJoCo](https://mujoco.readthedocs.io/)
