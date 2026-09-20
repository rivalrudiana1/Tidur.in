# Tidur.in

## 1. Tajuk Projek & Ringkasan
**Tidur.in (Rekomendasi Jam Tidur Ideal)**
Tidur.in merupakan sebuah aplikasi prototaip berasaskan Python yang sangat ringkas. Aplikasi ini mengesyorkan waktu tidur yang ideal untuk individu dengan mengambil kira waktu pesakit bangun serta tempoh aktiviti harian mereka menggunakan model analisis pembelajaran mesin.

## 2. Teknologi yang Digunakan (Tech Stack)
- **Frontend**: Streamlit (Framework UI Python)
- **Backend / Sains Data**: Python 3
- **Model Ramalan (AI)**: Scikit-Learn (Algoritma Regresi Linear / Linear Regression), Pandas

## 3. Ciri-Ciri Utama & Logik Perniagaan
- **Ramalan Masa Berasaskan Model (Predictive Modeling)**: Menganalisis parameter "jam bangun" dan "durasi aktiviti harian" lalu meramal waktu (jam tidur) terbaik berpandukan set latihan menggunakan regresi linear.
- **Konversi Format Waktu Automatik**: Aplikasi melakukan perhitungan nilai perpuluhan jam dan mengubahnya menjadi format `Jam:Minit` (HH:MM).
- **Semakan Data Paparan**: Membolehkan pengguna melihat data latihan awalan di dalam antara muka untuk tujuan ketelusan maklumat.

## 4. Struktur Direktori Projek
- `app.py`: Merangkumi keseluruhan aplikasi, termasuk pengisytiharan data ringkas, latihan model (fit), serta antaramuka interaktif Streamlit di dalam satu fail.

## 5. Panduan Pemasangan & Cara Menjalankan Projek
Bagi melarikan simulasi ini pada komputer:

1. **Pemasangan Pustaka Keperluan**:
   Buka terminal anda dan muat turun modul Python yang digunakan:
   ```bash
   pip install streamlit pandas scikit-learn
   ```
2. **Jalankan Program Web Streamlit**:
   Lancarkan arahan ini pada lokasi di mana `app.py` ditempatkan:
   ```bash
   streamlit run app.py
   ```

## 6. Endpoint API / Skema Pangkalan Data
- Aplikasi tidak menggunakan pangkalan data teras atau API awam; data diselitkan secara pemprograman terus (*hardcoded data frame*) sebagai konsep pengujian model regresi di dalam struktur fail `app.py`.
