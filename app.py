import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# =========================
# DATASET
# =========================
data = {
    "jam_bangun": [
        5.0, 5.5, 6.0, 6.5, 7.0, 7.5,
        8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0
    ],
    "aktivitas": [
        8, 7, 7, 6, 6, 5,
        5, 4, 4, 3, 3, 2, 1
    ],
    "jam_tidur": [
        21.0, 21.5, 22.0, 22.5, 23.0, 23.5,
        24.0, 24.5, 25.0, 25.5, 26.0, 26.5, 27.0
    ]
}

df = pd.DataFrame(data)

# =========================
# TRAINING MODEL
# =========================
X = df[["jam_bangun", "aktivitas"]]
y = df["jam_tidur"]

model = LinearRegression()
model.fit(X, y)

# =========================
# STREAMLIT UI
# =========================
st.title("Tidur.in")
st.subheader("Rekomendasi Jam Tidur Ideal")
st.write("Masukkan jam bangun dan durasi aktivitas harian Kamu.")

jam_bangun = st.number_input(
    "Jam bangun (contoh 6.0)",
    min_value=4.0,
    max_value=12.0,
    step=0.5
)

aktivitas = st.number_input(
    "Durasi aktivitas harian (jam)",
    min_value=0,
    max_value=12,
    step=1
)

def konversi_jam(jam):
    if jam >= 24:
        jam = jam - 24
    jam_int = int(jam)
    menit = int((jam - jam_int) * 60)
    return f"{jam_int:02d}:{menit:02d}"

if st.button("Proses"):
    hasil = model.predict([[jam_bangun, aktivitas]])[0]
    jam_format = konversi_jam(hasil)

    st.success(f"Jam tidur ideal Kamu sekitar pukul {jam_format}")
    st.caption("Rekomendasi dihitung menggunakan regresi linear")

# =========================
# INFO TAMBAHAN
# =========================
with st.expander("Lihat data latihan"):
    st.dataframe(df)
