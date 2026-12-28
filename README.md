# Virtual Nurse Call System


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
<p align="justify">
1. Menerapkan komunikasi publisher dan subscriber pada ROS 2. </p>
2. Menyimulasikan pemanggilan perawat menggunakan input keyboard. </p>
3. Mengirimkan pesan melalui topic ROS 2. </p>
4. Menampilkan notifikasi pemanggilan pada terminal. </p>
5. Memahami komunikasi antar-node dalam pengembangan sistem robotika medis. </p>

## 4. Gambaran Sistem
<p align="justify">
Sistem terdiri atas dua node utama, yaitu: </p>

- <p align="justify"> **Patient Call Node (`patient_call_node`):** Menerima input keyboard dan mengirimkan pesan pemanggilan atau pembatalan. </p>
- <p align="justify"> **Nurse Alert Node (`nurse_alert_node`):** Menerima pesan dan menampilkan notifikasi pada terminal. </p>

<p align="justify"> Kedua node berkomunikasi melalui topic `/nurse_call` menggunakan tipe pesan `std_msgs/msg/String`.
</p>
### Alur Kerja Sistem

![System Flow Virtual Nurse Call System](docs/images/system_flow2.png)

### Visualisasi Komunikasi Antar-Node (RQT Graph)
<p align="justify">
RQT Graph menunjukkan hubungan komunikasi antara node publisher dan subscriber pada sistem.</p>

![RQT Graph Virtual Nurse Call System](docs/images/rqt_graph.jpeg)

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

```text
virtual-nurse-call-system/
├── README.md
├── docs/
│   ├── images/
│   ├── pendahuluan.md
│   ├── instalasi.md
│   ├── pembuatan_sistem.md
│   └── troubleshooting.md
└── nurse_call_ws/
    └── src/
```

## 8. Status Proyek

<p align="justify">
Pengembangan Virtual Nurse Call System mencakup beberapa tahapan, yaitu persiapan lingkungan ROS 2, pembuatan package, implementasi node publisher dan subscriber, serta pengujian komunikasi antar-node. Dokumentasi implementasi dan hasil pengujian akan dilengkapi sesuai dengan perkembangan pengembangan sistem.
</p>

## 9. Batasan Sistem

<p align="justify">
Virtual Nurse Call System merupakan simulasi berbasis perangkat lunak yang dikembangkan untuk keperluan pembelajaran ROS 2. Sistem menggunakan input keyboard sebagai simulasi pemanggilan pasien dan menampilkan notifikasi melalui terminal. Sistem belum terhubung dengan perangkat nurse call fisik maupun infrastruktur rumah sakit sehingga tidak ditujukan untuk penggunaan klinis atau penanganan kondisi darurat medis yang sebenarnya.
</p>
