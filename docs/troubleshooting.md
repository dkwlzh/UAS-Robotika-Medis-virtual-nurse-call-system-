# Troubleshooting Virtual Nurse Call System

Dokumentasi ini berisi kendala, penyebab, dan solusi yang ditemukan selama proses instalasi, pembuatan package, serta pengujian Virtual Nurse Call System berbasis ROS 2 pada sistem operasi Windows.

Troubleshooting disusun agar pengguna dapat mengetahui penyebab kesalahan dan melakukan perbaikan ketika mengalami kendala saat menjalankan sistem.

## 1. Perintah ROS 2 Tidak Dikenali

### Kendala

Ketika menjalankan perintah ROS 2, terminal menampilkan pesan seperti:

```text
'ros2' is not recognized as an internal or external command
```

### Penyebab

Environment ROS 2 belum diaktifkan atau terminal belum mengenali direktori instalasi ROS 2.

### Solusi

Aktifkan environment Pixi terlebih dahulu:

```bat
cd /d C:\dev\lyrical\ros2-windows
pixi shell
```

Kemudian aktifkan ROS 2:

```bat
call C:\dev\lyrical\ros2-windows\local_setup.bat
```

Periksa apakah ROS 2 sudah dapat digunakan:

```bat
echo %ROS_DISTRO%
ros2 --help
```

Distribusi ROS 2 yang digunakan pada proyek ini adalah Lyrical.

**Catatan:** Setiap terminal Command Prompt baru perlu mengaktifkan environment ROS 2 sebelum menjalankan perintah ROS 2.

---

## 2. Perintah Colcon Tidak Dikenali

### Kendala

Ketika menjalankan:

```bat
colcon --help
```

Terminal menampilkan pesan:

```text
'colcon' is not recognized as an internal or external command
```

### Penyebab

Colcon belum tersedia pada environment Python yang sedang aktif. Pada awal pengembangan, terminal menggunakan Python global sehingga perintah Colcon dari lingkungan ROS 2 belum dikenali.

### Solusi

Gunakan lingkungan Pixi yang tersedia pada direktori instalasi ROS 2.

Jalankan:

```bat
cd /d C:\dev\lyrical\ros2-windows
pixi install
```

Aktifkan environment:

```bat
pixi shell
```

Periksa Colcon:

```bat
pixi run colcon --help
```

Setelah environment Pixi aktif, Colcon dapat dipanggil secara langsung melalui:

```bat
colcon --help
```

Dengan demikian, proses build package dapat dilakukan menggunakan Colcon dari environment ROS 2.

---

## 3. Versi Python Tidak Sesuai dengan Environment ROS 2

### Kendala

Pada pemeriksaan awal, terminal menunjukkan:

```text
Python 3.15.2
```

Versi tersebut merupakan Python global yang terpasang pada komputer, bukan Python dari environment ROS 2 yang digunakan.

### Penyebab

Terminal menggunakan interpreter Python dari direktori instalasi pengguna dan belum menggunakan interpreter Python milik Pixi.

### Solusi

Aktifkan environment Pixi dari direktori instalasi ROS 2:

```bat
cd /d C:\dev\lyrical\ros2-windows
pixi shell
```

Periksa versi Python:

```bat
python --version
```

Hasil yang diperoleh pada environment proyek:

```text
Python 3.12.3
```

Gunakan Python dari environment Pixi ketika melakukan pengembangan dan build package ROS 2.

Tidak perlu menghapus Python global yang sudah terpasang karena kedua interpreter dapat digunakan secara terpisah.

---

## 4. Muncul Warning RTI Connext DDS

### Kendala

Ketika mengaktifkan ROS 2 menggunakan:

```bat
call C:\dev\lyrical\ros2-windows\local_setup.bat
```

Terminal menampilkan warning:

```text
RTI Connext DDS environment script not found
```

### Penyebab

Script environment RTI Connext DDS tidak ditemukan pada instalasi ROS 2 yang digunakan.

