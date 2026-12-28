# Week 3 notes

Short notes to read alongside the paper. If something doesn't click, check the links in the [Week 3 README](./README.md).

## The problem

Writing a reward by hand takes trial and error. You write something, train, watch the robot do something silly, fix the reward, train again. Each round costs you an hour, and it needs someone who knows the robot well.

Eureka's idea: an LLM that can write code can write the reward code. It doesn't get tired, and it can try many versions at once.

## The loop

1. **Environment as context.** The LLM can't see the simulator, so the prompt contains a description of it (the paper pastes the source code). The LLM needs to know what each number in `obs` means.
2. **Sample many rewards.** Ask the same prompt several times. The answers are different each time, because the LLM samples. Some will be bad, and a few will crash. That's fine, we only need one good one.
3. **Train with each one.** This is the slow part. The paper trains all of them in parallel on a GPU. We train for a short time, one after the other.
4. **Measure.** Not with the reward itself. See the next section.
5. **Reward reflection.** Write the results as text and add them to the prompt together with the best reward so far. Ask for a better one.
6. Go to 2.

## Fitness is not the reward

Any robot is happy with the reward it was trained on. A hopper trained to stand still and collect "alive" points scores great on its own reward. So we need a separate number that measures the real task, and we measure it the same way for every candidate. For Hopper, that's how far forward it got by the end of the episode.

The LLM never sees this function. It only sees the numbers we choose to write in the feedback. Someone still has to define fitness, and it should be something simple that is hard to cheat on.

## Reward reflection

If we just said "your reward scored 0.3", the LLM could only guess what to change. Reflection gives it more: for each term of the reward, the mean, the smallest and the largest value during training, plus the fitness and the episode length.

Some things you can read from that:
- a term with a mean near 0 does nothing, so maybe its weight is too small
- one term that is far bigger than the others will dominate what the robot learns
- a long episode length with a small fitness means the robot survives but doesn't do the task

The paper does this too, and it also reports how fitness changed over the course of training.

## Things that go wrong

- **The answer has no code block**, or has two, or has explanations around it. We search for the code block and ask for "one code block and nothing else" in the prompt.
- **The code crashes.** Wrong index into `obs`, a variable that doesn't exist, a wrong return type. We test it on a few random steps before training, and if it fails we save the error message.
- **The code runs but the reward is silly**, NaN, or huge. Huge rewards make PPO unstable, which is why the prompt asks for small numbers.
- **The reward can be hacked.** This is the same problem as before, now with a machine writing the reward. The LLM doesn't know about the loophole until it sees the robot exploit it in the summary.
- **Noise.** With a short training run and one seed, a difference between two rewards can be just luck. Don't read too much into a gap that is small.

## Why `exec` is OK here, and not in general

`exec(code)` runs any python it is given. We use it on code we requested from an LLM in our own notebook, and the worst case is a crash. In a real project, you would run LLM code in a sandbox, or at least in a separate process with limits, because an LLM could write a line that deletes files. Keep it in mind if you ever use this idea outside a notebook.

## Vocabulary

- **reward function:** the code that turns (obs, action) into a number each step
- **reward components:** the separate terms that add up to the reward
- **fitness:** our own score of how well the robot does the actual task
- **candidate:** one reward function from the LLM
- **round / iteration:** one go through "sample k candidates, train, measure, give feedback"
