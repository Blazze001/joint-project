#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class MaxRangeReader(Node):
    def __init__(self):
        super().__init__('range_reader')
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            qos_profile_sensor_data
        )
        self.get_logger().info('Started listening to /scan...')

    def scan_callback(self, msg: LaserScan):
        valid_ranges = [
            r for r in msg.ranges
            if math.isfinite(r) and msg.range_min <= r <= msg.range_max
        ]

        if valid_ranges:
            max_range = max(valid_ranges)
            min_range = min(valid_ranges)
            self.get_logger().info(f'Max: {max_range:.3f}, Min: {min_range:.3f}')
        else:
            self.get_logger().info('No valid readings in this scan')


def main(args=None):
    rclpy.init(args=args)
    node = MaxRangeReader()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
