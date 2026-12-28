# Troubleshooting

Dokumentasi ini berisi beberapa kendala yang mungkin ditemukan selama proses instalasi, pembuatan package, dan pengujian Virtual Nurse Call System berbasis ROS 2.

## 1. ROS 2 Tidak Dapat Dikenali

**Kendala:**

Terminal menampilkan pesan bahwa perintah `ros2` tidak ditemukan.

**Penyebab:**

Environment ROS 2 belum diaktifkan atau instalasi ROS 2 belum dilakukan dengan benar.

**Solusi:**

Aktifkan environment ROS 2 menggunakan perintah berikut:

```bash
source /opt/ros/<distro>/setup.bash
```

Ganti `<distro>` sesuai distribusi ROS 2 yang digunakan. Kemudian periksa kembali dengan:

```bash
ros2 --version
```

## 2. Package Tidak Dapat Ditemukan

**Kendala:**

Ketika menjalankan node, terminal menampilkan pesan bahwa package tidak ditemukan.

**Penyebab:**

Workspace belum berhasil di-build atau environment workspace belum diaktifkan.

**Solusi:**

Masuk ke direktori workspace dan lakukan build ulang:

```bash
cd ~/nurse_call_ws
colcon build
```

Kemudian aktifkan workspace:

```bash
source install/setup.bash
```

## 3. Node Tidak Dapat Dijalankan

**Kendala:**

Perintah `ros2 run` menampilkan pesan bahwa executable tidak ditemukan.

**Penyebab:**

Nama executable pada perintah tidak sesuai dengan konfigurasi package atau proses build belum berhasil.

**Solusi:**

Periksa konfigurasi `console_scripts` pada file `setup.py`. Pastikan nama executable sesuai dengan perintah yang digunakan.

Contoh:

```python
'patient_call = virtual_nurse_call.patient_call:main',
'nurse_alert = virtual_nurse_call.nurse_alert:main',
```

Setelah diperbaiki, lakukan build ulang dan aktifkan workspace.

## 4. Pesan Tidak Diterima oleh Subscriber

**Kendala:**

Publisher sudah mengirimkan pesan, tetapi notifikasi tidak muncul pada terminal subscriber.

**Penyebab:**

- Kedua node belum berjalan secara bersamaan.
- Nama topic publisher dan subscriber berbeda.
- Tipe pesan yang digunakan tidak sesuai.

**Solusi:**

Pastikan kedua node menggunakan topic `/nurse_call` dan tipe pesan `std_msgs/msg/String`.

Periksa topic yang tersedia:

```bash
ros2 topic list
```

Periksa informasi komunikasi topic:

```bash
ros2 topic info /nurse_call
```

Pastikan publisher dan subscriber berjalan pada lingkungan ROS 2 yang sama.

## 5. Package Gagal Dibangun

**Kendala:**

Proses `colcon build` mengalami kegagalan.

**Penyebab:**

Beberapa kemungkinan penyebabnya adalah dependensi belum tersedia, terdapat kesalahan penulisan kode, atau konfigurasi package belum sesuai.

**Solusi:**

Periksa kembali file `package.xml`, `setup.py`, dan kode program pada kedua node. Pastikan dependensi `rclpy` dan `std_msgs` telah tersedia.

Build ulang package setelah perbaikan:

```bash
cd ~/nurse_call_ws
colcon build --packages-select virtual_nurse_call
```

## 6. Input Keyboard Tidak Memberikan Respons

**Kendala:**

Perintah pemanggilan atau pembatalan tidak diproses oleh publisher.

**Penyebab:**

Input belum dimasukkan sesuai format yang ditentukan atau program publisher tidak sedang aktif.

**Solusi:**

Pastikan terminal publisher sedang berjalan. Masukkan karakter perintah yang sesuai, kemudian tekan Enter.

Perintah yang digunakan:

| Input | Fungsi |
|---|---|
| `c` | Mengirim sinyal pemanggilan |
| `r` | Mengirim sinyal reset |
| `q` | Mengakhiri program |

## 7. RQT Graph Tidak Menampilkan Node

**Kendala:**

RQT Graph tidak menampilkan hubungan komunikasi antara publisher dan subscriber.

**Penyebab:**

Kedua node belum berjalan atau belum terhubung melalui topic yang sama.

**Solusi:**

Jalankan kedua node pada terminal yang berbeda, kemudian buka kembali RQT Graph:

```bash
ros2 run rqt_graph rqt_graph
```

Pastikan node `patient_call_node` dan `nurse_alert_node` terlihat serta terhubung melalui topic `/nurse_call`.

## 8. Catatan

Apabila kendala masih ditemukan setelah mengikuti langkah penyelesaian di atas, periksa kembali konfigurasi workspace, package, dependensi, dan komunikasi antar-node. Pesan error pada terminal juga dapat digunakan sebagai acuan untuk mengidentifikasi sumber permasalahan.