### Solusi

Periksa apakah ROS 2 tetap dapat digunakan dengan:

```bat
ros2 --help
```

Apabila ROS 2 CLI tetap berjalan dan node dapat dijalankan serta berkomunikasi, proses dapat dilanjutkan.

Pada proyek Virtual Nurse Call System, warning tersebut tidak menghentikan proses build maupun pengujian komunikasi Publisher dan Subscriber.

---

## 5. Perintah ros2 --version Tidak Dikenali

### Kendala

Ketika menjalankan:

```bat
ros2 --version
```

Terminal menampilkan pesan:

```text
ros2: error: unrecognized arguments: --version
```

### Penyebab

Opsi `--version` tidak tersedia pada CLI ROS 2 yang digunakan.

### Solusi

Gunakan perintah berikut untuk memeriksa distribusi ROS 2:

```bat
echo %ROS_DISTRO%
```

Kemudian periksa daftar perintah ROS 2:

```bat
ros2 --help
```

Jika daftar perintah ROS 2 berhasil ditampilkan, ROS 2 CLI sudah dapat digunakan.

---

## 6. Package Tidak Dapat Ditemukan

### Kendala

Ketika menjalankan node, terminal menampilkan pesan bahwa package `ros2_smart_system` tidak ditemukan.

### Penyebab

Beberapa kemungkinan penyebabnya adalah:

- Package belum berhasil di-build.
- Workspace belum diaktifkan.
- Terminal belum menggunakan environment ROS 2 yang sesuai.
- Perintah dijalankan pada workspace yang berbeda dengan lokasi package.

### Solusi

Masuk ke workspace proyek:

```bat
cd /d C:\dev\ros2_smart_ws
```

Lakukan build:

```bat
colcon build --merge-install --packages-select ros2_smart_system
```

Setelah build berhasil, aktifkan workspace:

```bat
call install\local_setup.bat
```

Periksa apakah package sudah dikenali:

```bat
ros2 pkg list | findstr ros2_smart_system
```

Apabila package muncul, proses pengenalan package berhasil.

---

## 7. Node Tidak Dapat Dijalankan

### Kendala

Ketika menjalankan perintah:

```bat
ros2 run ros2_smart_system patient_call_node
```

atau:

```bat
ros2 run ros2_smart_system nurse_alert_node
```

Terminal menampilkan pesan bahwa executable tidak ditemukan.

### Penyebab

Nama executable belum terdaftar dengan benar pada file `setup.py`, terdapat kesalahan penamaan file Python, atau package belum di-build ulang setelah perubahan konfigurasi.

### Solusi

Periksa bagian `console_scripts` pada `setup.py`.

Pastikan berisi:

```python
entry_points={
    'console_scripts': [
        'patient_call_node = ros2_smart_system.patient_call_node:main',
        'nurse_alert_node = ros2_smart_system.nurse_alert_node:main',
    ],
},
```

Pastikan kedua file Python memiliki fungsi `main()` dan berada pada direktori package bagian dalam.

Setelah diperbaiki, lakukan build ulang:

```bat
cd /d C:\dev\ros2_smart_ws
colcon build --merge-install --packages-select ros2_smart_system
```

Aktifkan kembali workspace:

```bat
call install\local_setup.bat
```

Periksa executable:

```bat
ros2 pkg executables ros2_smart_system
```

---

## 8. Publisher Tidak Dapat Mengirimkan Pesan

### Kendala

Publisher sudah berjalan, tetapi pesan tidak diterima oleh Subscriber.

### Penyebab

Beberapa kemungkinan penyebabnya adalah:

- Subscriber belum dijalankan.
- Kedua node menggunakan nama topic yang berbeda.
- Tipe pesan Publisher dan Subscriber tidak sama.
- Kedua terminal belum mengaktifkan environment ROS 2 yang sesuai.

### Solusi

Jalankan Subscriber terlebih dahulu:

```bat
ros2 run ros2_smart_system nurse_alert_node
```

