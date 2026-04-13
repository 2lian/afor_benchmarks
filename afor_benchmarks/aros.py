import asyncio
import time
from abc import ABC, abstractmethod

import asyncio_for_robotics.ros2 as afor
import rclpy
import uvloop
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.task import Future, Task
from std_msgs.msg import Int64, String

from afor_benchmarks.base import MyNode

# from .async_executor import AsyncioSession

TOPIC_HELLO = afor.TopicInfo(msg_type=String, topic="bench/hello_ros")
TOPIC_WORLD = afor.TopicInfo(msg_type=String, topic="bench/world_ros")


class RosNode(MyNode):
    def __init__(self):
        super().__init__()

    def world_send(self):
        self.world_pub.publish(String())

    def hello_send(self):
        self.hello_pub.publish(String())

    def finish(self):
        self.fut.set_result(None)

    async def w_iter(self):
        async for msg in self.world_sub.listen_reliable():
            self.world_cbk(msg)

    async def h_iter(self):
        async for msg in self.hello_sub.listen_reliable():
            self.hello_cbk(msg)

    @afor.scoped
    async def task(self):
        tg = afor.Scope.current().task_group
        with afor.auto_session().lock() as node:
            self.hello_pub = node.create_publisher(**TOPIC_HELLO.as_kwarg())
            self.world_pub = node.create_publisher(**TOPIC_WORLD.as_kwarg())
            self.hello_sub = afor.Sub(**TOPIC_HELLO.as_kwarg())
            self.world_sub = afor.Sub(**TOPIC_WORLD.as_kwarg())
        self.fut = asyncio.Future()
        tasks = [
            tg.create_task(self.w_iter()),
            tg.create_task(self.h_iter()),
            self.fut,
        ]
        await asyncio.sleep(0.1)
        self.hello_send()
        await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)

    def run(self):
        uvloop.run(self.task())


if __name__ == "__main__":
    with afor.auto_context(): # useless, just to start rclpy
        for CASE in range(2):
            if CASE == 0:
                session = afor.ThreadedSession(executor=SingleThreadedExecutor())
                print("ThreadedSession/SingleThreadedExecutor")
            elif CASE == 1:
                session = afor.ThreadedSession(executor=MultiThreadedExecutor())
                print("ThreadedSession/MultiThreadedExecutor")
            # elif CASE == 2:
            #     session = afor.SynchronousSession()
            #     print("SynchronousSession")
            else:
                raise
            with afor.session_context(session):
                n = RosNode()
                n.run()
