
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    battery_node = Node(
        package='rover_basics',
        executable='battery_node',
        name='battery_node',
        output='screen'
    )

    mode_server = Node(
        package='rover_basics',
        executable='mode_server',
        name='mode_server',
        output='screen'
    )

    return LaunchDescription([
        battery_node,
        mode_server
    ])
