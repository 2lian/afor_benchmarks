"""Benchmark ROS 2 Lyrical's experimental AsyncNode, with and without afor."""

import asyncio

import asyncio_for_robotics.ros2_exp as afor_exp
import rclpy
import uvloop
from rclpy.experimental import AsyncNode
from sensor_msgs.msg import JointState

from afor_benchmarks.aros import RosNode as AforRosNode
from afor_benchmarks.aros import TOPIC_HELLO, TOPIC_WORLD
from afor_benchmarks.base import MyNode, save_result
from afor_benchmarks.payload import make_joint_state


class NativeAsyncNode(MyNode):
    """The native baseline: AsyncNode dispatches callbacks directly to asyncio."""

    def __init__(self):
        super().__init__()
        self.node = AsyncNode("bench_native_async_node")
        self.hello_pub = self.node.create_publisher(**TOPIC_HELLO.as_kwarg())
        self.world_pub = self.node.create_publisher(**TOPIC_WORLD.as_kwarg())
        self.hello_sub = self.node.create_subscription(
            **TOPIC_HELLO.as_kwarg(), callback=self.hello_cbk
        )
        self.world_sub = self.node.create_subscription(
            **TOPIC_WORLD.as_kwarg(), callback=self.world_cbk
        )
        self.message = make_joint_state(JointState)

    def world_send(self):
        self.world_pub.publish(self.message)

    def hello_send(self):
        self.hello_pub.publish(self.message)

    def finish(self):
        self.fut.set_result(None)

    async def run(self):
        self.fut = asyncio.Future()
        async with self.node:
            await asyncio.sleep(0.1)
            self.hello_send()
            await self.fut


class AforAsyncNode(AforRosNode):
    """Reuse the executor-backed afor benchmark with only its transport swapped."""

    def setup_transport(self):
        node = afor_exp.auto_session()
        self.hello_pub = node.create_publisher(**TOPIC_HELLO.as_kwarg())
        self.world_pub = node.create_publisher(**TOPIC_WORLD.as_kwarg())
        self.hello_sub = afor_exp.Sub(**TOPIC_HELLO.as_kwarg())
        self.world_sub = afor_exp.Sub(**TOPIC_WORLD.as_kwarg())


async def benchmark():
    native_name = "ROS 2 Lyrical (AsyncNode)"
    print(native_name)
    native = NativeAsyncNode()
    await native.run()
    save_result(native_name, native.result_data)

    afor_name = "afor + \nROS 2 Lyrical (AsyncNode)"
    print(afor_name)
    async with afor_exp.async_context("bench_afor_async_node"):
        afor_node = AforAsyncNode()
        await afor_node.task()
    save_result(afor_name, afor_node.result_data)


if __name__ == "__main__":
    with rclpy.init():
        uvloop.run(benchmark())
