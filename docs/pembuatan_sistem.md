# Pembuatan Sistem Virtual Nurse Call

## 2.1 Persiapan Workspace

Pembuatan sistem diawali dengan menyiapkan workspace ROS 2 sebagai tempat penyimpanan package. Workspace dibuat melalui terminal Ubuntu yang telah terpasang ROS 2.

Jalankan perintah berikut:

```bash
mkdir -p ~/nurse_call_ws/src
cd ~/nurse_call_ws/src
```

Aktifkan environment ROS 2 sesuai distribusi yang digunakan:

```bash
source /opt/ros/<distro>/setup.bash
```

Ganti `<distro>` dengan nama distribusi ROS 2 yang terpasang.

## 2.2 Pembuatan Package

Package dibuat menggunakan sistem build `ament_python` karena node dikembangkan menggunakan bahasa pemrograman Python.

Jalankan perintah:

```bash
ros2 pkg create virtual_nurse_call --build-type ament_python --dependencies rclpy std_msgs
```

Package `virtual_nurse_call` digunakan untuk menyimpan program publisher dan subscriber beserta konfigurasi yang diperlukan.

## 2.3 Pembuatan Node Publisher

Node publisher diberi nama `patient_call_node`. Node ini berfungsi menerima input keyboard dari pengguna dan mengirimkan pesan ke topic `/nurse_call`.

Perintah yang digunakan pada simulasi adalah:

- `c`: Mengirimkan sinyal pemanggilan perawat.
- `r`: Mengirimkan sinyal pembatalan atau reset panggilan.
- `q`: Mengakhiri program publisher.

Pesan dikirim menggunakan tipe data `std_msgs/msg/String`.

## 2.4 Pembuatan Node Subscriber

Node subscriber diberi nama `nurse_alert_node`. Node ini berfungsi menerima pesan yang dikirimkan oleh publisher melalui topic `/nurse_call`.

Ketika pesan pemanggilan diterima, subscriber menampilkan notifikasi pada terminal berupa informasi bahwa pasien sedang memanggil perawat. Ketika pesan reset diterima, terminal menampilkan informasi bahwa panggilan telah dibatalkan.

## 2.5 Konfigurasi Komunikasi Antar-Node

Komunikasi antara kedua node dilakukan menggunakan mekanisme publisher dan subscriber pada ROS 2.

Parameter komunikasi yang digunakan adalah:

| Komponen | Keterangan |
|---|---|
| Publisher | `patient_call_node` |
| Subscriber | `nurse_alert_node` |
| Topic | `/nurse_call` |
| Message Type | `std_msgs/msg/String` |
| Input | Keyboard |
| Output | Notifikasi terminal |

Publisher mengirimkan pesan melalui topic, sedangkan subscriber menerima dan memproses pesan tersebut untuk menghasilkan notifikasi.

## 2.6 Proses Build Package

Setelah pembuatan package dan kedua node selesai, proses build dilakukan dari direktori utama workspace.

```bash
cd ~/nurse_call_ws
colcon build
```

Setelah proses build berhasil, aktifkan workspace:

```bash
source install/setup.bash
```

## 2.7 Menjalankan Sistem

Sistem dijalankan menggunakan dua terminal yang berbeda.

**Terminal 1: Menjalankan Subscriber**

```bash
cd ~/nurse_call_ws
source install/setup.bash
ros2 run virtual_nurse_call nurse_alert
```

**Terminal 2: Menjalankan Publisher**

```bash
cd ~/nurse_call_ws
source install/setup.bash
ros2 run virtual_nurse_call patient_call
```

Setelah kedua node berjalan, masukkan perintah melalui terminal publisher:

| Input | Fungsi |
|---|---|
| `c` | Memanggil perawat |
| `r` | Membatalkan panggilan |
| `q` | Mengakhiri publisher |

Setiap perintah dimasukkan dengan menekan tombol Enter.

## 2.8 Pengujian Komunikasi Sistem

Pengujian dilakukan untuk memastikan publisher dapat mengirimkan pesan dan subscriber dapat menerima serta menampilkan notifikasi.

Pemeriksaan topic dapat dilakukan menggunakan perintah:

```bash
ros2 topic list
```

Untuk memeriksa tipe pesan:

```bash
ros2 topic info /nurse_call
```

Visualisasi hubungan antar-node dapat diperiksa menggunakan:

```bash
ros2 run rqt_graph rqt_graph
```

Hasil pengujian didokumentasikan melalui tangkapan layar yang menunjukkan kedua node berjalan, pesan pemanggilan diterima, serta hubungan komunikasi antar-node pada RQT Graph.

