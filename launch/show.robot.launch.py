import os

from ament_index_python.packages import get_package_share_directory


from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription,DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
# from launch.actions import ExecuteProcess 


def generate_launch_description():


    # Include the robot_state_publisher launch file, provided by our own package. Force sim time to be enabled
    # !!! MAKE SURE YOU SET THE PACKAGE NAME CORRECTLY !!!

    package_name='robot' #Variable name that saves the package name called robot.

    show = IncludeLaunchDescription(
                PythonLaunchDescriptionSource([os.path.join(
                    get_package_share_directory(package_name),'launch','robot.launch.py'
                )]), launch_arguments={'use_sim_time': 'true'}.items()
    )

    # Include the Gazebo launch file, provided by the gazebo_ros package
    gazebo = IncludeLaunchDescription(
                PythonLaunchDescriptionSource([os.path.join(
                    get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
             )

    # Run the spawner node from the gazebo_ros package. The entity name doesn't really matter if you only have a single robot.
    spawn_entity = Node(package='gazebo_ros', executable='spawn_entity.py',name='spawn_entity',
                        arguments=['-topic', 'robot_description',
                                   '-entity', 'my_bot'],    
                        output='screen')
    
    
    # Added joint_state_publisher node
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen'
    )
    
    # Add the static transform publisher node (from chassis to laser_frame)
    # static_transform_publisher = Node(
    #     package='tf2_ros',
    #     executable='static_transform_publisher',
    #     name='static_transform_publisher',
    #     arguments=['0.0', '0.0', '0.0', '0.0', '0.0', '0.0', '1.0', 'chassis', 'laser_frame'],
    #     output='screen'
    # )

    
    ##########################################################
    # Added this for spawning robot in  gazebo(ros 2 humble)
    # diff_drive_spawner = Node(
    #     package="controller_manager",
    #     executable="spawner",
    #     arguments=["diff_cont"],
    # )

    # joint_broad_spawner = Node(
    #     package="controller_manager",
    #     executable="spawner",
    #     arguments=["joint_broad"],
    # )
    ##########################################################
    # set_contoller_manager_use_sim_time = ExecuteProcess(
    #     cmd=['ros2', 'param', 'set', '/controller_manager', 'use_sim_time', 'true'],
    #     output='screen')


    


    # Launch them all!
    return LaunchDescription([ 
        DeclareLaunchArgument(
         'use_sim_time',
        default_value='false',
        description='Use sim time if true'
        ), 
        show,
        gazebo,
        spawn_entity,
        joint_state_publisher,
        # static_transform_publisher,
        # diff_drive_spawner,
        # joint_broad_spawner
        #set_contoller_manager_use_sim_time,
    ])