# ROS 2 simulated robot (humble version)
This project showcases a simulated mobile robot that performs Simultaneous Localization and Mapping (SLAM) in a virtual environment.
It demonstrates how a robot can map unknown spaces and localize itself in real time using onboard sensors and the Nav2 (Navigation2) stack.
The main goal of this project is to provide a complete, ready-to-run simulation setup for students, researchers, and developers who want to learn or test SLAM algorithms without needing real hardware. You can easily test your algorithms on the robot.

# 🦾 Key Features

🗺️ SLAM Integration — Uses slam_toolbox for real-time mapping and localization.

🦾 Navigation Stack (Nav2) — Enables autonomous navigation and obstacle avoidance.

🔧 Gazebosim Simulation — Fully simulated environment with realistic physics and sensors (LiDAR, IMU, etc.).

🎮 Rviz2 Visualization — Provides live visualization of maps, paths, and robot pose.

🧱 Custom URDF Model — Includes a defined robot structure with laser, wheels, and camera frames.

⚙️ ROS 2 Launch System — Modular launch files for simulation, mapping, and navigation modes.

# How to run the project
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


# Spawn the robot into gazebosim world
    cd ros2_ws
    source install/setup.bash
    ros2 launch robot gazebo_sim.launch.py
# Run the localization node 
    cd ros2_ws
    source install/setup.bash
    ros2 launch robot localization.launch.py map:=/home/ubuntu/ros2_ws/src/Ros-2-simulated-robot./maps/building.yaml 
# Run the Nav2 stack node 
    ros2 launch robot navtest.launch.py
# Launching all nodes with a single launch file
    ros2 launch robot nav2_bringup.launch.py 
# Note:
Make sure you set your 2D pose Estimate to localize your robot , then when that is done you give a goal to your robot with the 2D Goal Pose. You should see the robot navigate to the end goal , like the video below.

![Robot Navigation Preview](images/Screenshot%202025-11-01%20at%2008.32.36.png)
[Watch the SLAM Demo](videos/Navigation_illustration.mp4)
