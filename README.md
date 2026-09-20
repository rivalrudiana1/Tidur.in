# Tidur.in

## 1. Judul Proyek & Ringkasan
**Tidur.in (Rekomendasi Jam Tidur Ideal)**
Tidur.in merupakan sebuah aplikasi prototipe berbasis Python yang sangat sederhana. Aplikasi ini merekomendasikan waktu tidur yang ideal untuk individu dengan memperhitungkan waktu bangun serta durasi aktivitas harian mereka menggunakan model analisis *machine learning*.

## 2. Teknologi yang Digunakan (Tech Stack)
- **Frontend**: Streamlit (Framework UI Python)
- **Backend / Data Science**: Python 3
- **Model Prediksi (AI)**: Scikit-Learn (Algoritma Linear Regression), Pandas

## 3. Fitur Utama & Logika Bisnis
- **Prediksi Waktu Berbasis Model (Predictive Modeling)**: Menganalisis parameter "jam bangun" dan "durasi aktivitas harian", kemudian memprediksi waktu (jam tidur) terbaik berdasarkan *dataset* pelatihan menggunakan *linear regression*.
- **Konversi Format Waktu Otomatis**: Aplikasi melakukan perhitungan nilai desimal jam dan mengubahnya menjadi format `Jam:Menit` (HH:MM).
- **Pratinjau Data**: Memungkinkan pengguna melihat data pelatihan awal di dalam antarmuka untuk tujuan transparansi informasi.

## 4. Struktur Direktori Proyek
- `app.py`: Mencakup keseluruhan aplikasi, termasuk deklarasi data sederhana, pelatihan model (*fit*), serta antarmuka interaktif Streamlit di dalam satu file.

## 5. Panduan Instalasi & Cara Menjalankan Proyek
Untuk menjalankan simulasi ini di komputer:

1. **Instalasi Pustaka (Dependencies)**:
   Buka terminal Anda dan unduh modul Python yang dibutuhkan:
   ```bash
   pip install streamlit pandas scikit-learn
   ```
2. **Jalankan Program Web Streamlit**:
   Jalankan perintah ini pada lokasi di mana file `app.py` berada:
   ```bash
   streamlit run app.py
   ```

## 6. Endpoint API / Skema Database
- Aplikasi tidak menggunakan database inti atau API publik; data dimasukkan secara terprogram langsung (*hardcoded dataframe*) sebagai konsep pengujian model regresi di dalam struktur file `app.py`.
