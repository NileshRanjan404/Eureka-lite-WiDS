# ROS 2 track

For people who like ROS 2. You don't need a real robot: the simulation stays in Gymnasium, and ROS 2 is how the policy and the rest of the system talk to each other. Use it as your extension, or do it on top of another extension if you have the time.

## What you need
- ROS 2 (Humble, Jazzy or newer) on Ubuntu, in a terminal where `source /opt/ros/<distro>/setup.bash` is done
- `gymnasium[mujoco]` and `stable-baselines3` in the python that ROS 2 uses. A virtual environment made with `python3 -m venv --system-site-packages venv` keeps `rclpy` visible and lets you `pip install` the rest
- a saved policy: after training, call `model.save("policy")`, which makes `policy.zip`

## Start from `policy_node.py`
```
python3 policy_node.py --ros-args -p model_path:=policy.zip -p env_id:=Walker2d-v5
```
In another terminal:
```
ros2 topic list
ros2 topic echo /policy/action
ros2 topic hz /policy/observation
ros2 service call /policy/reset std_srvs/srv/Trigger
```
The node publishes `/policy/observation`, `/policy/action` and `/policy/reward` and has a reset service. It's a starting point, short and readable, and it hasn't been tested on every ROS 2 version, so you may need to fix small things. That's part of the exercise.

## Ways to make it a project
- A **fitness node** that subscribes to the topics and computes the fitness, in a separate process from the policy
- A **reward service**: a node that takes a request with an environment description and returns reward code from the LLM, plus a client that runs the loop through it
- A **launch file** that starts the policy, the fitness node and a logger together, with parameters from a YAML file
- **rosbag** recordings of the hand-written and the LLM-written policies, and a script that compares them
- Think about timing: what changes when the policy runs at a fixed rate and the simulator does not? What would break on a real robot?

## What to put in your repo
A `ros2/` folder with the nodes, the launch file, and a README section that explains the topics and how to run it. Add a screenshot or a short recording of `ros2 topic echo` or `rqt_graph` running with your policy.
