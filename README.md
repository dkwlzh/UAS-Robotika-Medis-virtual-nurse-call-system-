<img width="933" height="1000" alt="image" src="https://github.com/user-attachments/assets/c3004d37-f0bd-42f5-b193-771bda8870fd" /># Virtual Nurse Call System


**Simulasi Sistem Pemanggilan Perawat Berbasis Robot Operating System 2 (ROS 2)**

| Keterangan | Informasi | 
|---|---|
|Nama Proyek|Virtual Nurse Call System|
|Mata Kuliah|Robotika Medis|

## 1. Anggota Kelompok
| Nama | NIM | Username GitHub | Kontribusi utama |
|---|:---:|:---:|---|
| Indah Nabila Putri. T | 123430047 | indahnabila | <p align="justify"> Implementasi ROS 2, pembuatan node publisher dan subscriber, pengujian komunikasi antar-node, serta pengunggahan hasil implementasi ke GitHub. </p> |
| Nahdatul Azizah Putri | 123430006 | dkwlzh | <p align="justify"> Penyusunan dokumentasi proyek, pembuatan README, pengorganisasian struktur repository, dan dokumentasi GitHub. </p> |
| Erni Afriyanti Hulu | 123430067 | erni123430067-afk | <p align="justify"> Perancangan dan pengembangan Graphical User Interface (GUI) sistem. </p> |

## 2. Pendahuluan
<p align="justify">
<strong>Virtual Nurse Call System</strong> merupakan simulasi sistem pemanggilan perawat menggunakan ROS 2. Sistem dirancang untuk menyimulasikan komunikasi antara pasien dan perawat melalui input keyboard yang menghasilkan notifikasi pada terminal.
</p>

<p align="justify">
Sistem menggunakan komunikasi publisher dan subscriber untuk mengirimkan informasi pemanggilan melalui topic ROS 2.
</p>

## 3. Tujuan Proyek

1. Menerapkan komunikasi publisher dan subscriber pada ROS 2.
2. Menyimulasikan pemanggilan perawat menggunakan input keyboard.
3. Mengirimkan pesan melalui topic ROS 2.
4. Menampilkan notifikasi pemanggilan pada terminal.
5. Memahami komunikasi antar-node dalam pengembangan sistem robotika medis.

## 4. Gambaran Sistem

### 4.1 Input dan Output Sistem

Virtual Nurse Call System menggunakan Graphical User Interface (GUI) sebagai antarmuka untuk menyimulasikan proses pemanggilan perawat.

Input diberikan melalui tombol yang tersedia pada GUI, sedangkan hasil pemrosesan ditampilkan dalam bentuk dashboard dan notifikasi status panggilan.

| Komponen | Keterangan |
|---|---|
| Input | Tombol CALL dan CANCEL pada GUI |
| Proses | Komunikasi Publisher dan Subscriber menggunakan ROS 2 |
| Output | Dashboard GUI dan notifikasi status panggilan pada terminal |

### 4.2 Fungsi GUI

GUI digunakan sebagai antarmuka tambahan untuk mempermudah interaksi pengguna dengan sistem.

Fitur GUI meliputi:
- Tombol CALL untuk mengirim permintaan bantuan perawat.
- Tombol CANCEL untuk membatalkan panggilan.
- Pemilihan kamar pasien.
- Tampilan status panggilan pasien.
- Informasi jumlah panggilan.
- Riwayat notifikasi panggilan.
  
### Alur Kerja Sistem

![System Flow Virtual Nurse Call System](docs/images/system_flow2.png)

### Visualisasi Komunikasi Antar-Node (RQT Graph)
<p align="justify">
RQT Graph menunjukkan hubungan komunikasi antara node publisher dan subscriber pada sistem.</p>

![RQT Graph Virtual Nurse Call System](docs/images/rqt_graph.jpeg)
## Tampilan GUI Sistem

Antarmuka GUI digunakan untuk mempermudah pengguna dalam melakukan interaksi dengan sistem. GUI menyediakan tombol pemanggilan perawat, pembatalan panggilan, serta informasi status panggilan pasien.

![Tampilan GUI Sistem](images/tampilan_GUI.png)

## 5. Teknologi yang Digunakan

<p align="justify"> Pengembangan Virtual Nurse Call System menggunakan beberapa teknologi dan perangkat lunak berikut: </p>

| Teknologi | Fungsi |
|---|---|
| ROS 2 | Framework komunikasi antar-node |
| Python | Bahasa pemrograman sistem |
| rclpy | Library Python untuk ROS 2 |
| std_msgs | Tipe pesan yang digunakan untuk komunikasi |
| Publisher | Mengirim pesan pemanggilan pasien |
| Subscriber | Menerima pesan dan menampilkan notifikasi |
| RQT Graph | Memvisualisasikan hubungan komunikasi antar-node |


