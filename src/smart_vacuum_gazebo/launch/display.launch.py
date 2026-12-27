import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    # path of the installed xacro file
    model = os.path.join(get_package_share_directory('smart_vacuum_gazebo'),
                         'urdf', 'vacuum.urdf.xacro')

    # run "xacro <file>" and use the output text as the parameter value
    robot_description = ParameterValue(
        Command(['xacro ', model]), value_type=str)

    return LaunchDescription([
        Node(package='robot_state_publisher',
             executable='robot_state_publisher',
             parameters=[{'robot_description': robot_description}]),
        Node(package='rviz2', executable='rviz2'),
    ])
