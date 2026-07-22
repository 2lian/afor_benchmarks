import time

import asyncio_for_robotics.zenoh as afor

from afor_benchmarks.base import MyNode, gil_label, save_result
from afor_benchmarks.payload import deserialize_joint_state, serialize_joint_state

class RosNode(MyNode):
    def __init__(self):
        super().__init__()
        self.finished = False

    def world_send(self):
        self.world_pub.put(serialize_joint_state())

    def hello_send(self):
        self.hello_pub.put(serialize_joint_state())

    def world_receive(self, sample):
        deserialize_joint_state(sample.payload.to_bytes())
        self.world_cbk(sample)

    def hello_receive(self, sample):
        deserialize_joint_state(sample.payload.to_bytes())
        self.hello_cbk(sample)

    def finish(self):
        self.finished = True
        return

    def run(self):
        ses  = afor.auto_session()
        with ses:
            self.hello_pub = ses.declare_publisher("bench/hello")
            self.world_pub = ses.declare_publisher("bench/world")
            self.hello_sub = ses.declare_subscriber("bench/hello", self.hello_receive)
            self.world_sub = ses.declare_subscriber("bench/world", self.world_receive)
            time.sleep(1.0)
            self.hello_send()
            while not self.finished:
                time.sleep(1)

if __name__ == "__main__":
    name = f"Zenoh\n(Pickle, {gil_label()})"
    print(name)
    n = RosNode()
    n.run()
    save_result(name, n.result_data)
