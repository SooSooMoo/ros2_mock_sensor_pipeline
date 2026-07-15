from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='ros2_sensor_pipeline',
            executable='sensor_node',
            name='sensor_node',
            output='screen'
        ),

        Node(
            package='ros2_sensor_pipeline',
            executable='environment_monitor_node',
            name='environment_monitor_node',
            output='screen'
        ),

    ])