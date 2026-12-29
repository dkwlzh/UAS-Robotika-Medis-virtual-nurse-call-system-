# Instalasi dan Persiapan Lingkungan ROS 2

## 1. Perangkat yang Digunakan

Proyek Virtual Nurse Call System dikembangkan menggunakan sistem operasi Windows dengan lingkungan ROS 2 Lyrical dan bahasa pemrograman Python.

Perangkat lunak yang digunakan:
- Windows 11
- ROS 2 Lyrical
- Python 3.12.3
- Pixi
- Colcon
- Visual Studio Code
- Visual Studio Build Tools 2022

## 2. Persiapan ROS 2

ROS 2 Lyrical digunakan sebagai framework komunikasi antar-node. Lingkungan ROS 2 yang telah terpasang diaktifkan melalui Command Prompt.

```bat
cd /d C:\dev\lyrical\ros2-windows
```

## 3. Persiapan Lingkungan Pixi

Pixi digunakan untuk mengelola dependensi dan lingkungan pengembangan ROS 2.

Instalasi dependensi dilakukan dengan:

```bat
pixi install
```

Aktifkan environment:

```bat
pixi shell
```

Aktifkan ROS 2:

```bat
call C:\dev\lyrical\ros2-windows\local_setup.bat
```

## 4. Pemeriksaan Python dan Colcon

Pemeriksaan Python dilakukan dengan:

```bat
python --version
```

Hasil yang diperoleh adalah Python 3.12.3.

Pemeriksaan Colcon dilakukan dengan:

```bat
colcon --help
```

Colcon digunakan sebagai build tool untuk membangun package ROS 2.

## 5. Persiapan Visual Studio Code

Visual Studio Code digunakan sebagai editor untuk menulis dan mengelola file Python.

Extension Python dari Microsoft dipasang untuk membantu proses penulisan dan pengelolaan kode.

Visual Studio Build Tools 2022 juga disiapkan untuk mendukung kebutuhan kompilasi dan pengembangan pada Windows.

## 6. Pemeriksaan Instalasi

ROS 2 diperiksa menggunakan:

```bat
echo %ROS_DISTRO%
ros2 --help
```

Hasil pemeriksaan menunjukkan bahwa distribusi ROS 2 yang digunakan adalah Lyrical dan ROS 2 CLI dapat dijalankan.

Ketersediaan package pendukung diperiksa menggunakan:

```bat
ros2 pkg executables rqt_graph
```

Dengan demikian, lingkungan pengembangan telah siap digunakan untuk membuat package Virtual Nurse Call System.
