import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class NurseAlertNode(Node):

    def __init__(self):
        super().__init__('nurse_alert_node')

        self.subscription = self.create_subscription(
            String,
            '/nurse_call',
            self.listener_callback,
            10
        )

        self.get_logger().info(
            'Nurse Alert Node berhasil dijalankan!'
        )

    def listener_callback(self, msg):

        if msg.data == "CALL":
            self.get_logger().warning(
                "PASIEN MEMBUTUHKAN BANTUAN PERAWAT!"
            )

        elif msg.data == "CANCEL":
            self.get_logger().info(
                "PANGGILAN PASIEN TELAH DIBATALKAN."
            )


def main(args=None):
    rclpy.init(args=args)
    node = NurseAlertNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

