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

Virtual Nurse Call System merupakan simulasi sistem pemanggilan perawat di rumah sakit menggunakan ROS 2 dan bahasa pemrograman Python. Sistem ini dirancang untuk menyimulasikan proses pasien meminta bantuan perawat melalui antarmuka Graphical User Interface (GUI).

Sistem menggunakan dua node utama, yaitu `patient_call_node` sebagai Publisher dan `nurse_alert_node` sebagai Subscriber. Publisher bertugas mengirimkan informasi status panggilan, sedangkan Subscriber menerima pesan dan menampilkan notifikasi bahwa pasien membutuhkan bantuan perawat.

Selain itu, GUI digunakan sebagai antarmuka interaksi pengguna dengan menyediakan tombol CALL dan CANCEL. Informasi status panggilan juga ditampilkan melalui dashboard GUI dan notifikasi pada terminal.

## 1.4 Cara Kerja Sistem

Cara kerja Virtual Nurse Call System dimulai ketika pengguna memilih tombol CALL atau CANCEL pada antarmuka GUI.

Perintah yang diberikan kemudian diproses melalui komunikasi Publisher dan Subscriber menggunakan topic ROS 2. Publisher mengirimkan informasi status panggilan, kemudian Subscriber menerima dan memproses pesan tersebut.

Apabila pengguna memilih CALL, sistem menampilkan notifikasi bahwa pasien membutuhkan bantuan perawat. Apabila pengguna memilih CANCEL, sistem menampilkan informasi bahwa panggilan telah dibatalkan.

Hasil proses juga ditampilkan pada dashboard GUI untuk memudahkan pemantauan status panggilan pasien.

## 1.5 Batasan Sistem

Proyek ini merupakan simulasi berbasis perangkat lunak dan belum menggunakan perangkat keras pemanggil pasien maupun indikator fisik. Input dilakukan melalui keyboard pada terminal dan output ditampilkan dalam bentuk notifikasi terminal. Sistem ini dibuat untuk keperluan pembelajaran ROS 2, bukan sebagai perangkat pemanggilan perawat untuk penggunaan klinis.
