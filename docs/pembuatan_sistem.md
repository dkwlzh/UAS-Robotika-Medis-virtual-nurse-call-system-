# Pembuatan Sistem Virtual Nurse Call

## 1. Gambaran Umum Sistem

Virtual Nurse Call System merupakan simulasi sistem pemanggilan perawat menggunakan ROS 2 dan Python. Sistem dikembangkan dengan memanfaatkan komunikasi Publisher-Subscriber serta antarmuka Graphical User Interface (GUI).

Input utama sistem dilakukan melalui tombol CALL dan CANCEL pada GUI. Perintah tersebut digunakan untuk menyimulasikan pasien yang meminta bantuan perawat atau membatalkan panggilan.

Sistem utama terdiri dari dua node, yaitu:

1. **`patient_call_node` (Publisher):** bertugas mengirimkan informasi status panggilan pasien melalui topic ROS 2.
2. **`nurse_alert_node` (Subscriber):** menerima pesan dari Publisher dan menampilkan notifikasi status panggilan pada terminal.

GUI digunakan sebagai antarmuka tambahan untuk memberikan input dan menampilkan informasi status panggilan melalui dashboard.

## 2. Alur Kerja Sistem

Alur kerja sistem dimulai ketika pengguna menekan tombol CALL atau CANCEL pada GUI. Perintah tersebut kemudian diteruskan melalui komunikasi ROS 2 untuk diproses oleh node yang terkait.

### 2.1 Diagram Alur Sistem

```text
          INPUT GUI
              |
       -------------
       |           |
      CALL       CANCEL
       |           |
       -------------
              |
              v
     KOMUNIKASI ROS 2
              |
              v
    PUBLISHER NODE
  patient_call_node
              |
              v
       /nurse_call
              |
              v
    SUBSCRIBER NODE
   nurse_alert_node
              |
       -------------
       |           |
       v           v
   DASHBOARD    NOTIFIKASI
      GUI        TERMINAL
```

### 2.2 Input dan Output Sistem

| Komponen | Keterangan |
|---|---|
| Input | Tombol CALL dan CANCEL pada GUI |
| Publisher | `patient_call_node` |
| Subscriber | `nurse_alert_node` |
| Topic | `/nurse_call` |
| Message Type | `std_msgs/msg/String` |
| Output | Dashboard GUI dan notifikasi status panggilan pada terminal |

## 3. Persiapan Workspace ROS 2

Workspace digunakan sebagai tempat penyimpanan package dan program ROS 2 yang dikembangkan.

Pada proyek ini, workspace diberi nama ros2_smart_ws dan disimpan pada direktori C:\dev.

### 3.1 Mengaktifkan Lingkungan ROS 2

ROS 2 Lyrical dijalankan menggunakan environment Pixi.

Buka Command Prompt, kemudian masuk ke direktori instalasi ROS 2:

```cd /d C:\dev\lyrical\ros2-windows``` 

Aktifkan environment Pixi:

```pixi shell```

Selanjutnya, aktifkan environment ROS 2:

```call C:\dev\lyrical\ros2-windows\local_setup.bat```

Apabila muncul warning mengenai RTI Connext DDS tetapi perintah ROS 2 tetap dapat digunakan, proses dapat dilanjutkan. Pada lingkungan pengembangan ini, warning tersebut tidak menghalangi eksekusi sistem.

Catatan: Jika terminal sudah menampilkan `pixi_ros2_lyrical`, environment Pixi telah aktif sehingga perintah `pixi shell` tidak perlu dijalankan kembali.

### 3.2 Membuat Workspace

Workspace dibuat menggunakan perintah:

```if not exist C:\dev\ros2_smart_ws mkdir C:\dev\ros2_smart_ws```

Kemudian buat direktori src:

```if not exist C:\dev\ros2_smart_ws\src mkdir C:\dev\ros2_smart_ws\src```

Masuk ke direktori src:

```cd /d C:\dev\ros2_smart_ws\src```

Folder src digunakan sebagai tempat penyimpanan package ROS 2.

## 4. Pembuatan Package ROS 2

Package dibuat menggunakan build type `ament_python` karena seluruh node dikembangkan menggunakan bahasa pemrograman Python.

Jalankan perintah berikut dari direktori src:

