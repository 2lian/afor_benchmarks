import os

import asyncio_for_robotics.ros2 as afor
import rclpy
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.task import Future
from sensor_msgs.msg import JointState

from afor_benchmarks.base import MyNode, save_result
from afor_benchmarks.payload import make_joint_state

TOPIC_HELLO = afor.TopicInfo(msg_type=JointState, topic="bench/hello_ros")
TOPIC_WORLD = afor.TopicInfo(msg_type=JointState, topic="bench/world_ros")

ROS_DISTRO = os.environ.get("ROS_DISTRO", "unknown").title()


class RosNode(MyNode):
    def __init__(self):
        super().__init__()
        self.n = Node("bench")
        self.hello_pub = self.n.create_publisher(**TOPIC_HELLO.as_kwarg())
        self.world_pub = self.n.create_publisher(**TOPIC_WORLD.as_kwarg())
        self.hello_sub = self.n.create_subscription(
            **TOPIC_HELLO.as_kwarg(), callback=self.hello_cbk
        )
        self.world_sub = self.n.create_subscription(
            **TOPIC_WORLD.as_kwarg(), callback=self.world_cbk
        )
        self.message = make_joint_state(JointState)
        self.fut = Future()

    def world_send(self):
        self.world_pub.publish(self.message)

    def hello_send(self):
        self.hello_pub.publish(self.message)

    def finish(self):
        self.fut.set_result(None)

    def run(self, exec: SingleThreadedExecutor):
        self.hello_send()
        exec.add_node(self.n)
        exec.spin_until_future_complete(self.fut)


if __name__ == "__main__":
    rclpy.init()
    for CASE in range(2):
        if CASE == 0:
            executor = SingleThreadedExecutor()
            name = f"ROS 2 {ROS_DISTRO} (STE)"
        elif CASE == 1:
            executor = MultiThreadedExecutor()
            name = f"ROS 2 {ROS_DISTRO} (MTE)"
        else:
            raise
        print(name)
        n = RosNode()
        n.run(executor)
        save_result(name, n.result_data)
        n.n.destroy_node()
    rclpy.shutdown()
