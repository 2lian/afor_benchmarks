import asyncio
import time
from abc import ABC, abstractmethod

import asyncio_for_robotics as afor
import uvloop

from afor_benchmarks.base import MyNode, save_result

# from .async_executor import AsyncioSession

class RosNode(MyNode):
    def __init__(self):
        super().__init__()

    def world_send(self):
        self.world_sub._input_data_asyncio(None)

    def hello_send(self):
        self.hello_sub._input_data_asyncio(None)

    def finish(self):
        self.fut.set_result(None)

    async def w_iter(self):
        async for msg in self.world_sub.listen_reliable():
            self.world_cbk(msg)

    async def h_iter(self):
        async for msg in self.hello_sub.listen_reliable():
            self.hello_cbk(msg)

    async def task(self):
        self.hello_sub = afor.BaseSub()
        self.world_sub = afor.BaseSub()
        self.fut = asyncio.Future()
        tasks = [
            asyncio.create_task(self.w_iter()),
            asyncio.create_task(self.h_iter()),
            self.fut,
        ]
        await asyncio.sleep(0.1)
        self.hello_send()
        await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for t in tasks:
            t.cancel()

    def run(self):
        uvloop.run(self.task())


if __name__ == "__main__":
    name = "Asyncio\n(lower bound)"
    print(name)
    n = RosNode()
    n.run()
    save_result(name, n.result_data)