```ros2 pkg create --build-type ament_python --license Apache-2.0 ros2_smart_system --dependencies rclpy std_msgs```

Package yang dihasilkan bernama `ros2_smart_system`.

Dependensi yang digunakan:

`rclpy`: library Python untuk membuat dan menjalankan node ROS 2.

`std_msgs`: menyediakan tipe pesan String untuk mengirimkan informasi panggilan pasien.

Setelah package berhasil dibuat, struktur folder awal akan terbentuk secara otomatis.

## 5. Pembuatan Node Publisher

Node Publisher diberi nama `patient_call_node` dan dibuat menggunakan file `patient_call_node.py`.

Node ini berfungsi menerima input keyboard dari pengguna, kemudian mengirimkan perintah ke topic `/nurse_call`.

### 5.1 Pembuatan File Publisher

Node Publisher dibuat menggunakan file `patient_call_node.py`. Node ini berfungsi menerima input keyboard dan mengirimkan pesan melalui topic `/nurse_call`.

```python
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
                f'Mengirim status: DIL0'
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
```

### 5.2 Fungsi Publisher

Publisher menyediakan tiga perintah utama yang dimasukkan melalui keyboard.

| Input | Fungsi |
|---|---|
| `CALL` | Mengirimkan permintaan bantuan perawat |
| `CANCEL` | Mengirimkan pembatalan panggilan |
| `EXIT` | Mengakhiri program Publisher |

Input diproses dengan mengubah teks menjadi huruf kecil dan menghapus spasi pada bagian awal maupun akhir. Setelah itu, perintah diterjemahkan menjadi status `CALL` atau `CANCEL` dan dikirimkan menggunakan pesan bertipe `String`.

Publisher menerbitkan pesan melalui topic `/nurse_call`.

## 6. Pembuatan Node Subscriber

Node Subscriber diberi nama `nurse_alert_node` dan dibuat menggunakan file `nurse_alert_node.py`.

Node ini berfungsi menerima pesan dari Publisher melalui topic `/nurse_call`, kemudian menampilkan notifikasi sesuai status yang diterima.

### 6.1 Pembuatan File Subscriber

Node Subscriber dibuat menggunakan file `nurse_alert_node.py`. Node ini berfungsi menerima pesan dari Publisher melalui topic `/nurse_call`, kemudian menampilkan notifikasi sesuai status panggilan pasien.

Buat file `nurse_alert_node.py` pada direktori:

```text
ros2_smart_system/ros2_smart_system/
```

Isi program:

```python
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
```
### 6.2 Fungsi Subscriber

Subscriber menggunakan fungsi `create_subscription()` untuk menerima pesan dari topic `/nurse_call`.

Pesan yang diterima diproses melalui fungsi `listener_callback()` untuk menentukan notifikasi yang akan ditampilkan.

Respons Subscriber berdasarkan pesan yang diterima adalah sebagai berikut:

| Pesan Diterima | Respons Subscriber |
|---|---|
| `CALL` | PASIEN MEMBUTUHKAN BANTUAN PERAWAT! |
| `CANCEL` | PANGGILAN PASIEN TELAH DIBATALKAN. |

Dengan demikian, Subscriber berfungsi sebagai penerima dan pemroses informasi status panggilan pasien yang dikirimkan oleh Publisher.

## 7. Pengembangan Graphical User Interface (GUI)

Selain menggunakan komunikasi Publisher dan Subscriber, sistem dilengkapi dengan Graphical User Interface (GUI) sebagai antarmuka tambahan untuk mempermudah interaksi pengguna.

GUI dikembangkan menggunakan Python Tkinter dan digunakan untuk menyimulasikan proses pemanggilan perawat melalui tampilan visual.

### 7.1 Fitur GUI

GUI menyediakan beberapa fitur utama sebagai berikut:

| Komponen | Fungsi |
|---|---|
| Tombol CALL | Mengirim permintaan bantuan perawat |
| Tombol CANCEL | Membatalkan panggilan pasien |
| Pilihan kamar | Memilih kamar pasien |
| Status panggilan | Menampilkan kondisi panggilan pasien |
| Total panggilan | Menampilkan jumlah panggilan |
| Panggilan terakhir | Menampilkan informasi waktu panggilan |
| Riwayat notifikasi | Menampilkan catatan aktivitas panggilan |

### 7.2 Input dan Output GUI

