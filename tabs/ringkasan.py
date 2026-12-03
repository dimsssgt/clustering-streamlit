import pandas as pd
import streamlit as st

from config import PALETTE
from theme import id_dec, id_int, figures, section_head


def render(df_result: pd.DataFrame, k_val: int, raw_stats: dict | None) -> None:
    """Render Tab 1: Ringkasan hasil clustering."""

    if raw_stats:
        section_head("Dataset Indore OLA")
        figures([
            ("Total rekaman", id_int(raw_stats["total"])),
            ("Perjalanan sukses", id_int(raw_stats["success"])),
            ("Dibatalkan customer", id_int(raw_stats["cancel_cust"])),
            ("Dibatalkan driver", id_int(raw_stats["cancel_drv"])),
        ])

    section_head("Hasil clustering")
    total = len(df_result)
    avg_frek = df_result["Frekuensi_Perjalanan"].mean()
    n_klaster = df_result["Klaster"].nunique()
    tujuan_dom = df_result["Tujuan"].mode()[0]
    figures([
        ("Pelanggan dianalisis", id_int(total)),
        ("Rata-rata frekuensi", f"{id_dec(avg_frek)}x"),
        ("Jumlah klaster", str(n_klaster)),
        ("Tujuan dominan", tujuan_dom),
    ])

    section_head("Profil setiap klaster")
    profil = df_result.groupby("Klaster").agg(
        Jumlah_Pelanggan=("Frekuensi_Perjalanan", "count"),
        Rata_Rata_Frekuensi=("Frekuensi_Perjalanan", "mean"),
        Tujuan_Dominan=("Tujuan", lambda x: x.mode()[0]),
    ).reset_index()
    profil["_no"] = profil["Klaster"].str.split().str[-1].astype(int)
    profil = profil.sort_values("_no").reset_index(drop=True)

    r_max = profil["Rata_Rata_Frekuensi"].max()
    r_min = profil["Rata_Rata_Frekuensi"].min()

    rows = []
    for _, row in profil.iterrows():
        color = PALETTE[(row["_no"] - 1) % len(PALETTE)]
        share = row["Jumlah_Pelanggan"] / total * 100
        tipe = ""
        if r_max != r_min:
            if row["Rata_Rata_Frekuensi"] == r_max:
                tipe = " Pengguna paling aktif."
            elif row["Rata_Rata_Frekuensi"] == r_min:
                tipe = " Pengguna paling jarang."
        rows.append(
            f'<div class="cluster">'
            f'<span class="swatch" style="background:{color}"></span>'
            f'<div>'
            f'<div class="name">{row["Klaster"]}</div>'
            f'<div class="meta">{id_int(row["Jumlah_Pelanggan"])} pelanggan ({id_dec(share)}%) · '
            f'rata-rata perjalanan <strong>{id_dec(row["Rata_Rata_Frekuensi"], 2)}x</strong> · '
            f'dominan <strong>{row["Tujuan_Dominan"]}</strong>.{tipe}</div>'
            f'<div class="track"><span style="width:{share:.1f}%;background:{color}"></span></div>'
            f'</div></div>'
        )
    st.markdown("".join(rows), unsafe_allow_html=True)
