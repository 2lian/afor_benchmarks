#!/usr/bin/env bash
set -e

router_log="${TMPDIR:-/tmp}/afor-benchmarks-zenohd.log"
pixi run -e zenoh router >"$router_log" 2>&1 &
router_pid=$!
trap 'kill "$router_pid" 2>/dev/null || true' EXIT
sleep 1

echo "=== Payload: deterministic 12-joint JointState ==="

echo "=== ROS2 Jazzy ==="
pixi run ros

echo "=== Afor+ROS2 Jazzy ==="
pixi run aros

echo "=== ROS2 Lyrical ==="
pixi run -e lyrical lros

echo "=== Afor+ROS2 Lyrical ==="
pixi run -e lyrical laros

echo "=== ROS2 Lyrical AsyncNode (native + afor) ==="
pixi run -e lyrical lasync

echo "=== Zenoh Sync (Pickle, extension-enabled GIL) ==="
pixi run -e zenoh zen

echo "=== Afor+Zenoh (Pickle, extension-enabled GIL) ==="
pixi run -e zenoh azen

echo "=== Zenoh Sync (Pickle, forced no-GIL; experimental) ==="
pixi run -e zenoh zen-ft

echo "=== Afor+Zenoh (Pickle, forced no-GIL; experimental) ==="
pixi run -e zenoh azen-ft

echo "=== Native Asyncio (CPython 3.14, GIL; no serialization) ==="
pixi run -e lyrical lnat

echo "=== Native Asyncio (CPython 3.14t, free-threaded; no serialization) ==="
pixi run -e zenoh nat

echo "=== PyZeros (CPython 3.14, GIL) ==="
pixi run -e pyz pyz

echo "=== PyZeros (CPython 3.14t, forced no-GIL; experimental) ==="
pixi run -e pyz-ft pyz-ft

echo "=== All benchmarks done ==="
