# joint-project
note :
 rplidar_node = Node(
        package='rplidar_ros',
        executable='rplidar_node',  
        output='screen',
        parameters=[{
            'serial_port': '/dev/my_rplidar_ftdi', 
            'serial_baudrate': 115200,  
            'frame_id': 'lidar_link',
            'inverted': False,
            'angle_compensate': True,
            # 'scan_mode': 'Express',
        }],
        prefix=['taskset -c 2'], # Core 2: LiDAR Pipeline
    #    condition=UnlessCondition(use_sim_time)
    )
