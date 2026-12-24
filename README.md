🤖 BOT PR

BOT PR adalah proyek otomasi berbasis Python yang menggunakan modul native hasil kompilasi Cython, dirancang untuk lingkungan Android ARM64 melalui Termux.

Proyek ini menyediakan sistem eksekusi sederhana, pemuatan modul, serta antarmuka terminal yang ringan dan mudah digunakan.

✨ Fitur

- Sistem otomasi berbasis Python.
- Modul native hasil kompilasi Cython.
- Launcher sederhana dan ringan.
- Mendukung perangkat Android ARM64.
- Instalasi dan penggunaan yang mudah.
- Struktur proyek modular.

📱 Persyaratan

- Perangkat Android ARM64.
- Termux.
- Python 3.14 (CPython).
- Koneksi internet.

📥 Instalasi
link Termux : https://f-droid.org/repo/com.termux_1022.apk

1. Perbarui paket Termux

pkg update && pkg upgrade -y

2. Instal paket yang diperlukan

pkg install python git -y

3. Unduh repository

git clone https://github.com/SllowlyDev/BOT_PR.git

4. Masuk ke direktori proyek

cd BOT_PR

5. Periksa versi Python

python --version

Pastikan menggunakan CPython 3.14 yang kompatibel dengan modul native.

6. Instal module Python

pip install requests rich

7. Jalankan program

python run.py

📂 Struktur Proyek

BOT_PR/
│
├── run.py
├── setup.py
├── pr2.cpython-314-aarch64-linux-android.so
└── README.md

⚙️ Informasi Modul

File| Keterangan
"run.py"| File utama untuk menjalankan program
"setup.py"| Konfigurasi kompilasi Cython
"pr2.cpython-314-aarch64-linux-android.so"| Modul Python hasil kompilasi native
"README.md"| Dokumentasi proyek

Dependensi Python

Module| Fungsi
"requests"| Komunikasi HTTP dan API
"rich"| Tampilan antarmuka terminal

⚠️ Kompatibilitas

Modul ".so" telah ditujukan untuk lingkungan berikut:

- CPython 3.14
- Android ARM64 / AArch64
- Lingkungan Linux Android

Penggunaan versi Python atau arsitektur perangkat yang tidak sesuai dapat menyebabkan kegagalan saat memuat modul.

⚠️ Disclaimer

Proyek ini ditujukan untuk keperluan edukasi, pengembangan, dan eksperimen. Pengguna bertanggung jawab atas penggunaan perangkat lunak ini serta wajib mematuhi kebijakan platform dan peraturan yang berlaku.

👨‍💻 Pengembang

SllowlyDev

GitHub: https://github.com/SllowlyDev

---

<div align="center">BOT PR

Python Automation • Cython • Android ARM64

Dikembangkan oleh SllowlyDev

</div>