Input diberikan melalui tombol CALL dan CANCEL yang tersedia pada antarmuka GUI. Perintah tersebut digunakan untuk mengirimkan status panggilan pasien melalui komunikasi ROS 2.

Output ditampilkan melalui dashboard GUI berupa status panggilan, jumlah panggilan, informasi kamar, dan riwayat notifikasi. Selain itu, Subscriber juga menampilkan notifikasi status panggilan melalui terminal.

### 7.3 Dokumentasi Pengujian GUI

Dokumentasi hasil pengujian GUI, termasuk tampilan dashboard dan respons tombol CALL serta CANCEL, akan dilengkapi pada bagian pengujian GUI oleh anggota kelompok yang bertanggung jawab terhadap pengembangan antarmuka.

## 8. Konfigurasi Package

Setelah kedua node dibuat, konfigurasi package disesuaikan agar program dapat dikenali dan dijalankan menggunakan perintah ROS 2.

### 8.1 Konfigurasi setup.py

File `setup.py` digunakan untuk mendaftarkan kedua node agar dapat dijalankan melalui perintah `ros2 run`.

Bagian `entry_points` pada file `setup.py` adalah sebagai berikut:

```python
entry_points={
    'console_scripts': [
        'patient_call_node = ros2_smart_system.patient_call_node:main',
        'nurse_alert_node = ros2_smart_system.nurse_alert_node:main',
    ],
},
```

Konfigurasi tersebut menghubungkan nama executable dengan fungsi `main()` pada masing-masing file Python.

### 8.2 Konfigurasi setup.cfg

File `setup.cfg` digunakan untuk menentukan lokasi penyimpanan executable package Python.

Isi file `setup.cfg`:

```ini
[develop]
script_dir=$base/lib/ros2_smart_system

[install]
install_scripts=$base/lib/ros2_smart_system
```

### 8.3 Konfigurasi package.xml

File `package.xml` berfungsi menyimpan informasi package dan dependensi yang diperlukan.

Dependensi utama yang digunakan:

```xml
<depend>rclpy</depend>
<depend>std_msgs</depend>
```

Build type yang digunakan:

```xml
<export>
    <build_type>ament_python</build_type>
</export>
```

`rclpy` digunakan untuk membuat node ROS 2 menggunakan Python, sedangkan `std_msgs` menyediakan tipe pesan `String` untuk komunikasi antar-node.

## 9. Proses Build Package

Setelah pembuatan node dan konfigurasi package selesai, langkah selanjutnya adalah melakukan build menggunakan Colcon.

### 9.1 Menjalankan Build

Buka Command Prompt yang sudah mengaktifkan environment Pixi dan ROS 2.

Masuk ke direktori workspace:

```bat
cd /d C:\dev\ros2_smart_ws
```

Jalankan proses build:

```bat
colcon build --merge-install --packages-select ros2_smart_system
```

Apabila proses berhasil, terminal akan menampilkan informasi bahwa package telah selesai dibangun.

Hasil yang diharapkan:

```text
Starting >>> ros2_smart_system
Finished <<< ros2_smart_system

Summary: 1 package finished
```

### 9.2 Mengaktifkan Package

Setelah proses build berhasil, aktifkan workspace menggunakan perintah:

```bat
call install\local_setup.bat
```

### 9.3 Memeriksa Executable Node

Untuk memastikan kedua node telah terdaftar, jalankan:

```bat
ros2 pkg executables ros2_smart_system
```

Hasil yang diharapkan:

```text
ros2_smart_system nurse_alert_node
ros2_smart_system patient_call_node
```

Apabila kedua executable muncul, package sudah dapat digunakan untuk menjalankan Publisher dan Subscriber.

## 10. Menjalankan Virtual Nurse Call System

Sistem dijalankan menggunakan dua terminal Command Prompt yang berbeda agar Publisher dan Subscriber dapat berjalan secara bersamaan.

Sebelum menjalankan setiap node pada terminal baru, environment Pixi, ROS 2, dan workspace harus diaktifkan terlebih dahulu.

### 10.1 Terminal 1 - Menjalankan Subscriber

Buka Command Prompt pertama.

Masuk ke direktori instalasi ROS 2:

```bat
cd /d C:\dev\lyrical\ros2-windows
```

Aktifkan environment Pixi:

