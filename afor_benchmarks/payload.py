"""Deterministic 12-joint payload shared by all benchmark backends."""

import pickle
from typing import Any

import numpy as np


JOINT_NAMES = tuple(f"joint_{index:02d}" for index in range(12))
POSITIONS = tuple(index * 0.1 for index in range(12))
VELOCITIES = tuple(0.25 + index * 0.01 for index in range(12))
EFFORTS = tuple(1.0 + index * 0.05 for index in range(12))

JOINT_STATE_DATA = {
    "header": {
        "stamp": {"sec": 0, "nanosec": 0},
        "frame_id": "",
    },
    "name": JOINT_NAMES,
    "position": POSITIONS,
    "velocity": VELOCITIES,
    "effort": EFFORTS,
}


def make_joint_state(message_type: type[Any]) -> Any:
    """Build one fixed JointState using a backend's native message type."""
    message = message_type()
    if isinstance(message.name, np.ndarray):
        name_width = max(len(name) for name in JOINT_NAMES)
        message.name = np.asarray(JOINT_NAMES, dtype=f"S{name_width}")
        message.position = np.asarray(POSITIONS, dtype=message.position.dtype)
        message.velocity = np.asarray(VELOCITIES, dtype=message.velocity.dtype)
        message.effort = np.asarray(EFFORTS, dtype=message.effort.dtype)
    else:
        message.name = list(JOINT_NAMES)
        message.position = list(POSITIONS)
        message.velocity = list(VELOCITIES)
        message.effort = list(EFFORTS)
    return message


def serialize_joint_state() -> bytes:
    """Serialize the fixed JointState for schema-less transports."""
    return pickle.dumps(JOINT_STATE_DATA, protocol=pickle.HIGHEST_PROTOCOL)


def deserialize_joint_state(payload: bytes) -> dict[str, Any]:
    """Deserialize and minimally validate the schema-less wire payload."""
    joint_state = pickle.loads(payload)
    if len(joint_state["name"]) != 12:
        raise ValueError("benchmark JointState must contain 12 joints")
    return joint_state
