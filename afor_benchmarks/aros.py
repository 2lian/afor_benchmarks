import asyncio
import os

import asyncio_for_robotics.ros2 as afor
import rclpy
import uvloop
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from sensor_msgs.msg import JointState

from afor_benchmarks.base import MyNode, save_result
from afor_benchmarks.payload import make_joint_state

TOPIC_HELLO = afor.TopicInfo(msg_type=JointState, topic="bench/hello_ros")
TOPIC_WORLD = afor.TopicInfo(msg_type=JointState, topic="bench/world_ros")

ROS_DISTRO = os.environ.get("ROS_DISTRO", "unknown").title()


class RosNode(MyNode):
    def __init__(self):
        super().__init__()
        self.message = make_joint_state(JointState)

    def world_send(self):
        self.world_pub.publish(self.message)

    def hello_send(self):
        self.hello_pub.publish(self.message)

    def finish(self):
        self.fut.set_result(None)

    async def w_iter(self):
        async for msg in self.world_sub.listen_reliable():
            self.world_cbk(msg)

    async def h_iter(self):
        async for msg in self.hello_sub.listen_reliable():
            self.hello_cbk(msg)

    def setup_transport(self):
        """Create the standard executor-backed ROS transport objects."""
        with afor.auto_session().lock() as node:
            self.hello_pub = node.create_publisher(**TOPIC_HELLO.as_kwarg())
            self.world_pub = node.create_publisher(**TOPIC_WORLD.as_kwarg())
            self.hello_sub = afor.Sub(**TOPIC_HELLO.as_kwarg())
            self.world_sub = afor.Sub(**TOPIC_WORLD.as_kwarg())

    @afor.scoped
    async def task(self):
        tg = afor.Scope.current().task_group
        self.setup_transport()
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
    rclpy.init()
    try:
        for CASE in range(2):
            if CASE == 0:
                session = afor.ThreadedSession(executor=SingleThreadedExecutor())
                name = f"afor + \nROS 2 {ROS_DISTRO} (STE)"
            elif CASE == 1:
                session = afor.ThreadedSession(executor=MultiThreadedExecutor())
                name = f"afor + \nROS 2 {ROS_DISTRO} (MTE)"
            else:
                raise
            print(name)
            try:
                with afor.auto_context(session):
                    n = RosNode()
                    n.run()
            finally:
                session.close()
            save_result(name, n.result_data)
    finally:
        rclpy.shutdown()
