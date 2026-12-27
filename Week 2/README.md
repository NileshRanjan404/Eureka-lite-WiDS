# Week 2: Teaching a robot with PPO

Last week the agent kept a table of numbers. A robot arm has continuous joint angles, so a table doesn't work any more. This week the policy becomes a neural network, and we train it with PPO, the algorithm behind most robot learning in simulation (it's what the Eureka paper uses too).

About 5 to 7 hours. Due Sunday 11:59 PM. You have one week to finish all of the assignment (every question, Part A and Part B), so don't leave it for the last night. To submit, push your work to a `week2/` folder in your own public GitHub repo, then [open a new issue here](https://github.com/NileshRanjan404/Eureka-lite-WiDS/issues/new?template=week-submission.md) with your repo link and put 2 in the Week field.

## What to read / watch

If you're short on time, read [Notes.md](./Notes.md) first. It's a short written summary of the whole week. After that, pick whichever you like, video or text. They cover the same stuff.

**Policy gradients (why we learn the policy directly)**
- Video: [David Silver, Lecture 7: Policy Gradient](https://www.youtube.com/watch?v=KHZVXao4qXs)
- Text: [OpenAI Spinning Up, Intro to RL part 3: policy optimization](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html)
- Text: [Hugging Face Deep RL course, Unit 4](https://huggingface.co/learn/deep-rl-course/unit4/introduction)

**Advantages and GAE**
- Text: the same [Spinning Up intro part 3](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html) has a short part on the advantage function, under "Other Forms of the Policy Gradient"
- Text: [Generalized Advantage Estimation paper](https://arxiv.org/abs/1506.02438), only the intro and section 3. You don't need the proofs.

**PPO**
- Video: [Hugging Face Deep RL course, Unit 8 (PPO)](https://huggingface.co/learn/deep-rl-course/unit8/introduction) has a video for each part
- Video: [An Introduction to Proximal Policy Optimization (PPO), Udacity Deep RL](https://www.youtube.com/watch?v=vQ_ifavFBkI). About 14 minutes, covers the advantage and the clipped objective.
- Text: [Spinning Up, PPO](https://spinningup.openai.com/en/latest/algorithms/ppo.html)
- Text: [The PPO paper](https://arxiv.org/abs/1707.06347). Section 3 is the part that matters, it's about one page.
- Text, if you want more detail: [The 37 implementation details of PPO](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/)

**The robots and the library**
- Text: [Stable-Baselines3, PPO](https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html)
- Text: [Gymnasium, Reacher](https://gymnasium.farama.org/environments/mujoco/reacher/) and [Hopper](https://gymnasium.farama.org/environments/mujoco/hopper/). Read the reward section on both. It tells you exactly what the reward is made of.

## Notebooks

Open these in Colab and run every cell. Change things and see what breaks.

- [03_policy_gradients.ipynb](./03_policy_gradients.ipynb): REINFORCE on CartPole, written by hand in PyTorch
- [04_ppo_on_mujoco.ipynb](./04_ppo_on_mujoco.ipynb): PPO from Stable-Baselines3 on Reacher and Hopper

## Assignment

[Assignment_2.ipynb](./Assignment_2.ipynb) has starter code with `# YOUR CODE HERE` cells. Each answer has a test cell under it, and if it prints a ✅ you're good. Most questions come with a skeleton and a hint, so you only fill in a few lines each time. Read the comments in the code, they say what each line should do.

- **Part A (Q1 to Q8):** build the main pieces of PPO yourself: reward-to-go, advantage normalisation, GAE, a Gaussian policy, the clipped loss, a rollout collector and the update step. Then a given cell trains your own PPO on Reacher, so you see your own code learn something.
- **Part B (Q9 to Q11):** write a reward wrapper for the Hopper robot, train it under three different reward weightings, and look at what it learns.
- **Bonus:** how the clip range changes learning.

Write your answers to the written question in the notebook itself. Q11 is marked on your own numbers, so run the training cell and use what it prints.

## Before you move on

You should be able to explain, without looking, what the advantage is, why PPO clips the ratio, and what GAE's lambda trades off. All the Part A tests should pass. And you should have seen with your own eyes a robot find a way to get reward without doing what you wanted, because that is exactly what we use an LLM to fix in Week 3.

If you get stuck, post in the group with what you tried, the error, and a screenshot.
