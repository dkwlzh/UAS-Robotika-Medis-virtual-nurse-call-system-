import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class NurseAlertNode(Node):

    def __init__(self):
        super().__init__('nurse_alert_node')

        self.subscription = self.create_subscription(
            String,
            '/nurse_call/status',
            self.listener_callback,
            10
        )

        self.get_logger().info(
            'Sistem notifikasi perawat aktif!'
        )

    def listener_callback(self, msg):
        if msg.data == 'CALL':
            self.get_logger().warn(
                'PASIEN MEMBUTUHKAN PERAWAT!'
            )

        elif msg.data == 'CANCEL':
            self.get_logger().info(
                'Panggilan pasien dibatalkan.'
            )


def main(args=None):
    rclpy.init(args=args)
    node = NurseAlertNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

