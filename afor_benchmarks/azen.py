import asyncio
import uvloop

import asyncio_for_robotics.zenoh as afor

from afor_benchmarks.base import MyNode, gil_label, save_result
from afor_benchmarks.payload import deserialize_joint_state, serialize_joint_state

class RosNode(MyNode):
    def __init__(self):
        super().__init__()

    def world_send(self):
        self.world_pub.put(serialize_joint_state())

    def hello_send(self):
        self.hello_pub.put(serialize_joint_state())

    def finish(self):
        self.fut.set_result(None)

    async def w_iter(self):
        async for sample in self.world_sub.listen_reliable(queue_size=0):
            deserialize_joint_state(sample.payload.to_bytes())
            self.world_cbk(sample)

    async def h_iter(self):
        async for sample in self.hello_sub.listen_reliable(queue_size=0):
            deserialize_joint_state(sample.payload.to_bytes())
            self.hello_cbk(sample)

    async def task(self):
        with afor.auto_session() as ses:
            self.hello_pub = ses.declare_publisher("bench/hello")
            self.world_pub = ses.declare_publisher("bench/world")
            self.hello_sub = afor.Sub("bench/hello")
            self.world_sub = afor.Sub("bench/world")
            self.fut = asyncio.Future()
            await asyncio.sleep(1)
            tasks = [
                    asyncio.create_task(self.w_iter()),
                    asyncio.create_task(self.h_iter()),
                    self.fut,
                ]
            await asyncio.sleep(0.1)
            self.hello_send()
            await asyncio.wait(
                tasks,
                return_when=asyncio.FIRST_COMPLETED
            )
            for t in tasks:
                t.cancel()

    def run(self):
        uvloop.run(self.task())


if __name__ == "__main__":
    name = f"afor + Zenoh\n(Pickle, {gil_label()})"
    print(name)
    n = RosNode()
    n.run()
    save_result(name, n.result_data)
