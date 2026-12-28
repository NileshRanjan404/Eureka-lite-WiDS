"""Runs a trained Stable-Baselines3 policy on a Gymnasium MuJoCo env inside a ROS 2 node.

Topics published:
  /policy/observation  (std_msgs/Float32MultiArray)
  /policy/action       (std_msgs/Float32MultiArray)
  /policy/reward       (std_msgs/Float32)   the environment's own reward
Service:
  /policy/reset        (std_srvs/Trigger)   start a new episode

Run:
  python3 policy_node.py --ros-args -p model_path:=policy.zip -p env_id:=Walker2d-v5
"""
import gymnasium as gym
from stable_baselines3 import PPO

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Float32MultiArray
from std_srvs.srv import Trigger


class PolicyNode(Node):
    def __init__(self):
        super().__init__("policy_node")
        self.declare_parameter("model_path", "policy.zip")
        self.declare_parameter("env_id", "Walker2d-v5")
        self.declare_parameter("rate_hz", 50.0)

        model_path = self.get_parameter("model_path").value
        env_id = self.get_parameter("env_id").value
        rate_hz = float(self.get_parameter("rate_hz").value)

        self.env = gym.make(env_id)
        self.model = PPO.load(model_path)
        self.obs, _ = self.env.reset(seed=0)
        self.episode_return = 0.0

        self.obs_pub = self.create_publisher(Float32MultiArray, "/policy/observation", 10)
        self.act_pub = self.create_publisher(Float32MultiArray, "/policy/action", 10)
        self.rew_pub = self.create_publisher(Float32, "/policy/reward", 10)
        self.create_service(Trigger, "/policy/reset", self.on_reset)
        self.create_timer(1.0 / rate_hz, self.on_timer)
        self.get_logger().info(f"running {model_path} on {env_id} at {rate_hz} Hz")

    def on_reset(self, request, response):
        self.obs, _ = self.env.reset()
        self.episode_return = 0.0
        response.success = True
        response.message = "new episode"
        return response

    def on_timer(self):
        action, _ = self.model.predict(self.obs, deterministic=True)
        self.obs_pub.publish(Float32MultiArray(data=[float(x) for x in self.obs]))
        self.act_pub.publish(Float32MultiArray(data=[float(x) for x in action]))

        self.obs, reward, terminated, truncated, _ = self.env.step(action)
        self.episode_return += reward
        self.rew_pub.publish(Float32(data=float(reward)))

        if terminated or truncated:
            self.get_logger().info(f"episode finished, return {self.episode_return:.1f}")
            self.obs, _ = self.env.reset()
            self.episode_return = 0.0


def main():
    rclpy.init()
    node = PolicyNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
