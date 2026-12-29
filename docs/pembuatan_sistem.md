# Pembuatan Sistem Virtual Nurse Call

## 1. Gambaran Umum Sistem

Virtual Nurse Call System merupakan sistem simulasi pemanggilan perawat di rumah sakit yang dikembangkan menggunakan Robot Operating System 2 (ROS 2) dan bahasa pemrograman Python.

Sistem ini dirancang untuk menyimulasikan proses pasien meminta bantuan perawat melalui input keyboard. Perintah yang dimasukkan akan dikirimkan melalui komunikasi Publisher-Subscriber pada ROS 2, kemudian diterima oleh node Subscriber untuk menampilkan notifikasi pada terminal.

Sistem terdiri dari dua node utama:

1. **`patient_call_node` (Publisher):** menerima input keyboard dan mengirimkan pesan panggilan atau pembatalan melalui topic ROS 2.
2. **`nurse_alert_node` (Subscriber):** menerima pesan dari Publisher dan menampilkan notifikasi status panggilan pasien pada terminal.

Sistem dibuat secara virtual tanpa menggunakan sensor, Arduino, ESP32, maupun perangkat keras tambahan.

## 2. Arsitektur dan Alur Kerja Sistem

Alur kerja Virtual Nurse Call System dimulai ketika pengguna memasukkan perintah melalui keyboard pada terminal Publisher.

Perintah yang diterima Publisher kemudian dikirimkan melalui topic `/nurse_call` menggunakan tipe pesan `std_msgs/msg/String`. Selanjutnya, Subscriber menerima pesan tersebut dan memprosesnya untuk menampilkan notifikasi sesuai status panggilan.

### 2.1 Diagram Alur Sistem

```text
       INPUT KEYBOARD
              |
              v
      PATIENT_CALL_NODE
          Publisher
              |
              v
         /nurse_call
      std_msgs/msg/String
              |
              v
       NURSE_ALERT_NODE
          Subscriber
              |
              v
      NOTIFIKASI TERMINAL
              |
       -----------------
       |               |
    CALL             CANCEL
       |               |
       v               v
 Pasien membutuhkan  Panggilan pasien
 bantuan perawat     dibatalkan
```

### 2.2 Komponen Komunikasi

| Komponen | Nama | Fungsi |
|---|---|---|
| Publisher | `patient_call_node` | Menerima input keyboard dan mengirimkan pesan |
| Subscriber | `nurse_alert_node` | Menerima pesan dan menampilkan notifikasi |
| Topic | `/nurse_call` | Jalur komunikasi antarnode |
| Message Type | `std_msgs/msg/String` | Format pesan berupa teks |
| Input | Keyboard | Memasukkan perintah panggilan |
| Output | Terminal | Menampilkan notifikasi status panggilan

3. Persiapan Workspace ROS 2

Workspace digunakan sebagai tempat penyimpanan package dan program ROS 2 yang dikembangkan.

Pada proyek ini, workspace diberi nama ros2_smart_ws dan disimpan pada direktori C:\dev.

3.1 Mengaktifkan Lingkungan ROS 2

ROS 2 Lyrical dijalankan menggunakan environment Pixi.

Buka Command Prompt, kemudian masuk ke direktori instalasi ROS 2:

cd /d C:\dev\lyrical\ros2-windows 

Aktifkan environment Pixi:

pixi shell

Selanjutnya, aktifkan environment ROS 2:

call C:\dev\lyrical\ros2-windows\local_setup.bat

Apabila muncul warning mengenai RTI Connext DDS tetapi perintah ROS 2 tetap dapat digunakan, proses dapat dilanjutkan. Pada lingkungan pengembangan ini, warning tersebut tidak menghalangi eksekusi sistem.

Catatan: Jika terminal sudah menampilkan (pixi_ros2_lyrical), environment Pixi telah aktif sehingga perintah pixi shell tidak perlu dijalankan kembali.

3.2 Membuat Workspace