```bat
pixi shell
```

Aktifkan ROS 2:

```bat
call C:\dev\lyrical\ros2-windows\local_setup.bat
```

Masuk ke workspace:

```bat
cd /d C:\dev\ros2_smart_ws
```

Aktifkan package:

```bat
call install\local_setup.bat
```

Jalankan Subscriber:

```bat
ros2 run ros2_smart_system nurse_alert_node
```

Setelah berhasil dijalankan, terminal akan menampilkan informasi bahwa Nurse Alert Node telah aktif dan menunggu pesan panggilan pasien.

Biarkan terminal ini tetap berjalan agar dapat menerima pesan dari Publisher.

### 10.2 Terminal 2 - Menjalankan Publisher

Buka Command Prompt kedua.

Masuk ke direktori instalasi ROS 2:

```bat
cd /d C:\dev\lyrical\ros2-windows
```

Aktifkan environment Pixi:

```bat
pixi shell
```

Aktifkan ROS 2:

```bat
call C:\dev\lyrical\ros2-windows\local_setup.bat
```

Masuk ke workspace:

```bat
cd /d C:\dev\ros2_smart_ws
```

Aktifkan package:

```bat
call install\local_setup.bat
```

Jalankan Publisher:

```bat
ros2 run ros2_smart_system patient_call_node
```

Setelah berhasil, terminal akan menampilkan menu Virtual Nurse Call System yang menyediakan tiga perintah utama, yaitu `CALL`, `CANCEL`, dan `EXIT`.

### 10.3 Pengoperasian Sistem

Setelah Publisher dan Subscriber berjalan, pengguna dapat memasukkan perintah melalui terminal Publisher.

| Perintah | Proses | Respons |
|---|---|---|
| `CALL` | Publisher mengirim status panggilan | Subscriber menampilkan notifikasi pasien membutuhkan bantuan perawat |
| `CANCEL` | Publisher mengirim status pembatalan | Subscriber menampilkan notifikasi panggilan dibatalkan |
| `EXIT` | Publisher menghentikan program | Publisher berhenti berjalan |

Setiap perintah dimasukkan melalui keyboard dan diakhiri dengan menekan tombol Enter.

## 11. Pengujian Komunikasi Antar-Node

Pengujian dilakukan untuk memastikan komunikasi antara Publisher dan Subscriber melalui topic ROS 2 berjalan dengan baik.

### 11.1 Pemeriksaan Node

Untuk mengetahui node yang sedang berjalan, gunakan perintah:

```bat
ros2 node list
```

Hasil yang diharapkan:

```text
/nurse_alert_node
/patient_call_node
```

Hasil tersebut menunjukkan bahwa kedua node telah aktif dalam sistem ROS 2.

### 11.2 Pemeriksaan Topic

Untuk memeriksa topic yang digunakan, jalankan:

```bat
ros2 topic list
```

Topic yang harus muncul:

```text
/nurse_call
```

### 11.3 Pemeriksaan Tipe Pesan dan Koneksi

Untuk memeriksa tipe pesan serta jumlah Publisher dan Subscriber, jalankan:

```bat
ros2 topic info /nurse_call
```

Hasil yang diharapkan:

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Informasi tersebut menunjukkan bahwa terdapat satu Publisher dan satu Subscriber yang menggunakan topic `/nurse_call`.

### 11.4 Pengujian Perintah CALL

Pengujian pertama dilakukan dengan memasukkan perintah berikut pada terminal Publisher:

```text
call
```

Publisher akan mengirim pesan `CALL` melalui topic `/nurse_call`.

Subscriber kemudian menampilkan notifikasi:

```text
PASIEN MEMBUTUHKAN BANTUAN PERAWAT!
```

Pengujian ini menunjukkan bahwa perintah panggilan pasien berhasil dikirim dan diterima oleh Subscriber.

### 11.5 Pengujian Perintah CANCEL

Pengujian kedua dilakukan dengan memasukkan:

```text
cancel
```

Publisher mengirim pesan `CANCEL` melalui topic `/nurse_call`.

Subscriber kemudian menampilkan notifikasi:

```text
PANGGILAN PASIEN TELAH DIBATALKAN.
```

Pengujian ini menunjukkan bahwa proses pembatalan panggilan dapat diterima dan diproses oleh Subscriber.

