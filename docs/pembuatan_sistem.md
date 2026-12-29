# Pembuatan Sistem Virtual Nurse Call

## 1. Gambaran Umum Sistem

Virtual Nurse Call System merupakan sistem simulasi pemanggilan perawat di rumah sakit yang dikembangkan menggunakan Robot Operating System 2 (ROS 2) dan bahasa pemrograman Python.

Sistem ini dirancang untuk menyimulasikan proses pasien meminta bantuan perawat melalui input keyboard. Perintah yang dimasukkan akan dikirimkan melalui komunikasi Publisher-Subscriber pada ROS 2, kemudian diterima oleh node Subscriber untuk menampilkan notifikasi pada terminal.

Sistem terdiri dari dua node utama:

1. **`patient_call_node` (Publisher):** menerima input keyboard dan mengirimkan pesan panggilan atau pembatalan melalui topic ROS 2.
2. **`nurse_alert_node` (Subscriber):** menerima pesan dari Publisher dan menampilkan notifikasi status panggilan pasien pada terminal.

Sistem dibuat secara virtual tanpa menggunakan sensor, Arduino, ESP32, maupun perangkat keras tambahan.

## 2. Arsitektur dan Alur Kerja Sistem

Alur kerja Virtual Nurse Call System dimulai ketika pengguna memasukkan perintah melalui keyboard pada terminal Publisher.

Perintah yang diterima Publisher kemudian dikirimkan melalui topic `/nurse_call` menggunakan tipe pesan `std_msgs/msg/String`. Selanjutnya, Subscriber menerima pesan tersebut dan memprosesnya untuk menampilkan notifikasi sesuai status panggilan.

### 2.1 Diagram Alur Sistem

```text
       INPUT KEYBOARD
              |
              v
      PATIENT_CALL_NODE
          Publisher
              |
              v
         /nurse_call
      std_msgs/msg/String
              |
              v
       NURSE_ALERT_NODE
          Subscriber
              |
              v
      NOTIFIKASI TERMINAL
              |
       -----------------
       |               |
    CALL             CANCEL
       |               |
       v               v
 Pasien membutuhkan  Panggilan pasien
 bantuan perawat     dibatalkan
```

### 2.2 Komponen Komunikasi

| Komponen | Nama | Fungsi |
|---|---|---|
| Publisher | `patient_call_node` | Menerima input keyboard dan mengirimkan pesan |
| Subscriber | `nurse_alert_node` | Menerima pesan dan menampilkan notifikasi |
| Topic | `/nurse_call` | Jalur komunikasi antarnode |
| Message Type | `std_msgs/msg/String` | Format pesan berupa teks |
| Input | Keyboard | Memasukkan perintah panggilan |
| Output | Terminal | Men
