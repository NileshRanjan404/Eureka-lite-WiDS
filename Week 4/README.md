# Week 4: Build your own project

No notebook to fill in this week. You build a working project, in your own GitHub repo, out of the pieces of the last three weeks. It's meant to take the whole week. Expect a lot of building, debugging and waiting for training runs, and expect to finish with something you can run live on camera.

Plan for 15 to 20 hours. Due Sunday 11:59 PM. To submit, [open a new issue here](https://github.com/NileshRanjan404/Eureka-lite-WiDS/issues/new?template=week-submission.md) with the link to your project repo and the link to your demo video, and put 4 in the Week field. This week your project lives in its own repo, not in a `week4/` folder.

## What you build

A system around the Eureka loop, on a robot task that **you** design, plus an experiment that answers a real question with it. The question for everyone is the same: on your task, does an LLM-written reward beat a hand-written one? The task, the robot, the fitness, the tool you build and the extra thing you investigate are yours.

## Pick a track

Your project is built around one of these four tracks. The track is the centre of your project: it decides what you build and what you investigate. Details and ideas for each one are in [PROJECT_IDEAS.md](./PROJECT_IDEAS.md).

1. **The tool track.** Build a proper tool around the loop, with a live demo: a dashboard, or a reward service where you send a task description and get back a trained, evaluated reward.
2. **The robot track.** Make your own robot, or change an existing body with custom MuJoCo XML (size, mass, gravity, friction, motors), and study what that does to hand-written and LLM-written rewards.
3. **The hack-hunting track.** Go looking for rewards that cheat. Catalogue the exploits with clips and code, build something that detects them, and try the loop where you tell the LLM about the hack and ask for a fix.
4. **The ROS 2 track.** Put the system into ROS 2: policy node, fitness node, a reward service, a launch file, rosbag recordings. See [ros2_track](./ros2_track/README.md).

You can mix two tracks if you have the time, but one done well is better than two done halfway. Post your choice in your proposal on day 1.

**Everyone has to do these six things, whatever the track:**

1. **Your own task.** Choose a robot and a goal, and write down a fitness function that measures the goal. It has to be different from the examples in [PROJECT_IDEAS.md](./PROJECT_IDEAS.md), or a real variation of one.
2. **Build the system, not only a notebook.** Something that takes a task and runs the loop, and that you can run live in a demo. In the tool track this is the main part of the project, and in the other tracks it can be smaller, but it has to exist: a command-line program with a config file, or a web app or dashboard (Streamlit, Gradio, Flask, whatever you like). It should run the loop, log every candidate and what happened to it, save the results, and show them. How polished and how smart it is, is up to you. The more it feels like a tool and the less it feels like a script, the better.
3. **A fair comparison with a hand-written reward.** Same environment, same PPO settings, same training budget, at least 3 seeds each, mean and spread reported.
4. **Your track work.** The part of your project that comes from your track (see above), going well past the basic comparison.
5. **A repo that other people can run.** See [Repo_Checklist.md](./Repo_Checklist.md).
6. **A demo video of at least 2 minutes.** A screen recording of your project actually running, with your voice or captions. It should show the task, the system running the loop, the hand-written and the LLM-written robots behaving differently, and the results. It's not a slideshow and not a GIF. See below.

## The demo video

Record your screen while the project runs, and talk through it, or add captions. A sped-up section is fine for long training runs, as long as it says so on the screen. It should be at least 2 minutes, and under 6 is better. Upload it somewhere that works with a link (YouTube unlisted or Google Drive set to "anyone with the link"), and put the link at the top of your README and in your submission issue. Open the link in a private window first, to check that it works.

Things the video should show:
- what the task is, in one or two sentences
- your tool starting a run, and some of the loop output (candidates, errors, fitness)
- the robot trained with the hand-written reward and the one trained with the LLM's, one after the other or side by side
- the results table or plot
- one thing that went wrong or surprised you

## Schedule

- **Day 1:** pick the task and post a proposal in the group (the 7 lines in [Proposal_Template.md](./Proposal_Template.md)). Short is fine. We'll reply in the group, so you can fix a bad idea on day 1 and not on day 6.
- **Day 2 to 3:** get a hand-written reward working, and the loop running once, small and quick (20k to 50k steps). Start on the tool around it, even if it's only a script with a config file.
- **Day 4 to 5:** the real runs, with the settings you'll report. Build the rest of the tool and the extension while they train.
- **Day 6:** record the demo, make the results table, and write the README.
- **Day 7:** empty on purpose. Something will break.

Colab can disconnect in the middle of a long run. Save your results to files as you go (the helper code does not do it for you), and test with small settings first. If your tool needs more than Colab can give you, run it locally and record that.

## Marking (100)

| | |
|---|---|
| **Ambition and originality.** Is the task and the question your own? | 15 |
| **The system you built.** Does it run the loop end to end, log and show the results, and work live? | 20 |
| **The core experiment.** A sound fitness function, a fair comparison, enough seeds, correct code | 20 |
| **The track work.** How far you took your track, and what you learnt from it | 15 |
| **The repo.** Someone else can run it from scratch, and it's easy to read | 10 |
| **Findings.** An honest reading of your results, including what went wrong | 10 |
| **The demo video.** At least 2 minutes, shows it running, clear to follow | 10 |

We don't mark on whether the LLM wins, or on how high your numbers are. A careful project with a negative result scores higher than a sloppy one with a nice chart.

## Rules

- Use any tools you like, including AI tools. You still have to run it yourself, understand it, and be able to explain what each part does.
- Don't put API keys in the repo. Check before you push.
- Report what happened. If the LLM's reward was no better than yours, or the runs were too noisy to say, write that.
- Don't change the fitness function after you've seen results, to make a result look better. If you change it, say so, and rerun everything.

## Files in this folder

- [PROJECT_IDEAS.md](./PROJECT_IDEAS.md): tasks, tools and extensions, to get you started
- [Proposal_Template.md](./Proposal_Template.md): the 7 lines to post on day 1
- [eureka_utils.py](./eureka_utils.py): the Week 3 code in one file, a bit more general. Optional
- [Toolbox.md](./Toolbox.md): short notes and tested snippets for the parts we haven't covered: building a tool, a dashboard, a different robot body, plots, recording the demo
- [Repo_Checklist.md](./Repo_Checklist.md): what your repo needs before you submit
- [ros2_track](./ros2_track/README.md): the ROS 2 extension, with a starting node

If you get stuck, post in the group with what you tried, the error, and a screenshot.
