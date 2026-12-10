# Week 1: How a robot learns, and how rewards go wrong

An RL agent only ever sees one thing: a number called the reward. This week you'll build an agent that learns from that number, and then watch a robot exploit a badly written one. That problem is what the rest of the project is about.

About 5 to 7 hours. Due Sunday 11:59 PM. You have one week to finish all of the assignment (every question, Part A and Part B), so don't leave it for the last night. To submit, push your work to a `week1/` folder in your own public GitHub repo, then [open a new issue here](https://github.com/NileshRanjan404/Eureka-lite-WiDS/issues/new?template=week-submission.md) with your repo link.

## Before you start: Jupyter and Colab

All the notebooks in this repo are Jupyter notebooks. If you haven't used one before, these videos explain how it works:

- [Corey Schafer's Jupyter tutorial](https://www.youtube.com/results?search_query=Corey+Schafer+Jupyter+Notebook+Tutorial+Introduction+Setup+and+Walkthrough)
- [Rob Mulla's Jupyter guide](https://www.youtube.com/results?search_query=Rob+Mulla+Jupyter+Notebook+Complete+Beginner+Guide+Google+Colab+Kaggle)

You don't need to install anything. You can run the notebooks in [Google Colab](https://colab.research.google.com/), right in your browser. Open Colab, go to File > Open notebook > GitHub, paste this repo's link and pick the notebook. Here's a short video on how to use Colab:

- [Google Colab tutorial for beginners](https://www.youtube.com/results?search_query=Google+Colab+Tutorial+for+Beginners+Get+Started+with+Google+Colab+Doga+Ozgon)

Colab resets if you leave it idle for a while, so if something stops working, just run the cells again from the top. To keep your changes, use File > Save a copy in Drive.

## What to read / watch

If you're short on time, read [Notes.md](./Notes.md) first. It's a short written summary of the whole week. After that, pick whichever you like, video or text. They cover the same stuff.

**What is RL (agent, environment, reward, return)**
- Video: [David Silver, Lecture 1](https://www.youtube.com/watch?v=2pWv7GOvuf0)
- Text: [Sutton & Barto, chapter 1](http://incompleteideas.net/book/the-book-2nd.html)
- Text: [Hugging Face Deep RL course, Unit 1](https://huggingface.co/learn/deep-rl-course/unit1/introduction)

**Q-learning and exploration**
- Video: the "Reinforcement Learning, by the Book" series on the [Mutual Information](https://www.youtube.com/@Mutual_Information) channel. Start with the first video, then the one on TD learning and Q-learning.
- Text: [Hugging Face Deep RL course, Unit 2](https://huggingface.co/learn/deep-rl-course/unit2/introduction)
- Text: Sutton & Barto, sections 6.4 and 6.5 (SARSA and Q-learning)

**Gymnasium**
- Text: [Gymnasium basic usage](https://gymnasium.farama.org/introduction/basic_usage/)

**Reward hacking**
- Video: [Robert Miles, "Reward Hacking" (Concrete Problems in AI Safety, part 3)](https://www.youtube.com/results?search_query=Robert+Miles+Reward+Hacking+Concrete+Problems+in+AI+Safety+Part+3). It's about 7 minutes.
- Text: [OpenAI, Faulty Reward Functions in the Wild](https://openai.com/index/faulty-reward-functions/)
- Text: the abstract and intro of the [Eureka paper](https://arxiv.org/abs/2310.12931), just to see where we're going

## Notebooks

Open these in Colab and run every cell. Change things and see what breaks.

- [01_gymnasium_and_mdps.ipynb](./01_gymnasium_and_mdps.ipynb): the Gymnasium API, a random agent on FrozenLake, returns and the discount factor
- [02_q_learning.ipynb](./02_q_learning.ipynb): Q-learning end to end

## Assignment

[Assignment_1.ipynb](./Assignment_1.ipynb) has starter code with `# YOUR CODE HERE` cells. Each answer has a test cell under it, and if it prints a ✅ you're good.

- **Part A (Q1 to Q9):** write Q-learning and SARSA from scratch in NumPy, then solve FrozenLake and Taxi.
- **Part B (Q10 to Q12):** write reward wrappers for a MuJoCo arm (`Reacher-v5`), train it with two different rewards, and compare what it does.
- **Bonus:** Double Q-learning.

To submit, put your finished notebook in a `week1/` folder in your own GitHub repo. Write your answers to the written questions in the notebook itself.

## Before you move on

You should be able to explain state, action, reward and return without looking. You should know what epsilon does in epsilon-greedy and why we decay it. All the Part A tests should pass. And you should be able to say, in a couple of sentences, why writing a reward is harder than it looks.

If you get stuck, post in the group with what you tried, the error, and a screenshot.
