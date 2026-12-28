# Week 3: Letting an LLM write the reward

For two weeks you've been the one writing rewards, and you've seen how easy it is to get them wrong. This week the LLM writes them. You'll build a small version of the loop from the Eureka paper: ask for reward code, train a robot with it, measure what happened, and show the results back to the LLM.

About 5 to 7 hours. Due Sunday 11:59 PM. To submit, push your work to a `week3/` folder in your own public GitHub repo, then [open a new issue here](https://github.com/NileshRanjan404/Eureka-lite-WiDS/issues/new?template=week-submission.md) with your repo link and put 3 in the Week field.

You need a Gemini API key this week. It's free: go to [Google AI Studio](https://aistudio.google.com/apikey), sign in and click Create API key. Do this on day one so you're not stuck later. **Never push your key to GitHub.** On Colab, store it as a secret (the key icon on the left). If you really can't get a key, every notebook has an offline switch, so you can still finish everything.

## What to read / watch

Start with [Notes.md](./Notes.md), a short summary of the week. After that:

**The paper and what it does**
- [Eureka project page](https://eureka-research.github.io/). Watch the overview video under "Eureka Components", and read the three short sections on environment as context, parallel reward evaluation and reward reflection. Those three ideas are the whole algorithm.
- [The Eureka paper](https://arxiv.org/abs/2310.12931). Read the abstract, the introduction, and section 3 (the method). Skip the appendix for now, except the example prompts if you're curious.
- [Eureka code on GitHub](https://github.com/eureka-research/Eureka). Look in `eureka/utils/prompts`, those are the exact prompts they use.

**Why rewards go wrong (a reminder of why we're doing this)**
- [Faulty reward functions in the wild](https://openai.com/index/faulty-reward-functions/), the boat that circles forever to collect points
- [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/), a short post with many more examples

**Talking to an LLM through an API**
- [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart)
- [Gemini prompting strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies). Read the parts on being specific and giving the format you want.
- [OpenAI's prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering). It's about their models, but most of the advice carries over.

## Notebooks

Open these in Colab and run every cell, in order.

- [05_llm_writes_rewards.ipynb](./05_llm_writes_rewards.ipynb): the reward function format, the prompt, getting the code out of the answer, and catching bad code before training
- [06_eureka_loop.ipynb](./06_eureka_loop.ipynb): training with the LLM's rewards, measuring fitness, writing the feedback, and running the whole loop on Hopper (about 8 minutes)

## Assignment

[Assignment_3.ipynb](./Assignment_3.ipynb) has the same format as last time: starter code, `# YOUR CODE HERE`, and a test cell under each question that prints ✅.

- **Part A (Q1 to Q7):** write the pieces of the loop yourself: pulling the code out of an answer, turning it into a function, the prompt, the reward reflection text, the reward wrapper, picking the best candidate, and the loop. The tests use a fake LLM and a fake trainer, so they run in seconds.
- **Part B (Q8 and Q9):** run your loop on Hopper with a real LLM and write about what you saw.

Part A is mostly short functions, and each question has a hint. Part B needs about 10 minutes of training time, so start it with some time left.

## Before you move on

You should be able to explain why we measure fitness separately from the reward, what goes into the feedback and why, and what can go wrong between "the LLM sent some code" and "we have a trained robot". Next week is the final project, where you'll use all of this on a task you choose.

If you get stuck, post in the group with what you tried, the error, and a screenshot.
