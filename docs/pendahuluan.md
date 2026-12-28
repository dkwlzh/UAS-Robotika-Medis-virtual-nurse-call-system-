# Pendahuluan

## 1.1 Latar Belakang

Komunikasi antara pasien dan perawat merupakan salah satu aspek penting dalam pelayanan kesehatan. Pasien yang membutuhkan bantuan perlu memiliki sarana untuk menyampaikan permintaan kepada perawat dengan mudah dan cepat.

Salah satu sistem yang dapat digunakan untuk mendukung komunikasi tersebut adalah *nurse call system*, yaitu sistem pemanggilan perawat yang memungkinkan pasien mengirimkan sinyal ketika membutuhkan bantuan.

Pada proyek ini dikembangkan **Virtual Nurse Call System** sebagai simulasi sistem pemanggilan perawat berbasis *Robot Operating System 2* (ROS 2). Sistem menggunakan input keyboard untuk menyimulasikan tindakan pasien dalam memanggil atau membatalkan panggilan perawat. Sinyal yang dikirimkan akan diproses melalui komunikasi publisher dan subscriber, kemudian ditampilkan sebagai notifikasi pada terminal.

## 1.2 Tujuan

Tujuan pengembangan proyek ini adalah:

1. Menerapkan komunikasi publisher dan subscriber menggunakan ROS 2.
2. Membuat simulasi pemanggilan perawat melalui input keyboard.
3. Mengirimkan pesan dari node publisher menuju node subscriber melalui sebuah topic.
4. Menampilkan notifikasi pemanggilan perawat pada terminal.
5. Memahami penerapan komunikasi antar-node dalam ROS 2 melalui sistem sederhana.

## 1.3 Gambaran Umum Sistem

Virtual Nurse Call System terdiri atas dua node utama, yaitu:

- **Patient Call Node (`patient_call_node`)**: Berfungsi menerima input keyboard dari pengguna dan mengirimkan pesan pemanggilan atau pembatalan panggilan.
- **Nurse Alert Node (`nurse_alert_node`)**: Berfungsi menerima pesan dari publisher dan menampilkan notifikasi pada terminal.

Kedua node berkomunikasi melalui topic `/nurse_call` dengan tipe pesan `std_msgs/msg/String`.

## 1.4 Cara Kerja Sistem

Sistem dimulai ketika pengguna menjalankan kedua node ROS 2. Pengguna kemudian memasukkan perintah melalui keyboard pada terminal publisher. Ketika perintah pemanggilan diberikan, publisher mengirimkan pesan melalui topic `/nurse_call`. Subscriber menerima pesan tersebut dan menampilkan notifikasi bahwa pasien sedang memanggil perawat.

Pengguna juga dapat memasukkan perintah pembatalan untuk mengirimkan status reset. Dengan demikian, sistem dapat menyimulasikan proses pemanggilan dan pembatalan panggilan perawat.

## 1.5 Batasan Sistem

Proyek ini merupakan simulasi berbasis perangkat lunak dan belum menggunakan perangkat keras pemanggil pasien maupun indikator fisik. Input dilakukan melalui keyboard pada terminal dan output ditampilkan dalam bentuk notifikasi terminal. Sistem ini dibuat untuk keperluan pembelajaran ROS 2, bukan sebagai perangkat pemanggilan perawat untuk penggunaan klinis.
