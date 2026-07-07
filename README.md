# System Monitor Container

A simple Python-based system monitor that runs inside a Docker container.

## What It Does

This container runs a Python script that displays:
- Current time
- System metrics (CPU and memory usage examples)

## How to Run

### Build Locally
```bash
docker build -t system-monitor .
docker run system-monitor
