# Project ideas

These are starting points. Your project is built around one of four tracks (see the README), and each track below says what a good project in it looks like. The sections after the tracks have more ideas for tasks and extensions, which you can use inside any track.

## The four tracks

### 1. The tool track
Build something that a person other than you could use. For example:
- a dashboard (Streamlit or Gradio): pick a task, press run, watch the candidates arrive with their fitness, reward code and errors, then see the two robots side by side
- a **reward service**: send a robot description and a goal, and get back a reward that has already been checked, trained and evaluated, with a report
- a comparison lab: give it several reward functions and it ranks them under the same budget and several seeds
- a task builder: describe a goal in plain words, the LLM drafts the reward and a first fitness function, and you review them before training

Good looks like: it starts with one command, saves everything, shows the loop live, and handles bad LLM answers without crashing.

### 2. The robot track
Make your own robot, or change a body. Copy a Gymnasium robot's XML, edit it, and pass it with `xml_file` (see the Toolbox). Or write a small robot from scratch (a two-link arm, a cart, a simple walker). Then ask a question about it:
- does a reward that worked on the original body still work on the changed one?
- is an LLM reward more robust to a changed world (gravity, friction, weaker motors) than a hand-written one?
- if you tell the LLM about the change in the description, does it adapt its reward?

Good looks like: a body that is clearly your own, a description that matches it, and results from several bodies, not only one.

### 3. The hack-hunting track
Reward hacking is the reason the project exists, so make it the project:
- run the loop and look for rewards that score a high fitness in a way you didn't intend, and document each one with a short clip and the reward code that caused it
- build a detector that flags suspicious runs, for example where the fitness and the environment's own reward strongly disagree, or where one reward term dominates
- close the loop: tell the LLM about the hack and ask for a fix, and see if it finds a new one. How many rounds does it take?
- write a fitness function that you believe is hard to hack, and try to break it yourself

Good looks like: a catalogue of at least a few real exploits, each with a clip, the code and an explanation, and a result about how well the loop or your detector deals with them.

### 4. The ROS 2 track
Run the system as ROS 2 nodes: a policy node that publishes observations, actions and rewards, a node that computes fitness in a separate process, and a reward service that returns code from the LLM, together with a launch file and rosbag recordings. See the [ROS 2 track](./ros2_track/README.md).

Good looks like: a launch file that starts the whole system, topics and a service that are documented, and a recording that shows it running.

## More ideas for tasks and extensions

These work inside any track. A task you invent beats one from this list, and a mix of two ideas is fine. If you aren't sure that something is doable in a week, post it in the group on day 1.

## A. A task of your own

Pick a MuJoCo robot from Gymnasium and give it a goal nobody gave it. The hard and interesting part is writing a fitness function that measures the goal and is difficult to cheat on.

- HalfCheetah running **backwards**, or running at exactly **a target speed** (fitness: how close the average speed is to the target)
- Walker2d walking forward **as slowly as it can without falling**, or staying upright while moving as far as it can in 5 seconds
- Reacher tracing a **moving target**, or reaching a target while keeping the fingertip speed low at the end
- Hopper **jumping as high as possible** (you'll need to record the maximum height during an episode, which means a small wrapper or a custom `fitness_fn` that gets more than the last `info`)
- InvertedDoublePendulum balanced for as long as possible **with as little motor effort as possible**. The fitness must combine the two, and you have to decide how

Environments and what's in their `info` dictionary: see the Gymnasium MuJoCo pages. Print `info` after one step to see what you have.

## B. Change the robot or the world

Gymnasium's MuJoCo environments take an `xml_file` argument, and the robot is described in a plain XML file. You can copy the XML, change it, and pass your own.

- Make the Hopper's leg longer, or Walker2d's torso heavier. Does the LLM's reward still work? Does your hand-written one?
- Change gravity or friction. Is an LLM reward more or less robust to a changed world than a hand-written one?
- Remove an actuator, or limit a joint, and see what happens to the reward the LLM writes when the description tells it about the change

## C. Hack hunting

Reward hacking is the reason the project exists. Make it the project.

- Run the loop and look for rewards that score a high fitness in a way you didn't intend. Document each hack with a short clip and the reward code that caused it.
- Then close the loop: tell the LLM about the hack and ask for a fix, and see whether it finds a new one. How many rounds does this take?
- Write a fitness function that you think is hard to hack, and try to break it yourself

## D. Study the method

The Eureka loop has settings, and nobody tells you which ones matter. Find out.

- Feedback on or off: does the reward reflection text help, or does the LLM do as well when it just samples again?
- Different feedback: only the final fitness, or the full reward components, or the components plus a description of what the robot did
- The number of samples per round against the number of rounds, for the same total budget of training runs
- Does the prompt description matter? Remove the information about `obs` indices and see what happens
- Several seeds make this solid. Be careful about how much noise there is, and show it

## E. Compare LLMs

- Two or more models from the free Gemini tier, or another API with a free tier, on the same task and the same loop. Same prompt, same budget
- Compare not only the final fitness but also the failure rates (code that crashes, rewards that are NaN), and how many rounds each needs

## F. A robotics systems angle

For people who like ROS 2 and real robots. See the [ROS 2 track](./ros2_track/README.md).

- Run your trained policy in a ROS 2 node that publishes observations, actions and rewards
- Make the LLM a **reward service**: a node that receives a request with an environment description and returns reward code
- A node that evaluates fitness for a policy, as a separate process from the trainer

## G. Build a robot (hard, high payoff)

Write your own MuJoCo XML for a small robot, a two-link arm, a wheeled cart, a small walker, and wrap it in a Gymnasium environment. Then run the whole project on it. This takes the most time, so keep the robot very simple, and try a first version on day 1.

## H. Ideas for the tool you build

The tool is the part you can show live in your demo. A few shapes it can take. Pick one, or mix:

- **A dashboard** (Streamlit or Gradio): you type or choose a task, press run, and watch the candidates appear with their fitness, the reward code and the training curve. Finished runs show the two robots side by side.
- **A command-line program** with a config file: `python run.py --config walker_slow.yaml`, which runs the loop, saves every candidate to a folder, and writes a report with the results table and plots.
- **A comparison lab:** you give it any number of reward functions (hand-written or from the LLM), and it trains and evaluates each one with the same budget and several seeds, then ranks them.
- **A hack finder:** it runs the loop, then automatically replays the best policies and flags the ones where the fitness and the environment's own reward disagree strongly.
- **A task builder:** you describe a robot goal in plain words and the tool asks the LLM to write both the reward and a first fitness function, which you review and approve before training.

## How to choose

Choose something where you can answer these before you start:
- What's the one number (fitness) that tells me if the robot did the task?
- What would a lazy or cheating robot do, and does my fitness catch it?
- Can one training run finish in under 5 minutes on Colab? If it can't, make the task or the robot simpler.
