#!/usr/bin/env bash
set -e

echo "=== ROS2 ==="
pixi run ros

echo "=== Afor+ROS2 ==="
pixi run aros

echo "=== Zenoh Sync ==="
pixi run -e zenoh zen

echo "=== Afor+Zenoh ==="
pixi run -e zenoh azen

echo "=== Native Asyncio ==="
pixi run -e zenoh nat

echo "=== PyZeros ==="
pixi run -e pyz pyz

echo "=== All benchmarks done ==="
