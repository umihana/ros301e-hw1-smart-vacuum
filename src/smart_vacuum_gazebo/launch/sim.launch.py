import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg = get_package_share_directory('smart_vacuum_gazebo')
    model = os.path.join(pkg, 'urdf', 'vacuum.urdf.xacro')
    world = os.path.join(pkg, 'worlds', 'vacuum_world.sdf')
    bridge_yaml = os.path.join(pkg, 'config', 'bridge.yaml')
    rviz_config = os.path.join(pkg, 'rviz', 'vacuum.rviz')

    # launch arguments (HW T6)
    use_camera = LaunchConfiguration('use_camera')
    rviz = LaunchConfiguration('rviz')
    speed = LaunchConfiguration('speed')
    turn = LaunchConfiguration('turn')

    # xacro--> URDF text; use_camera is passed on to the xacro argument
    robot_description = ParameterValue(
        Command(['xacro ', model, ' use_camera:=', use_camera]), value_type=str)

    # gazebo with the world
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': '-r ' + world}.items())

    # spawn the robot from /robot_description at (10, -5, 0.5)
    spawn = Node(package='ros_gz_sim', executable='create',
                 arguments=['-topic', 'robot_description', '-name', 'vacuum_rob',
                            '-x', '10', '-y', '-5', '-z', '0.5'],
                 output='screen')

    # bridge with YAML file
    bridge = Node(package='ros_gz_bridge', executable='parameter_bridge',
                  parameters=[{'config_file': bridge_yaml, 'use_sim_time': True}],
                  output='screen')

    # fixed frames -> /tf_static
    rsp = Node(package='robot_state_publisher', executable='robot_state_publisher',
               parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
               output='screen')

    # node: /odom -> /tf (odom -> base_footprint)
    odom_tf = Node(package='smart_vacuum_gazebo', executable='odom_tf_broadcaster',
                   parameters=[{'use_sim_time': True}], output='screen')

    # RViz2 with saved layout, only if rviz:=true
    rviz_node = Node(package='rviz2', executable='rviz2',
                     arguments=['-d', rviz_config],
                     parameters=[{'use_sim_time': True}],
                     condition=IfCondition(rviz))

    # keyboard teleop in its own window (xterm)
    teleop = Node(package='teleop_twist_keyboard', executable='teleop_twist_keyboard',
                  parameters=[{'speed': speed, 'turn': turn, 'use_sim_time': True}],
                  prefix='xterm -e', output='screen')

    # HW1 nodes 
    hw1_nodes = [
        Node(package='smart_vacuum', executable='hardware_driver_node',
             parameters=[{'use_sim_time': True}], output='screen'),
        Node(package='smart_vacuum', executable='map_loader_node',
             parameters=[{'use_sim_time': True}], output='screen'),
        Node(package='smart_vacuum', executable='task_manager_node',
             parameters=[{'use_sim_time': True}], output='screen'),
    ]

    return LaunchDescription([
        DeclareLaunchArgument('use_camera', default_value='true'),
        DeclareLaunchArgument('rviz', default_value='true'),
        DeclareLaunchArgument('speed', default_value='0.2'),
        DeclareLaunchArgument('turn', default_value='0.8'),
        gz_sim, spawn, bridge, rsp, odom_tf, rviz_node, teleop,
    ] + hw1_nodes)