### 11.6 Hasil Pengujian

| No. | Input | Hasil yang Diharapkan | Keterangan |
|---|---|---|---|
| 1 | `CALL` | Notifikasi pasien membutuhkan bantuan muncul | Berhasil |
| 2 | `CANCEL` | Notifikasi panggilan dibatalkan muncul | Berhasil |
| 3 | `EXIT` | Publisher berhenti berjalan | Berhasil |

Berdasarkan pengujian yang dilakukan, Publisher berhasil mengirimkan pesan panggilan dan pembatalan, sedangkan Subscriber berhasil menerima pesan dan menampilkan notifikasi yang sesuai.

## 12. Visualisasi Menggunakan RQT Graph

RQT Graph digunakan untuk memvisualisasikan hubungan komunikasi antara node Publisher dan Subscriber pada ROS 2.

Setelah kedua node dijalankan, buka terminal baru dan aktifkan environment ROS 2 serta workspace.

Kemudian jalankan:

```bat
ros2 run rqt_graph rqt_graph
```

Setelah jendela RQT Graph terbuka, pilih tampilan `Nodes/Topics (active)` dan lakukan refresh apabila diperlukan.

Hubungan komunikasi yang diharapkan:

```text
/patient_call_node
        |
        | /nurse_call
        |
        v
/nurse_alert_node
```

Visualisasi tersebut menunjukkan bahwa `patient_call_node` berperan sebagai Publisher, sedangkan `nurse_alert_node` berperan sebagai Subscriber. Keduanya berkomunikasi melalui topic `/nurse_call`.

## 13. Dokumentasi Hasil Pengujian

Dokumentasi visual digunakan untuk menunjukkan hasil pembuatan dan pengujian Virtual Nurse Call System.

Seluruh screenshot disimpan pada folder `docs/images/`.

### 13.1 Struktur Folder Package

Gambar berikut menunjukkan struktur package ROS 2 yang telah dibuat, termasuk file konfigurasi dan kedua node Python.

![Struktur Folder Package](images/package_tree.png)

### 13.2 Pengujian Publisher

Screenshot berikut menunjukkan proses Publisher menerima input keyboard serta mengirimkan status panggilan dan pembatalan.

![Pengujian Publisher](images/publisher_test.png)

### 13.3 Pengujian Subscriber

Screenshot berikut menunjukkan Subscriber menerima pesan dari Publisher dan menampilkan notifikasi sesuai status panggilan pasien.

![Pengujian Subscriber](images/subscriber_test.png)

### 13.4 Pengujian Keseluruhan Sistem

Pengujian keseluruhan dilakukan dengan menjalankan Publisher dan Subscriber secara bersamaan untuk memastikan komunikasi serta respons kedua node berjalan sesuai rancangan.

![Pengujian Keseluruhan Sistem](images/system_test.png)

### 13.5 RQT Graph

Gambar berikut merupakan hasil visualisasi komunikasi antara Publisher dan Subscriber melalui topic `/nurse_call`.

![RQT Graph Virtual Nurse Call System](images/rqt_graph.jpeg)

## 14. Kesimpulan

Virtual Nurse Call System berhasil dikembangkan menggunakan ROS 2 dan Python dengan menerapkan komunikasi Publisher-Subscriber.

Node `patient_call_node` berfungsi menerima input keyboard dan mengirimkan status panggilan pasien melalui topic `/nurse_call`. Node `nurse_alert_node` menerima pesan tersebut dan menampilkan notifikasi sesuai status panggilan yang dikirimkan.

Berdasarkan pengujian, perintah `CALL` berhasil menghasilkan notifikasi permintaan bantuan perawat, sedangkan perintah `CANCEL` menghasilkan notifikasi pembatalan panggilan.

Komunikasi kedua node juga dapat diperiksa melalui perintah ROS 2 dan divisualisasikan menggunakan RQT Graph.

Dengan demikian, proyek ini menunjukkan penerapan komunikasi antar-node pada ROS 2 dalam bentuk simulasi sistem pemanggilan perawat tanpa menggunakan perangkat keras tambahan.

**Catatan:** Virtual Nurse Call System merupakan simulasi untuk keperluan pembelajaran dan bukan perangkat pemanggilan perawat yang digunakan dalam pelayanan rumah sakit sesungguhnya.
