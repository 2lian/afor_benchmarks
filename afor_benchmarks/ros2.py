import asyncio
from contextlib import AsyncExitStack
import time
from abc import ABC, abstractmethod

import asyncio_for_robotics.ros2 as afor
import rclpy
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.task import Future, Task
from std_msgs.msg import Int64, String
import uvloop

from afor_benchmarks.base import MyNode

# from .async_executor import AsyncioSession, AsyncioExecutor

TOPIC_HELLO = afor.TopicInfo(msg_type=String, topic="bench/hello_ros")
TOPIC_WORLD = afor.TopicInfo(msg_type=String, topic="bench/world_ros")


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
        self.fut = Future()

    def world_send(self):
        self.world_pub.publish(String())

    def hello_send(self):
        self.hello_pub.publish(String())

    def finish(self):
        self.fut.set_result(None)

    def run(self, exec: SingleThreadedExecutor):
        self.hello_send()
        exec.add_node(self.n)
        exec.spin_until_future_complete(self.fut)


if __name__ == "__main__":
    rclpy.init()
    print("SingleThreadedExecutor")
    n = RosNode()
    n.run(SingleThreadedExecutor())
    n.n.destroy_node()
    print("MultiThreadedExecutor")
    n = RosNode()
    n.run(MultiThreadedExecutor())
    n.n.destroy_node()
    # print("AsyncioExecutor")
    # loop = asyncio.new_event_loop()
    # n = RosNode()
    # exec = AsyncioExecutor(loop)
    # exec.add_node(n.n)
    # n.hello_send()
    # loop.run_forever()
    rclpy.shutdown()
