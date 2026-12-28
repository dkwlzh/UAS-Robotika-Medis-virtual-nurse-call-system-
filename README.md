# Virtual Nurse Call System

## Deskripsi Proyek

**Virtual Nurse Call System** merupakan sistem simulasi pemanggilan perawat berbasis Robot Operating System 2 (ROS 2). Sistem ini dirancang untuk mensimulasikan proses pemanggilan perawat oleh pasien melalui input keyboard. Ketika tombol tertentu ditekan, sistem akan mengirimkan pesan melalui komunikasi publisher dan subscriber untuk menampilkan notifikasi darurat pada terminal.

## Tujuan Proyek

1. Mengimplementasikan komunikasi publisher dan subscriber menggunakan ROS 2.
2. Mensimulasikan mekanisme pemanggilan perawat melalui input keyboard.
3. Mengintegrasikan perangkat input dengan sistem notifikasi.
4. Memahami penerapan sistem cerdas dan komunikasi antarnode dalam bidang teknik biomedis.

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
