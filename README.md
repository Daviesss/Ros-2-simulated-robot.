# Reliability-Aware Autonomous Navigation with RideScan AI Integration API
🚨 RideScan Integration Repository
The complete RideScan Stage 2 integration implementation used for this submission is available here:

davie-ridescan-integration
https://github.com/Daviesss/davie-ridescan-integration

This repository contains the production-grade ROS 2 RideScan integration, including:
- ridescan_bridge_node telemetry extraction layer
- Mission execution nodes
- CSV mission-instance generation
- RideScan mission uploads
- 15-run calibration baseline workflow
- Warehouse perimeter inspection implementation
- The complete integration used to generate the Stage 2 submission dataset


 A fully simulated autonomous mobile robot built with ROS 2 Humble, Gazebo Sim, Nav2, and SLAM Toolbox.
This project demonstrates real-time localization, mapping, and autonomous navigation inside a simulated environment using modern ROS 2 robotics tooling. It was developed as part of ongoing autonomous robotics research and is currently being extended for the Ride Scan API Integration .

 The system is built entirely in simulation using Gazebo Sim and ROS 2 Humble, making it ideal for:
- Robotics research
- Autonomous navigation research
- Navigation2 experimentation
- Localization testing
- RideScan integration testing
The project focuses heavily on modularity, reproducibility, and reliability principles that are critical in modern autonomous robotics systems. Uses slam_toolbox to perform Simultaneous Localization and Mapping in unknown environments.

Capabilities include:
- Online mapping
- Pose estimation
- Occupancy grid generation
- Map saving and reuse

Autonomous Navigation (Nav2)
Integrated with the Navigation2 stack for:
- Path planning
- Obstacle avoidance
- Recovery behaviors
- Goal execution
The robot can autonomously move from its current location to a target goal using the RViz2 “2D Goal Pose” tool.

Gazebo Simulation Environment
Fully simulated using Gazebo Sim with realistic robot physics and sensors.
Simulated Sensors
- LiDAR
- IMU
- Odometry
- Camera frames
This allows safe experimentation without requiring physical hardware.

## System Architecture
    Gazebo Sim
        │
        ▼
    Robot Sensors (LiDAR, IMU, Odometry)
        │
        ▼
    SLAM Toolbox / Localization
        │
        ▼
    Map + Robot Pose
        │
        ▼
    Navigation2 Stack (Nav2)
        │
        ▼
    Path Planning + Obstacle Avoidance
        │
        ▼
    Autonomous Navigation
        │
        ▼
    Ridescan Integration/Implementation


## Phase 2 Demonstration
The Phase 2 objective focused on autonomous navigation reliability inside simulation.
Demonstrated Capabilities
- Robot spawned successfully in Gazebo Sim
- Successful localization using a saved map
- Nav2 stack initialization
- Goal-based autonomous navigation
- Real-time obstacle-aware path planning
- Stable TF tree and sensor integration
- End-to-end ROS 2 launch workflow

The robot was able to:
- Localize itself within the environment
- Receive a target navigation goal
- Plan a valid path
- Navigate autonomously to the destination

### Mission Waypoints

The robot executes a fixed, repeatable 5-waypoint perimeter loop:

| Waypoint | X | Y | Yaw | Description |
|----------|-----|-----|------|-------------|
| 1 | 1.0 | 0.0 | 0° | Dock exit |
| 2 | 1.0 | 2.5 | 90° | Corner A |
| 3 | -1.0 | 2.5 | 180° | Corner B |
| 4 | -1.0 | 0.0 | 270° | Corner C |
| 5 | 0.0 | 0.0 | 0° | Return to dock |

- A fixed, repeatable path (same start, same waypoints, same end)
- Simple enough to run cleanly 15 times without failure
- Mappable to a real-world commercial use case for the briefing

### Mission: Warehouse Perimeter Inspection

The robot executes a fully autonomous warehouse perimeter inspection loop.
Starting from a fixed dock position, The robot navigates sequentially through
5 predefined waypoints that trace the boundary of a simulated warehouse
environment, then returns to its origin.

**Real-World Commercial Use Case:**

Warehouse perimeter inspection is one of the highest-frequency autonomous
robot deployments in operation today. Robots patrol facility boundaries,
monitor access points, detect environmental anomalies, and verify asset
placement, all without human supervision.

Operators need confidence that each patrol run was executed correctly and
that the robot's health is not degrading over time. A single missed anomaly
..a motor beginning to drag, localization drift accumulating across runs,
a wheel slipping on a wet floor can escalate from a minor deviation into
a mission failure or hardware loss event.

This is precisely the problem RideScan is built to solve. By monitoring
each run against a learned behavioral baseline, RideScan surfaces elevated
risk before the mission becomes unsafe turning reactive failure response
into proactive reliability management.

