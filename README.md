# Virtual Nurse Call System
**UAS — Robotika Medis, Teknik Biomedis Itera**
## Anggota kelompok
| Nama | NIM | Username GitHub | Kontribusi utama |
|---|:---:|:---:|---|
| Indah Nabila Putri. T | 123430047 | indahnabila | |
| Nahdatul Azizah Putri | 123430006 | dkwlzh |  |
| Erni Afriyanti Hulu | 123430067 | erni123430067-afk |  |

## Deskripsi Proyek

**Virtual Nurse Call System** merupakan sistem simulasi pemanggilan perawat berbasis Robot Operating System 2 (ROS 2). Sistem ini memungkinkan pasien mengirimkan sinyal pemanggilan darurat melalui input keyboard. Pesan tersebut diteruskan melalui komunikasi publisher dan subscriber untuk menampilkan notifikasi pada terminal.

## Tujuan Proyek

1. Mengimplementasikan komunikasi publisher dan subscriber menggunakan ROS 2.
2. Mensimulasikan pemanggilan perawat melalui input keyboard.
3. Mengintegrasikan input device dengan sistem notifikasi.
4. Mempelajari penerapan sistem cerdas dalam bidang teknik biomedis.

## Gambaran Sistem

Sistem terdiri dari dua node utama:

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
