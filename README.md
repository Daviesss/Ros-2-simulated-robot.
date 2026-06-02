# Reliability-Aware Autonomous Navigation with RideScan AI Integration API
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

## Phase 3: RideScan ROS 2 Safety Integration

The next phase focuses on turning robot telemetry into reliability-aware navigation behavior through RideScan. The goal is to connect ROS 2/Nav2 data streams to RideScan’s risk intelligence and feed the resulting safety signal back into the robot.

This phase introduces a closed-loop safety architecture:

1. The robot navigates normally using Nav2.
2. A RideScan bridge node streams telemetry such as odometry, AMCL pose covariance, velocity commands, laser scan summaries, costmap statistics, diagnostics, and Nav2 lifecycle events.
3. RideScan analyzes the telemetry and returns a mission risk score with anomaly details.
4. A ROS 2 diagnostics node publishes the returned risk score on `/ridescan/risk_score` and anomaly details on `/ridescan/diagnostics`.
5. A safety node monitors the risk score and automatically cancels active Nav2 goals and publishes zero velocity when risk exceeds the configured safety threshold.

Planned reliability signals include:

- Localization uncertainty monitoring
- Navigation health metrics
- Sensor dropout detection
- Stuck-robot or motion mismatch detection
- Costmap and obstacle-risk analysis
- Nav2 lifecycle and failure-state detection
- Robot reliability analytics
- Runtime diagnostics
- Autonomous recovery evaluation

This phase aligns the project with RideScan’s mission of improving autonomous robot reliability and operational visibility. Instead of only observing failures after they occur, the system aims to detect elevated risk during navigation and trigger a safe robot-side response before the mission becomes unsafe.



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

## Phase 3 implementation
- RideScan integration
- Localization uncertainty / reliability metrics
- Diagnostics and monitoring