Workspace dibuat menggunakan perintah:

if not exist C:\dev\ros2_smart_ws mkdir C:\dev\ros2_smart_ws

Kemudian buat direktori src:

if not exist C:\dev\ros2_smart_ws\src mkdir C:\dev\ros2_smart_ws\src

Masuk ke direktori src:

cd /d C:\dev\ros2_smart_ws\src

Folder src digunakan sebagai tempat penyimpanan package ROS 2.

4. Pembuatan Package ROS 2

Package dibuat menggunakan build type ament_python karena seluruh node dikembangkan menggunakan bahasa pemrograman Python.

Jalankan perintah berikut dari direktori src:

ros2 pkg create --build-type ament_python --license Apache-2.0 ros2_smart_system --dependencies rclpy std_msgs

Package yang dihasilkan bernama ros2_smart_system.

Dependensi yang digunakan:

rclpy: library Python untuk membuat dan menjalankan node ROS 2.

std_msgs: menyediakan tipe pesan String untuk mengirimkan informasi panggilan pasien.

Setelah package berhasil dibuat, struktur folder awal akan terbentuk secara otomatis.

5. Pembuatan Node Publisher

Node Publisher diberi nama patient_call_node dan dibuat menggunakan file patient_call_node.py.

Node ini berfungsi menerima input keyboard dari pengguna, kemudian mengirimkan perintah ke topic /nurse_call.

5.1 Pembuatan File Publisher

Buat file patient_call_node.py pada direktori:

ros2_smart_system/ros2_smart_system/

Isi program:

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

5.2 Fungsi Publisher

Publisher menyediakan tiga perintah utama yang dimasukkan melalui keyboard.

Input

Fungsi

CALL

Mengirimkan permintaan bantuan perawat

CANCEL

Mengirimkan pembatalan panggilan

EXIT

Mengakhiri program Publisher

Input diproses dengan mengubah teks menjadi huruf kecil dan menghapus spasi pada bagian awal maupun akhir. Setelah itu, perintah diterjemahkan menjadi status CALL atau CANCEL dan dikirimkan menggunakan pesan bertipe String.

Publisher menerbitkan pesan melalui topic /nurse_call.

6. Pembuatan Node Subscriber

Node Subscriber diberi nama nurse_alert_node dan dibuat menggunakan file nurse_alert_node.py.

Node ini berfungsi menerima pesan dari Publisher melalui topic /nurse_call, kemudian menampilkan notifikasi sesuai status yang diterima.

6.1 Pembuatan File Subscriber

Buat file nurse_alert_node.py pada direktori yang sama dengan file Publisher:

ros2_smart_system/ros2_smart_system/