Real-world deployments this maps to:
- Warehouse automation (Amazon Robotics, Fetch Robotics, 6 River Systems)
- Facility security and access point monitoring
- Industrial inspection (oil & gas, manufacturing floors)
- Last-mile indoor delivery (hospitals, hotels, office campuses)

## Mission Briefing

### What is the Mission?

The mission is a **Warehouse Perimeter Inspection** executed by Davie,
a simulated differential-drive mobile robot. Starting from a fixed dock
position, Davie navigates autonomously through 5 predefined waypoints
that trace the boundary of a simulated warehouse environment, then
returns to its origin.

The mission is executed entirely autonomously via the `mission_runner`
node, which sends each waypoint as a Nav2 `NavigateToPose` action goal,
waits for confirmed arrival, then proceeds to the next. No manual
intervention is required between waypoints. Each run is identical in
route, speed, and behavior producing a clean, repeatable telemetry
baseline across all 15 calibration instances.

---

### Real-World Commercial Use Case

Warehouse perimeter inspection is one of the highest-frequency autonomous
robot deployments in operation today. In real-world facilities, robots
patrol boundaries, monitor access points, detect environmental anomalies,
verify asset placement, and flag unauthorized activity all without
human supervision, across multiple shifts, every single day.

The scale of this problem is significant:
- A single warehouse may run 50–200 inspection loops per day
- Robots operate unsupervised for hours at a time
- Hardware degradation is gradual and often invisible until failure
- A single missed anomaly can escalate into a mission failure,
  hardware loss, or safety incident

Real-world deployments this mission maps directly to:

| Industry | Application |
|----------|-------------|
| Warehouse automation | Amazon Robotics, Fetch Robotics, 6 River Systems |
| Facility security | Access point monitoring, perimeter patrol |
| Industrial inspection | Oil & gas plants, manufacturing floors |
| Healthcare | Hospital corridor patrol, asset tracking |
| Hospitality | Hotel and office campus delivery and monitoring |

These environments share a common challenge: robots must operate
reliably over long periods, often unsupervised, in dynamic and
unpredictable spaces. Operators need confidence that every run was
completed correctly and that the robot's health is not silently
degrading between missions.

---

### How RideScan Monitors This Mission

RideScan acts as an independent safety and reliability layer  a
behavioral health monitor that learns what a normal, healthy inspection
run looks like and flags any deviation as a quantified risk signal.

**The ROS 2 integration works as follows:**

**Step 1  Telemetry Collection (Bridge Node)**

During every mission run, the `ridescan_bridge_node` collects
timestamped telemetry from three ROS 2 topics:

| Signal | Topic | What It Captures |
|--------|-------|-----------------|
| Odometry | `/odom` | Position, velocity, heading per timestep |
| Laser scan | `/scan` | Obstacle distances, environment geometry |
| Velocity commands | `/cmd_vel` | Motor commands, speed profile per segment |

This telemetry is batched into a CSV file  one file per mission
instance .

**Step 2 — Calibration (Learning Normal Behavior)**

15 clean, sequential runs of the identical mission are collected under
consistent conditions. RideScan's `calibrate_model()` processes these
15 files to learn the robot's normal behavioral envelope:
- Expected velocity profile between each waypoint
- Typical obstacle distances along the route
- Normal odometry progression and heading changes
- Baseline motor command patterns

This is what "healthy" looks like for this specific robot on this
specific mission.


## Why Gazebo Simulation? 
Simulation was intentionally chosen because it enables:
- Rapid iteration
- Safe robotics testing
- Reproducible experiments
- Autonomous system debugging
- Hardware-independent development
This mirrors real-world robotics development workflows where simulation-first validation is essential before deployment to physical robots.

## Lessons Learned (Phase 2)
Some important engineering lessons learned during development:
- TF tree consistency is critical for localization stability
- Sensor frame alignment directly affects navigation accuracy
- Nav2 lifecycle management requires careful orchestration
- Launch modularity simplifies debugging significantly
- Simulation-first testing accelerates robotics development




## 🦾 Key Features

🗺️ SLAM Integration — Uses slam_toolbox for real-time mapping and localization.

🦾 Navigation Stack (Nav2) — Enables autonomous navigation and obstacle avoidance.

🔧 Gazebosim Simulation — Fully simulated environment with realistic physics and sensors (LiDAR, IMU, etc.).

🎮 Rviz2 Visualization — Provides live visualization of maps, paths, and robot pose.

🧱 Custom URDF Model — Includes a defined robot structure with laser, wheels, and camera frames.

⚙️ ROS 2 Launch System — Modular launch files for simulation, mapping, and navigation modes.

## Robot Architecture: Why a Mobile Robot?
Mobile robots represent the fastest-growing segment of deployed autonomous systems today. Unlike fixed robotic arms, mobile robots must solve the full autonomy problem localization, mapping, dynamic path planning, and real-time obstacle avoidance all simultaneously. This makes them the ideal platform for validating a reliability-aware navigation framework like RideScan.

