import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Comparator", layout="wide")

st.title("Passport & Visa Comparator")

passport = st.text_input("Passport").strip().upper()
visa = st.text_input("Visa").strip()

folder = "data"

def pisahkan(data):

    data = str(data).replace(" ", "")

    if "/" not in data:
        return None, None

    a, b = data.split("/", 1)

    # Passport selalu diawali huruf
    if a[:1].isalpha():
        return a.upper(), b

    if b[:1].isalpha():
        return b.upper(), a

    return None, None


if st.button("Cari"):

    hasil = []

    for file in os.listdir(folder):

        if not file.endswith(".csv"):
            continue

        path = os.path.join(folder, file)

        df = pd.read_csv(path, dtype=str).fillna("")

        for kolom in df.columns:

            for isi in df[kolom]:

                p, v = pisahkan(isi)

                if p is None:
                    continue

                cocok = True

                if passport != "":
                    cocok &= (passport == p)

                if visa != "":
                    cocok &= (visa == v)

                if cocok:

                    hasil.append({
                        "Passport": p,
                        "Visa": v,
                        "Kolom": kolom,
                        "File": file
                    })

    if len(hasil) == 0:

        st.error("Data tidak ditemukan")

    else:

        st.success(f"{len(hasil)} data ditemukan")

        st.dataframe(pd.DataFrame(hasil), use_container_width=True)