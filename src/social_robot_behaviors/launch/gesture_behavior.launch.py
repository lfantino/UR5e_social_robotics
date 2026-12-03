"""Start the local gesture manager and, optionally, the table transform."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('gesture_file', description='Absolute path to the gesture YAML'),
        DeclareLaunchArgument('execute', default_value='false'),
        DeclareLaunchArgument('publish_table_tf', default_value='true'),
        Node(
            package='tf2_ros', executable='static_transform_publisher',
            name='gesture_table_tf', output='screen',
            condition=IfCondition(LaunchConfiguration('publish_table_tf')),
            arguments=['0', '0', '0', '0', '0', '1', '0', 'base_link', 'table'],
        ),
        Node(
            package='social_robot_behaviors', executable='gesture_manager_node',
            output='screen', parameters=[{
                'gesture_file': ParameterValue(LaunchConfiguration('gesture_file'), value_type=str),
                'execute': ParameterValue(LaunchConfiguration('execute'), value_type=bool),
            }],
        ),
    ])
