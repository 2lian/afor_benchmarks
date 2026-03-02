import asyncio
import logging
import threading
import uuid
from abc import ABC, abstractmethod
from contextlib import contextmanager, suppress
from typing import Any, Generator, Optional, Union

import asyncio_for_robotics.ros2 as afor
from asyncio_for_robotics.ros2.session import logger
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from rclpy.experimental.asyncio_executor import AsyncioExecutor
from rclpy.node import Node
from rclpy.task import Future as FutureRos

try:
    from typing import Self  # Python 3.11+
except ImportError:
    from typing_extensions import Self  # Python 3.10


class AsyncioSession(afor.BaseSession):
    _global_node: Optional[Self] = None

    def __init__(
        self,
        loop,
        node=None,
    ) -> None:
        """Ros2 node spinning in as periodic asyncio task.

        .. Important:
            Unlike ThreadedSession, lock is not necessary to interact with the node.
        """
        self.executor = AsyncioExecutor(loop)
        super().__init__(node, self.executor)

    @contextmanager
    def lock(self) -> Generator[Node, Any, Any]:
        try:
            yield self._node
        finally:
            pass

    def start(self):
        """Starts spinning the ros2 node in a asyncio task"""
        logger.debug("RosNode asyncio started")
        return

    def stop(self):
        """Stops spinning the ros2 node and joins the thread"""
        super().stop()
        logger.debug("RosNode asyncio stoped")
        return
