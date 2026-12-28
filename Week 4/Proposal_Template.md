# Project proposal (post this in the group on day 1)

Copy this, fill it in, keep it short. Seven lines is enough.

0. **Track:** (tool, robot, hack-hunting or ROS 2)
1. **Robot and task:** (which environment, and what should the robot do?)
2. **Fitness:** (how do you measure that it did the task? one sentence, and how could it be cheated?)
3. **Question:** (what are you trying to find out?)
4. **Tool:** (what will you build around the loop, and what will we see in the demo?)
5. **Extension:** (what goes past the basic comparison?)
6. **Risk:** (what is the thing most likely to go wrong, and what's your plan B?)

Example:

0. Tool track.
1. Walker2d, walk forward as slowly as possible without falling.
2. Fitness = distance covered in 500 steps, but only if the robot stays upright and the distance is above 1 m. It could cheat by standing still and falling over slowly, so I count the episode as failed if it falls.
3. Does an LLM-written reward find a slow gait, or does it keep writing rewards for speed?
4. A Streamlit dashboard where you pick a task, watch the candidates come in, and see the two robots side by side.
5. Compare three different feedback texts in the loop.
6. Walker2d may not learn in 100k steps. Plan B is to use Hopper.
