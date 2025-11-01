# A launch file to bring up Gazebo simulation, localization, and Nav2 navigation stack
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    # Get the shared directory of your package
    pkg_robot = get_package_share_directory('robot')
    
    # Path to your map file
    map_file = os.path.join(pkg_robot, 'maps', 'building.yaml')
    
    # --- Gazebosim simulation launch file ---
    gazebosim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_robot, 'launch', 'gazebo_sim.launch.py')
        )
    )

    # --- localization launch file ---
    localization_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_robot, 'launch', 'localization.launch.py')       
        ),
        launch_arguments={'map': map_file}.items()
    )

    # --- nav2 test launch file ---
    navtest_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_robot, 'launch', 'navtest.launch.py')
        )
    )

    # launch descriptions
    ld = LaunchDescription()
    ld.add_action(gazebosim_launch)
    ld.add_action(localization_launch)
    ld.add_action(navtest_launch)

    return ld
