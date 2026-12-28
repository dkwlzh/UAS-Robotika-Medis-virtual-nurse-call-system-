# Virtual Nurse Call System


## Deskripsi Proyek

**Virtual Nurse Call System** merupakan sistem simulasi pemanggilan perawat berbasis Robot Operating System 2 (ROS 2). Sistem ini dirancang untuk mensimulasikan proses pemanggilan perawat oleh pasien melalui input keyboard. Ketika tombol tertentu ditekan, sistem akan mengirimkan pesan melalui komunikasi publisher dan subscriber untuk menampilkan notifikasi darurat pada terminal.

**UAS — Robotika Medis, Teknik Biomedis Itera**
## Anggota kelompok
| Nama | NIM | Username GitHub | Kontribusi utama |
|---|:---:|:---:|---|
| Indah Nabila Putri. T | 123430047 | indahnabila | |
| Nahdatul Azizah Putri | 123430006 | dkwlzh |  |
| Erni Afriyanti Hulu | 123430067 | erni123430067-afk |  |

## Deskripsi Proyek

**Virtual Nurse Call System** merupakan sistem simulasi pemanggilan perawat berbasis Robot Operating System 2 (ROS 2). Sistem ini memungkinkan pasien mengirimkan sinyal pemanggilan darurat melalui input keyboard. Pesan tersebut diteruskan melalui komunikasi publisher dan subscriber untuk menampilkan notifikasi pada terminal.
>>>>>>> 4b513c0e2a02498291cca46a88712416a6117c43

## Tujuan Proyek

1. Mengimplementasikan komunikasi publisher dan subscriber menggunakan ROS 2.
2. Mensimulasikan mekanisme pemanggilan perawat melalui input keyboard.
3. Mengintegrasikan perangkat input dengan sistem notifikasi.
4. Memahami penerapan sistem cerdas dan komunikasi antarnode dalam bidang teknik biomedis.
2. Mensimulasikan pemanggilan perawat melalui input keyboard.
3. Mengintegrasikan input device dengan sistem notifikasi.
4. Mempelajari penerapan sistem cerdas dalam bidang teknik biomedis.
>>>>>>> 4b513c0e2a02498291cca46a88712416a6117c43

## Gambaran Sistem

Sistem terdiri dari dua node utama:

- **Patient Input Node (Publisher):** Menerima input dari keyboard sebagai simulasi perintah pemanggilan perawat dan mengirimkan pesan melalui topik ROS 2.
- **Nurse Alert Node (Subscriber):** Menerima pesan dari publisher dan menampilkan notifikasi darurat pada terminal.

### Alur Kerja Sistem

Keyboard → Patient Input Node → ROS 2 Topic → Nurse Alert Node → Notifikasi Terminal

## Teknologi yang Digunakan

- Robot Operating System 2 (ROS 2)
- Python
- Keyboard Input
- ROS 2 Publisher dan Subscriber
- Terminal sebagai output notifikasi

## Dokumentasi

Dokumentasi lengkap proyek dapat diakses melalui bagian berikut:

1. [Pendahuluan](docs/pendahuluan.md)
2. [Instalasi](docs/instalasi.md)
3. [Pembuatan Sistem](docs/pembuatan_sistem.md)
4. [Troubleshooting](docs/troubleshooting.md)

## Struktur Repository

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

## Status Proyek

Dalam tahap pengembangan dan dokumentasi.
=======
- **Patient Input Node (Publisher):** Menerima input keyboard dan mengirimkan pesan melalui ROS 2 topic.
- **Nurse Alert Node (Subscriber):** Menerima pesan dan menampilkan notifikasi darurat pada terminal.

### Alur Kerja

Keyboard → Patient Input Node → ROS 2 Topic → Nurse Alert Node → Notifikasi Terminal

## Teknologi

- ROS 2
- Python
- Keyboard Input
- Publisher dan Subscriber
- Terminal Output

## Dokumentasi

Dokumentasi proyek mencakup:
- Pendahuluan dan profil anggota kelompok.
- Instalasi ROS 2.
- Pembuatan package dan node.
- Pengujian sistem dan RQT Graph.
- Kendala dan troubleshooting.

## Status Proyek

Dalam tahap pengembangan.
>>>>>>> 4b513c0e2a02498291cca46a88712416a6117c43
