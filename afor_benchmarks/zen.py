import time

import asyncio_for_robotics.zenoh as afor

from afor_benchmarks.base import MyNode

class RosNode(MyNode):
    def __init__(self):
        super().__init__()
        self.finished = False

    def world_send(self):
        self.world_pub.put(str(time.perf_counter_ns))

    def hello_send(self):
        self.hello_pub.put(str(time.perf_counter_ns))

    def finish(self):
        self.finished = True
        return

    def run(self):
        ses  = afor.auto_session()
        with ses:
            self.hello_pub = ses.declare_publisher("bench/hello")
            self.world_pub = ses.declare_publisher("bench/world")
            self.hello_sub = ses.declare_subscriber("bench/hello", self.hello_cbk)
            self.world_sub = ses.declare_subscriber("bench/world", self.world_cbk)
            time.sleep(1.0)
            self.hello_send()
            while not self.finished:
                time.sleep(1)

if __name__ == "__main__":
    # afor.set_auto_session(afor.ThreadedSession(executor=MultiThreadedExecutor()))
    n = RosNode()
    n.run()
    # n = RosNode()
    # n.run()

