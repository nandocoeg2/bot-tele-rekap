# Bot Telegram Rekapitulasi Data

Bot Telegram ini dirancang untuk mengotomatiskan proses pengumpulan data, termasuk teks dan gambar, dan menyimpannya secara terstruktur di Google Sheets dan Google Drive.

---

## Fitur Utama

- **Registrasi Pengguna**: Pengguna dapat mendaftar menggunakan NIK atau ID Telegram.
- **Pemilihan Divisi**: Mengelompokkan pengguna berdasarkan divisi yang dipilih.
- **Rekapitulasi Data**: Memungkinkan pengguna untuk mengirim data berupa teks dan gambar.
- **Pencegahan Input Ganda**: Memberikan peringatan jika pengguna mencoba memasukkan data yang sama lebih dari sekali.
- **Integrasi Google Drive**: Gambar yang dikirim secara otomatis diunggah ke folder Google Drive tertentu dan link-nya disimpan.
- **Integrasi Google Sheets**: Semua data (teks, link gambar, info pengguna) secara otomatis dicatat dalam lembar kerja Google Sheets.

---

## Persyaratan

- Python 3.10 atau lebih baru
- `pip` untuk manajemen paket Python
- Akun Google
- Akun Telegram

---

## Panduan Pengaturan

### Langkah 1: Kloning dan Instalasi Dependensi

1.  **Kloning Repositori (jika ada)**
    ```bash
    git clone <URL_REPOSITORI_ANDA>
    cd bot-tele-rekap
    ```

2.  **Buat dan Aktifkan Lingkungan Virtual (Direkomendasikan)**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Instal Pustaka yang Diperlukan**
    ```bash
    pip install -r requirements.txt
    ```

### Langkah 2: Konfigurasi Kredensial Google Cloud

Bot ini menggunakan **OAuth 2.0** untuk mengakses Google Drive dan Sheets atas nama Anda. Anda perlu membuat kredensial yang sesuai.

1.  **Buat Proyek Baru** di [Google Cloud Console](https://console.cloud.google.com/).
2.  **Aktifkan API**: Buka bagian "APIs & Services" dan aktifkan **Google Drive API** dan **Google Sheets API**.
3.  **Konfigurasi Layar Persetujuan OAuth**:
    -   Buka halaman [OAuth consent screen](https://console.cloud.google.com/apis/credentials/consent).
    -   Pilih **External** dan isi informasi yang diperlukan (nama aplikasi, email, dll.).
    -   Tambahkan email Google Anda ke bagian **Test users**.
4.  **Buat Kredensial Klien OAuth 2.0**:
    -   Buka halaman [Credentials](https://console.cloud.google.com/apis/credentials).
    -   Klik **+ CREATE CREDENTIALS** -> **OAuth client ID**.
    -   Pilih **Desktop app** sebagai jenis aplikasi.
    -   Setelah dibuat, unduh file JSON kredensial tersebut dan **ganti namanya menjadi `client_secret.json`**. Letakkan di direktori utama proyek.

### Langkah 3: Konfigurasi Bot

1.  **Dapatkan Token Bot Telegram**: Bicaralah dengan **BotFather** di Telegram untuk membuat bot baru dan dapatkan token API-nya.
2.  **Siapkan Google Drive dan Sheets**:
    -   Buat **Google Sheet** baru dan catat **ID**-nya dari URL.
    -   Buat **folder** baru di Google Drive dan catat **ID**-nya dari URL.
3.  **Isi File `config.py`**: Buka file `config.py` dan isi semua variabel dengan informasi yang telah Anda kumpulkan.

    ```python
    # config.py
    TELEGRAM_TOKEN = 'TOKEN_BOT_TELEGRAM_ANDA'
    GOOGLE_SHEET_ID = 'ID_GOOGLE_SHEET_ANDA'
    GOOGLE_DRIVE_FOLDER_ID = 'ID_FOLDER_GOOGLE_DRIVE_ANDA'
    GOOGLE_SHEET_WORKSHEET_NAME = 'NamaTabSheetAnda' # Contoh: 'Sheet1' atau 'Rekap Data'
    ```

---

## Menjalankan Bot

1.  **Otentikasi Pertama Kali**:
    -   Jalankan bot untuk pertama kalinya:
        ```bash
        python main.py
        ```
    -   Browser Anda akan terbuka secara otomatis. Pilih akun Google yang benar dan berikan izin yang diminta oleh aplikasi.
    -   Setelah berhasil, file `token.json` akan dibuat. Anda tidak perlu melakukan ini lagi kecuali Anda menghapus file tersebut.

2.  **Menjalankan Secara Normal**: Untuk setiap kali berikutnya, cukup jalankan perintah yang sama.

---

## Cara Menggunakan Bot

Bot ini menyediakan perintah yang mudah digunakan melalui menu saran di Telegram.

-   `/start`: Memulai interaksi dan menampilkan menu utama.
-   `/registrasi`: Mendaftarkan NIK atau ID unik Anda ke sistem.
-   `/divisi`: Memilih atau mengubah divisi Anda.
-   `/rekap`: Memulai alur untuk mengirimkan data teks dan gambar.
-   `/cancel`: Membatalkan operasi yang sedang berlangsung (misalnya, saat proses rekap).