Mobile robots are deployed at scale in:
- Warehouse automation (Amazon Robotics, Fetch Robotics, 6 River Systems)
- Last-mile indoor delivery (hospitals, hotels, office campuses)
- Retail and hospitality service robots (BellaBot, Keenon, Pudu)
- Smart kiosk and commercial environments where autonomous dispensing and navigation intersect
- Industrial inspection (oil & gas, manufacturing floors)

These environments share a common challenge: robots must operate reliably over long periods, often unsupervised, in dynamic and unpredictable spaces. That is precisely the problem RideScan is built to solve and precisely why a mobile robot is the right integration target.
## Why Differential Drive Specifically?
I chose a differential drive mobile robot for this integration for three reasons:

1. Most common autonomous deployment platform — differential drive robots are the dominant form factor in warehouse, logistics, and industrial environments, exactly where RideScan's risk intelligence is most valuable.
2. Clean telemetry profile — a diff drive robot produces the exact data RideScan needs: odometry, velocity, pose estimates from AMCL. No unnecessary complexity, just meaningful signal.
3. SLAM and Nav2 compatibility — differential drive is the reference platform for ROS 2 navigation. It gave me a stable, well-understood base to focus on integration quality rather than fighting the robot model itself.

## Robot Architecture : Why Differential Drive Robot

I chose a differential drive mobile robot for this integration for three reasons:

1. **Most common autonomous deployment platform** — differential drive 
   robots are the dominant form factor in warehouse, logistics, and 
   industrial environments , exactly where RideScan's risk intelligence 
   is most valuable.

2. **Clean telemetry profile** — a diff drive robot produces the exact 
   data RideScan needs ... odometry, velocity, pose estimates from AMCL. 
   No unnecessary complexity, just meaningful signal.

3. **SLAM and Nav2 compatibility** — differential drive is the reference 
   platform for ROS 2 navigation. It gave me a stable, well-understood 
   base to focus on the integration quality rather than fighting the 
   robot model itself.



## How to run the project
    mkdir -p ~/ros2_ws
    cd ros2_ws
    mkdir src 
    cd ..
    colcon build 
    cd src 
    git clone -b ros2_humble https://github.com/Daviesss/Ros-2-simulated-robot..git
    cd ..
    colcon build --packages-select robot 
    source install/setup.bash

## Spawn the robot into gazebosim world
    cd ros2_ws
    source install/setup.bash
    ros2 launch robot gazebo_sim.launch.py
## Run the localization node 
    cd ros2_ws
    source install/setup.bash
    ros2 launch robot localization.launch.py map:=/home/ubuntu/ros2_ws/src/Ros-2-simulated-robot./maps/building.yaml 
NOTE: When localizing with the robot , you have to point the map location to that of your system path ... instead of "map:=/home/ubuntu/ros2_ws/src/Ros-2-simulated-robot./maps/building.yaml " it should be " "map:=your_map_file_path"
## Run the Nav2 stack node 
    ros2 launch robot navtest.launch.py
## Launching all nodes with a single launch file (includes brick world, localization and Navigation2)
    ros2 launch robot nav2_bringup.launch.py 
Includes:
- Gazebo world
- Robot spawn
- Localization
- Navigation2 stack
## Note:
Make sure you set your 2D pose Estimate to localize your robot , then when that is done you give a goal to your robot with the 2D Goal Pose. You should see the robot navigate to the end goal , like the video below.

## Navigation Instructions
1. Open RViz2
2. Use the 2D Pose Estimate tool to localize the robot
3. Use the 2D Goal Pose tool to send a navigation goal
4. Observe autonomous path planning and navigation
The robot should autonomously navigate toward the target while avoiding obstacles.

## Demo Preview
![Robot Navigation Preview](images/Screenshot%202025-11-01%20at%2008.32.36.png)
[Watch the SLAM Demo](videos/Navigation_illustration.mp4)

Video file: [Watch the Robot Navigating/Demonstration video](c)


## Calibration Baseline Dataset

The calibration dataset consists of exactly **15 CSV files**, each
representing one complete, uninterrupted execution of the warehouse
perimeter inspection mission.

### What constitutes one clean run

- Davie successfully navigates all 5 waypoints without aborting
- The bridge node is active for the full duration of the run
- No unexpected obstacles or environment changes during the run
- One CSV file is written per run on bridge shutdown

---

## Repository Information

The complete RideScan integration implementation used for this mission is
available in the following repository:

**davie-ridescan-integration:**  
https://github.com/Daviesss/davie-ridescan-integration

This repository contains the production-grade ROS 2 RideScan integration,
including the telemetry bridge, mission execution nodes, CSV generation,
mission instance uploads, and the autonomous warehouse perimeter inspection
workflow used to generate the 15-run calibration baseline dataset described
in this document.