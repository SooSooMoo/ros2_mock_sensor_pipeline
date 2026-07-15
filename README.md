# ROS2 Environment Monitoring System

## Overview

This project is a simple ROS 2 (Jazzy) application that simulates environmental sensors.

It demonstrates the basic ROS 2 communication model using Publishers, Subscribers, Topics, and Launch files.

The system periodically publishes simulated sensor values (temperature, humidity, pressure), calculates an Environment Score, and publishes the monitoring result.

---

## Features

- ROS 2 Jazzy
- Publisher / Subscriber
- Multiple Topics
- Launch File
- Environment Score Calculation
- Status Publisher
- rqt_graph Visualization

---

## System Architecture

![rqt_graph](result/rqt_graph_20260715.png)

---

## Topics

### Published

- /sensor/temperature
- /sensor/humidity
- /sensor/pressure
- /sensor/status

### Subscribed

- /sensor/temperature
- /sensor/humidity
- /sensor/pressure

---

## How to Run

Build

```bash
cd ~/ros2_ws

colcon build --packages-select ros2_sensor_pipeline --symlink-install

source install/setup.bash
```

Run

```bash
ros2 launch ros2_sensor_pipeline sensor_pipeline.launch.py
```

Check Status

```bash
ros2 topic echo /sensor/status
```

---

## Sample Output

```
Temperature : 25.62 °C
Humidity    : 62.17 %
Pressure    : 1009.72 hPa

Environment Score : 80.0

Status : WARNING
```

---

## Technologies

- Ubuntu 24.04
- WSL2
- ROS 2 Jazzy
- Python

---

## Author

SooSooMoo