## 6. Dokumentasi Proyek

Dokumentasi lengkap proyek dapat diakses melalui bagian berikut:

1. [Pendahuluan](docs/pendahuluan.md) : Latar belakang, tujuan, dan gambaran sistem
2. [Instalasi](docs/instalasi.md) : Persiapan dan instalasi ROS 2
3. [Pembuatan Sistem](docs/pembuatan_sistem.md) : Pembuatan package dan node ROS 2
4. [Troubleshooting](docs/troubleshooting.md) : Kendala dan solusi selama pengembangan

## 7. Struktur Repository

<p align="justify"> Repository ini memiliki struktur folder yang disusun untuk memisahkan source code ROS 2 dan dokumentasi proyek. Susunan folder dibuat agar kode program, file konfigurasi, serta dokumentasi hasil pengujian mudah ditemukan.

Struktur repository Virtual Nurse Call System adalah sebagai berikut:

```text
UAS-Robotika-Medis-virtual-nurse-call-system-/
│
├── README.md
│
├── docs/
│   ├── images/
│   │   ├── package_tree.png
│   │   ├── publisher_test.png
│   │   ├── subscriber_test.png
│   │   ├── system_test.png
│   │   └── rqt_graph.png
│   │
│   ├── pendahuluan.md
│   ├── instalasi.md
│   ├── pembuatan_sistem.md
│   └── troubleshooting.md
│
└── nurse_call_ws/
    └── src/
        └── ros2_smart_system/
            ├── package.xml
            ├── setup.py
            ├── setup.cfg
            ├── resource/
            │   └── ros2_smart_system
            │
            ├── ros2_smart_system/
            │   ├── __init__.py
            │   ├── patient_call_node.py
            │   └── nurse_alert_node.py
            │
            └── test/
```

Folder `nurse_call_ws` berisi package ROS 2 yang digunakan untuk menjalankan Virtual Nurse Call System, sedangkan folder `docs` digunakan untuk menyimpan dokumentasi proyek dan screenshot hasil pengujian.

## 8. Status Proyek

<p align="justify"> Virtual Nurse Call System telah berhasil dikembangkan dan diuji menggunakan ROS 2 Lyrical dan bahasa pemrograman Python pada sistem operasi Windows.

Sistem telah mengimplementasikan komunikasi Publisher-Subscriber melalui dua node utama, yaitu `patient_call_node` dan `nurse_alert_node`, yang saling berkomunikasi melalui topic `/nurse_call` dengan tipe pesan `std_msgs/msg/String`.

Berdasarkan hasil implementasi dan pengujian, sistem telah mencapai hasil sebagai berikut:

| No. | Komponen | Status | Hasil |
|---|---|---|---|
| 1 | Persiapan lingkungan ROS 2 | Berhasil | ROS 2 Lyrical dapat dijalankan |
| 2 | Pembuatan package | Berhasil | Package `ros2_smart_system` berhasil dibuat |
| 3 | Publisher Node | Berhasil | Input keyboard berhasil dikirimkan |
| 4 | Subscriber Node | Berhasil | Pesan berhasil diterima dan diproses |
| 5 | Pengujian CALL | Berhasil | Notifikasi pasien membutuhkan bantuan muncul |
| 6 | Pengujian CANCEL | Berhasil | Notifikasi pembatalan panggilan muncul |
| 7 | Komunikasi antar-node | Berhasil | Publisher dan Subscriber terhubung melalui topic `/nurse_call` |
| 8 | Visualisasi RQT Graph | Berhasil | Hubungan komunikasi kedua node dapat ditampilkan |

<p align="justify">
Dengan demikian, Virtual Nurse Call System telah berhasil memenuhi kebutuhan utama proyek sebagai simulasi sistem pemanggilan perawat berbasis ROS 2. Dokumentasi proyek juga disusun untuk menjelaskan proses instalasi, pembuatan sistem, pengujian, serta penyelesaian kendala selama pengembangan.
</p>

## 9. Batasan Sistem

<p align="justify">
Virtual Nurse Call System merupakan simulasi berbasis perangkat lunak yang dikembangkan untuk keperluan pembelajaran ROS 2. Sistem menggunakan input keyboard sebagai simulasi pemanggilan pasien dan menampilkan notifikasi melalui terminal. Sistem belum terhubung dengan perangkat nurse call fisik maupun infrastruktur rumah sakit sehingga tidak ditujukan untuk penggunaan klinis atau penanganan kondisi darurat medis yang sebenarnya.
</p>