Isi program:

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

        else:

            self.get_logger().warning(
                "Perintah tidak dikenali."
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

6.2 Fungsi Subscriber

Subscriber menggunakan fungsi create_subscription() untuk menerima pesan dari topic /nurse_call.

Pesan yang diterima kemudian diproses menggunakan fungsi listener_callback().

Respons yang ditampilkan adalah:

Pesan diterima

Respons Subscriber

CALL

PASIEN MEMBUTUHKAN BANTUAN PERAWAT!

CANCEL

PANGGILAN PASIEN TELAH DIBATALKAN.

Dengan demikian, Subscriber berfungsi sebagai penerima dan pemroses informasi status panggilan pasien.

7. Konfigurasi Package

Setelah kedua node dibuat, konfigurasi package disesuaikan agar program dapat dikenali dan dijalankan menggunakan perintah ROS 2.

7.1 Konfigurasi setup.py

File setup.py digunakan untuk mendaftarkan executable kedua node.

Bagian entry_points yang digunakan:

entry_points={
    'console_scripts': [
        'patient_call_node = ros2_smart_system.patient_call_node:main',
        'nurse_alert_node = ros2_smart_system.nurse_alert_node:main',
    ],
},

Pendaftaran tersebut menghubungkan nama executable dengan fungsi main() pada masing-masing file Python.

7.2 Konfigurasi setup.cfg

Pastikan file setup.cfg berisi:

[develop]
script_dir=$base/lib/ros2_smart_system

[install]
install_scripts=$base/lib/ros2_smart_system

7.3 Konfigurasi package.xml

File package.xml digunakan untuk mendefinisikan identitas package dan dependensi yang diperlukan.

Dependensi utama yang digunakan adalah:

<depend>rclpy</depend>
<depend>std_msgs</depend>

Build type yang digunakan:

<export>
    <build_type>ament_python</build_type>
</export>

Dengan konfigurasi tersebut, package dapat digunakan untuk menjalankan kedua node Python.

8. Proses Build Package

Setelah package, node, dan konfigurasi selesai dibuat, dilakukan proses build menggunakan Colcon.

Masuk ke direktori utama workspace:

cd /d C:\dev\ros2_smart_ws

Jalankan proses build:

colcon build --merge-install --packages-select ros2_smart_system

Perintah tersebut digunakan untuk membangun package ros2_smart_system.

Apabila build berhasil, akan muncul informasi bahwa package telah selesai dibangun.

Selanjutnya, aktifkan hasil build workspace:

call install\local_setup.bat

Untuk memeriksa apakah kedua executable sudah terdaftar, jalankan:

ros2 pkg executables ros2_smart_system

Hasil yang diharapkan:

ros2_smart_system nurse_alert_node
ros2_smart_system patient_call_node

9. Menjalankan Virtual Nurse Call System

Sistem dijalankan menggunakan dua terminal Command Prompt yang berbeda agar Publisher dan Subscriber dapat berjalan secara bersamaan.

Sebelum menjalankan node pada terminal baru, aktifkan environment ROS 2 dan workspace terlebih dahulu.

9.1 Terminal 1 – Menjalankan Subscriber

Aktifkan environment Pixi dan ROS 2:

cd /d C:\dev\lyrical\ros2-windows
pixi shell

call C:\dev\lyrical\ros2-windows\local_setup.bat

Masuk ke workspace:

cd /d C:\dev\ros2_smart_ws

Aktifkan hasil build:

call install\local_setup.bat

Jalankan Subscriber:

ros2 run ros2_smart_system nurse_alert_node

Setelah berhasil, Subscriber akan menampilkan pesan bahwa node telah berjalan dan sedang menunggu panggilan pasien.

Biarkan terminal tersebut tetap aktif.

9.2 Terminal 2 – Menjalankan Publisher

Buka Command Prompt kedua, kemudian aktifkan environment Pixi:

cd /d C:\dev\lyrical\ros2-windows
pixi shell

Aktifkan ROS 2:

call C:\dev\lyrical\ros2-windows\local_setup.bat

Masuk ke workspace:

cd /d C:\dev\ros2_smart_ws

Aktifkan workspace:

call install\local_setup.bat

Jalankan Publisher:

ros2 run ros2_smart_system patient_call_node

Setelah berhasil, akan muncul menu Virtual Nurse Call System yang menyediakan perintah CALL, CANCEL, dan EXIT.

9.3 Pengoperasian Sistem

Setelah Publisher dan Subscriber berjalan, masukkan perintah melalui terminal Publisher.

Perintah

Proses

Respons

CALL

Publisher mengirim status panggilan

Subscriber menampilkan notifikasi pasien membutuhkan bantuan

CANCEL

Publisher mengirim status pembatalan

Subscriber menampilkan notifikasi panggilan dibatalkan

EXIT

Publisher mengakhiri program

Publisher berhenti berjalan

Setiap perintah dimasukkan dengan menekan tombol Enter.

10. Pengujian Komunikasi Antar-Node

Pengujian dilakukan untuk memastikan komunikasi Publisher dan Subscriber melalui topic ROS 2 berjalan dengan baik.

10.1 Pemeriksaan Node

Jalankan perintah:

ros2 node list

Hasil yang diharapkan:

/nurse_alert_node
/patient_call_node

Hasil tersebut menunjukkan bahwa kedua node sudah aktif.

10.2 Pemeriksaan Topic

Jalankan:

ros2 topic list

Pastikan topic berikut muncul:

/nurse_call

10.3 Pemeriksaan Tipe Pesan dan Koneksi

Jalankan:

ros2 topic info /nurse_call

Informasi yang diharapkan:

Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1

Informasi tersebut menunjukkan bahwa terdapat satu Publisher dan satu Subscriber yang menggunakan topic /nurse_call.

10.4 Pengujian Pengiriman Pesan

Pengujian dilakukan dengan memasukkan perintah CALL dan CANCEL melalui terminal Publisher.

Hasil pengujian yang diharapkan:

Ketika Publisher menerima perintah CALL, pesan status dikirimkan melalui topic /nurse_call.

Subscriber menerima pesan CALL dan menampilkan notifikasi bahwa pasien membutuhkan bantuan perawat.

Ketika Publisher menerima perintah CANCEL, pesan pembatalan dikirimkan melalui topic yang sama.

Subscriber menerima pesan CANCEL dan menampilkan informasi bahwa panggilan pasien telah dibatalkan.

11. Visualisasi Menggunakan RQT Graph

RQT Graph digunakan untuk menampilkan hubungan komunikasi antara Publisher dan Subscriber dalam sistem ROS 2.

Jalankan kedua node terlebih dahulu. Kemudian buka terminal baru dan aktifkan environment ROS 2 serta workspace.

Jalankan perintah:

ros2 run rqt_graph rqt_graph

Pilih tampilan Nodes/Topics (active) dan lakukan refresh apabila diperlukan.

Hubungan komunikasi yang diharapkan adalah:

/patient_call_node
        |
        | /nurse_call
        |
        v
/nurse_alert_node

Hasil RQT Graph digunakan untuk membuktikan bahwa kedua node telah saling terhubung melalui topic /nurse_call.

12. Dokumentasi Hasil Pengujian

Dokumentasi visual dari proses pembuatan dan pengujian sistem disimpan dalam folder docs/images/.

12.1 Struktur Folder Package

Berikut merupakan struktur package ROS 2 yang digunakan pada Virtual Nurse Call System.



12.2 Pengujian Publisher

Screenshot berikut menunjukkan proses Publisher menerima input keyboard dan mengirimkan status panggilan serta pembatalan.



12.3 Pengujian Subscriber

Screenshot berikut menunjukkan Subscriber menerima pesan dari Publisher dan menampilkan notifikasi status panggilan pasien.



12.4 Pengujian Keseluruhan Sistem

Pengujian keseluruhan dilakukan dengan menjalankan Publisher dan Subscriber secara bersamaan.



12.5 RQT Graph

Berikut merupakan visualisasi hubungan komunikasi antara node Publisher dan Subscriber melalui topic /nurse_call.



13. Kesimpulan

Virtual Nurse Call System berhasil dikembangkan menggunakan ROS 2 dan Python dengan menerapkan komunikasi Publisher-Subscriber.

Node patient_call_node berfungsi menerima input keyboard dan mengirimkan status panggilan pasien melalui topic /nurse_call. Node nurse_alert_node menerima pesan tersebut dan menampilkan notifikasi sesuai status panggilan yang dikirimkan.

Berdasarkan pengujian, perintah pemanggilan dan pembatalan dapat dikirimkan serta diterima oleh kedua node. Hubungan komunikasi antar-node juga dapat divisualisasikan menggunakan RQT Graph.

Sistem ini menunjukkan penerapan dasar komunikasi antar-node pada ROS 2 dalam bentuk simulasi pemanggilan perawat tanpa menggunakan perangkat keras tambahan.

Catatan: Virtual Nurse Call System merupakan simulasi untuk keperluan pembelajaran dan tidak digunakan sebagai perangkat pemanggilan perawat pada pelayanan rumah sakit sesungguhnya.
