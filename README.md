# Virtual Nurse Call System


**Simulasi Sistem Pemanggilan Perawat Berbasis Robot Operating System 2 (ROS 2)**

| Keterangan | Informasi | 
|---|---|
|Nama Proyek|Virtual Nurse Call System|
|Mata Kuliah|Robotika Medis|

## 1. Anggota Kelompok
| Nama | NIM | Username GitHub | Kontribusi utama |
|---|:---:|:---:|---|
| Indah Nabila Putri. T | 123430047 | indahnabila | |
| Nahdatul Azizah Putri | 123430006 | dkwlzh |  |
| Erni Afriyanti Hulu | 123430067 | erni123430067-afk |  |

## 2. Pendahuluan
**Virtual Nurse Call System** merupakan simulasi sistem pemanggilan perawat menggunakan ROS 2. Sistem dirancang untuk menyimulasikan komunikasi antara pasien dan perawat melalui input keyboard yang menghasilkan notifikasi pada terminal.

Sistem menggunakan komunikasi publisher dan subscriber untuk mengirimkan informasi pemanggilan melalui topic ROS 2.

## 3. Tujuan Proyek

1. Menerapkan komunikasi publisher dan subscriber pada ROS 2.
2. Menyimulasikan pemanggilan perawat menggunakan input keyboard.
3. Mengirimkan pesan melalui topic ROS 2.
4. Menampilkan notifikasi pemanggilan pada terminal.
5. Memahami komunikasi antar-node dalam pengembangan sistem robotika medis.

## 4. Gambaran Sistem

Sistem terdiri atas dua node utama, yaitu:
- Patient Call Node (patient_call_node): Menerima input keyboard dan mengirimkan pesan pemanggilan atau pembatalan.
- Nurse Alert Node (nurse_alert_node): Menerima pesan dan menampilkan notifikasi pada terminal.

Kedua node berkomunikasi melalui topic /nurse_call menggunakan tipe pesan std_msgs/msg/String.

### Alur Kerja Sistem

![System Flow Virtual Nurse Call System](docs/images/system_flow2.png)

### Visualisasi Komunikasi Antar-Node (RQT Graph)

RQT Graph menunjukkan hubungan komunikasi antara node publisher dan subscriber pada sistem.

![RQT Graph Virtual Nurse Call System](docs/images/rqt_graph.jpeg)

## 5. Teknologi yang Digunakan

| Komponen | Teknologi | 
|---|:---:|
|Sistem komunikasi|ROS 2|
|Bahasa pemrograman|Python|
|Middleware|DDS|
|Message type|std_msgs/msg/String|
|Input|Keyboard|
|Output|Terminal|
|Build system|colcon|
|Package build type|ament_python|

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

Proyek dikembangkan melalui beberapa tahapan, meliputi persiapan lingkungan ROS 2, pembuatan package, implementasi publisher dan subscriber, serta pengujian komunikasi antar-node.

Dokumentasi hasil pengujian dan tangkapan layar sistem akan ditambahkan setelah proses implementasi dan pengujian selesai.

### 9. Batasan Sistem

Virtual Nurse Call System merupakan simulasi berbasis perangkat lunak untuk keperluan pembelajaran ROS 2. Sistem belum dirancang sebagai perangkat pemanggilan perawat yang digunakan secara langsung dalam pelayanan klinis atau keadaan darurat medis.
