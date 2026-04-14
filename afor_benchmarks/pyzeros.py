import asyncio

import asyncio_for_robotics as afor
import pyzeros
import ros2_pyterfaces.cyclone.all_msgs as cyclone_msgs
import ros2_pyterfaces.cydr.all_msgs as cydr_msgs
import uvloop
from pyzeros.utils import TopicInfo

from afor_benchmarks.base import MyNode, save_result

TOPIC_HELLO = TopicInfo(msg_type=cydr_msgs.String, topic="bench/hello_ros")
TOPIC_WORLD = TopicInfo(msg_type=cydr_msgs.String, topic="bench/world_ros")
cydr_msgs.String.brew()


class Bencher(MyNode):
    def __init__(self):
        super().__init__()

    def world_send(self):
        self.world_pub.publish(TOPIC_HELLO.msg_type())

    def hello_send(self):
        self.hello_pub.publish(TOPIC_WORLD.msg_type())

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
        self.hello_pub = pyzeros.Pub(*TOPIC_HELLO.as_arg())
        self.world_pub = pyzeros.Pub(*TOPIC_WORLD.as_arg())
        self.hello_sub = pyzeros.Sub(*TOPIC_HELLO.as_arg())
        self.world_sub = pyzeros.Sub(*TOPIC_WORLD.as_arg())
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
        with pyzeros.auto_context():
            uvloop.run(self.task())


if __name__ == "__main__":
    for CASE in range(2):
        if CASE == 0:
            TOPIC_HELLO = TopicInfo(msg_type=cydr_msgs.String, topic="bench/hello_ros")
            TOPIC_WORLD = TopicInfo(msg_type=cydr_msgs.String, topic="bench/world_ros")
            name = "PyZeROS"
        elif CASE == 1:
            TOPIC_HELLO = TopicInfo(msg_type=cyclone_msgs.String, topic="bench/hello_ros")
            TOPIC_WORLD = TopicInfo(msg_type=cyclone_msgs.String, topic="bench/world_ros")
            name = "PyZeROS\n(CycloneIDL)"
        else:
            raise
        print(name)
        n = Bencher()
        n.run()
        save_result(name, n.result_data)
