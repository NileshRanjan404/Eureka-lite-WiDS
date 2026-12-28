# Repo checklist

Before you submit, go through this with the repo open in a private window (not logged in), like a stranger would see it.

**The README (the most important file)**
- [ ] The top has a one-paragraph summary: the task, the question, the result
- [ ] The link to your demo video (at least 2 minutes) is at the very top, and it works when you open it in a private window
- [ ] A screenshot or two of the tool running, and a picture of the hand-written and the LLM-written robots
- [ ] The results table has the numbers for each seed, plus the mean and the spread
- [ ] There's a plot, with labelled axes
- [ ] A "what I found" section says what the data supports and what it doesn't
- [ ] A "what went wrong / limitations" section: short training, few seeds, noise, anything you'd do differently
- [ ] A "how to run" section that works. Test it in a fresh Colab or a fresh environment

**The code**
- [ ] A `requirements.txt` (or the install line at the top of the notebook)
- [ ] The fitness function is in its own clearly named place, and the README explains it
- [ ] The tool starts with one command that is written in the README, and a small example config that runs in a few minutes
- [ ] Both reward functions (hand-written and the best LLM one) are saved as readable `.py` files
- [ ] Seeds are set, and listed in the README
- [ ] Settings (steps, seeds, rounds, samples per round, the LLM name) are written down in one place
- [ ] No unused scratch files, no half-finished notebooks, no giant files

**The results**
- [ ] Raw results are saved (`results.json` or similar), not only the plot
- [ ] The history of the loop (every candidate and what happened to it) is saved
- [ ] The failed candidates and why they failed are mentioned

**Safety**
- [ ] No API key anywhere. Search the repo for `AIza` and for the word `key`. If a key was ever pushed, make a new one: deleting the file doesn't remove it from the history

**A good folder layout (a suggestion)**
```
my-project/
  README.md
  requirements.txt
  src/            # your code
  notebooks/      # if you use any
  results/        # results.json, history.json, plots
  media/          # screenshots and pictures for the README
```
