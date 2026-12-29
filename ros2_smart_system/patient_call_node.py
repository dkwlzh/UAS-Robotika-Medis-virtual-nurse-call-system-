import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PatientCallNode(Node):

    def __init__(self):
        super().__init__('patient_call_node')

        self.publisher_ = self.create_publisher(
            String,
            '/nurse_call',
            10
        )

        self.get_logger().info(
            'Patient Call Node berhasil dijalankan!'
        )

    def run(self):
        print("\n===================================")
        print("      VIRTUAL NURSE CALL SYSTEM")
        print("===================================")
        print("CALL   : Memanggil perawat")
        print("CANCEL : Membatalkan panggilan")
        print("EXIT   : Keluar dari program")
        print("===================================\n")

        while rclpy.ok():
            command = input("Masukkan perintah: ").strip().lower()

            if command == "call":
                status = "CALL"
            elif command == "cancel":
                status = "CANCEL"
            elif command == "exit":
                print("Publisher dihentikan.")
                break
            else:
                print("Perintah tidak valid!")
                continue

            msg = String()
            msg.data = status
            self.publisher_.publish(msg)

            self.get_logger().info(
                f'Mengirim status: {status}'
            )


def main(args=None):
    rclpy.init(args=args)
    node = PatientCallNode()

    try:
        node.run()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