Kemudian jalankan Publisher pada terminal berbeda:

```bat
ros2 run ros2_smart_system patient_call_node
```

Pastikan kedua node menggunakan topic yang sama:

```text
/nurse_call
```

Pastikan tipe pesan yang digunakan adalah:

```text
std_msgs/msg/String
```

Periksa komunikasi melalui:

```bat
ros2 topic info /nurse_call
```

Informasi yang diharapkan:

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Menjalankan Subscriber terlebih dahulu membantu memastikan penerima sudah aktif sebelum Publisher mengirimkan pesan pertama.

---

## 9. Input Keyboard Tidak Memberikan Respons

### Kendala

Ketika memasukkan perintah pada terminal Publisher, perintah tidak diproses atau muncul pesan bahwa input tidak valid.

### Penyebab

- Terminal Publisher belum menerima fokus keyboard.
- Perintah tidak sesuai dengan pilihan yang tersedia.
- Pengguna belum menekan Enter setelah memasukkan perintah.
- Publisher tidak sedang berjalan.

### Solusi

Pastikan terminal Publisher sedang aktif dan menampilkan menu Virtual Nurse Call System.

Masukkan salah satu perintah berikut:

| Perintah | Fungsi |
|---|---|
| `CALL` | Mengirim permintaan bantuan perawat |
| `CANCEL` | Membatalkan panggilan |
| `EXIT` | Menghentikan Publisher |

Tekan Enter setelah memasukkan setiap perintah.

Program menggunakan fungsi `strip().lower()`, sehingga penulisan huruf besar maupun kecil tetap dapat diproses.

---

## 10. Program Tidak Berjalan Menggunakan Tombol Run di VS Code

### Kendala

Ketika menjalankan file Python melalui tombol Run Python File di Visual Studio Code, muncul error terkait modul ROS 2 atau program tidak dapat berkomunikasi dengan node lain.

### Penyebab

Tombol Run Python biasa dapat menjalankan interpreter Python yang berbeda dari environment ROS 2. Akibatnya, modul `rclpy` dan dependensi ROS 2 belum tentu dapat dikenali.

### Solusi

Jalankan node melalui terminal Command Prompt yang telah mengaktifkan environment Pixi dan ROS 2.

Gunakan perintah:

```bat
ros2 run ros2_smart_system nurse_alert_node
```

Pada terminal berbeda, jalankan:

```bat
ros2 run ros2_smart_system patient_call_node
```

Visual Studio Code digunakan untuk menulis serta mengedit kode, sedangkan proses build dan eksekusi node dilakukan melalui terminal ROS 2.

---

## 11. Muncul Warning SSL_CERT_DIR pada Pixi

### Kendala

Saat menjalankan `pixi shell`, terkadang muncul warning:

```text
WARN ignoring SSL_CERT_DIR: no certificates found
```

### Penyebab

Environment Pixi membaca variabel `SSL_CERT_DIR`, tetapi direktori sertifikat yang ditunjuk tidak berisi sertifikat yang dapat digunakan.

### Solusi

Apabila warning hanya muncul saat aktivasi environment dan perintah ROS 2 tetap berfungsi, proses dapat dilanjutkan.

Hindari menjalankan `pixi shell` berulang kali pada terminal yang environment Pixi-nya sudah aktif.

Periksa tanda environment aktif pada awal terminal:

```text
(pixi_ros2_lyrical)
```

---

## 12. RQT Graph Tidak Menampilkan Kedua Node

### Kendala

Ketika RQT Graph dibuka, node Publisher dan Subscriber tidak terlihat atau hubungan komunikasinya belum muncul.

### Penyebab

- Salah satu node belum aktif.
- Kedua node belum menggunakan topic yang sama.
- RQT Graph dibuka sebelum komunikasi antar-node berjalan.
- Tampilan graph belum diperbarui.

### Solusi

Pastikan Subscriber dan Publisher sudah berjalan pada dua terminal berbeda.

Periksa node aktif:

```bat
ros2 node list
```

Hasil yang diharapkan:

```text
/nurse_alert_node
/patient_call_node
```

Periksa topic:

```bat
ros2 topic list
```

Pastikan `/nurse_call` muncul.

Kemudian jalankan kembali RQT Graph:

```bat
ros2 run rqt_graph rqt_graph
```

Pilih tampilan `Nodes/Topics (active)` dan lakukan refresh untuk memperbarui visualisasi.

Hubungan yang diharapkan:

```text
/patient_call_node
        |
        | /nurse_call
        |
        v
/nurse_alert_node
```

---

## 13. Build Package Mengalami Kegagalan

### Kendala

Proses build menggunakan Colcon berhenti dengan pesan error.

### Penyebab

Beberapa kemungkinan penyebabnya adalah:

- Kesalahan sintaks pada file Python.
- File `setup.py` tidak sesuai.
- Dependensi pada `package.xml` belum sesuai.
- Nama folder dan modul Python tidak konsisten.
- File node tidak berada pada direktori package yang benar.

### Solusi

Periksa kembali struktur folder package:

```text
ros2_smart_system
├── package.xml
├── setup.py
├── setup.cfg
├── resource
└── ros2_smart_system
    ├── __init__.py
    ├── patient_call_node.py
    └── nurse_alert_node.py
```

Pastikan dependensi berikut sudah tercantum pada `package.xml`:

```xml
<depend>rclpy</depend>
<depend>std_msgs</depend>
```

Periksa kembali `setup.py`, terutama bagian `entry_points`.

Setelah perbaikan, jalankan build ulang:

```bat
cd /d C:\dev\ros2_smart_ws
colcon build --merge-install --packages-select ros2_smart_system
```

Jika build berhasil, aktifkan kembali workspace:

```bat
call install\local_setup.bat
```

---

## 14. Pemeriksaan Akhir Sistem

Setelah melakukan perbaikan apabila diperlukan, lakukan pemeriksaan untuk memastikan seluruh komponen sistem telah berjalan.

| No. | Komponen yang Diperiksa | Perintah atau Pengujian | Hasil yang Diharapkan |
|---|---|---|---|
| 1 | Environment ROS 2 | `echo %ROS_DISTRO%` | Menampilkan `lyrical` |
| 2 | Package | `ros2 pkg list` | Package terdaftar |
| 3 | Publisher | `ros2 run ros2_smart_system patient_call_node` | Publisher berjalan |
| 4 | Subscriber | `ros2 run ros2_smart_system nurse_alert_node` | Subscriber berjalan |
| 5 | Topic | `ros2 topic list` | `/nurse_call` muncul |
| 6 | Komunikasi | `ros2 topic info /nurse_call` | Publisher dan Subscriber terhubung |
| 7 | Input CALL | Memasukkan `CALL` | Notifikasi bantuan muncul |
| 8 | Input CANCEL | Memasukkan `CANCEL` | Notifikasi pembatalan muncul |
| 9 | RQT Graph | `ros2 run rqt_graph rqt_graph` | Kedua node dan topic terlihat |

---

## 15. Kesimpulan Troubleshooting

Berdasarkan proses pengembangan Virtual Nurse Call System, beberapa kendala terutama berkaitan dengan pengaturan environment ROS 2, penggunaan interpreter Python, instalasi Colcon, konfigurasi package, serta komunikasi antar-node.

Kendala tersebut dapat ditangani dengan mengaktifkan environment Pixi dan ROS 2 secara benar, menggunakan Python dari environment yang sesuai, memeriksa konfigurasi package, serta memastikan kedua node berjalan pada lingkungan komunikasi ROS 2 yang sama.

Dengan adanya dokumentasi troubleshooting ini, proses instalasi, pengembangan, dan pengujian Virtual Nurse Call System diharapkan dapat dilakukan dengan lebih mudah oleh pengguna lain.
