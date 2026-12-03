import math

import pandas as pd
import streamlit as st

from theme import html_table, id_int, section_head

PER_HALAMAN = 20


def _geser_halaman(key: str, delta: int, halaman_total: int) -> None:
    """Pindah ke halaman sebelum atau sesudahnya, dibatasi 1 sampai halaman terakhir."""
    st.session_state[key] = min(max(1, st.session_state[key] + delta), halaman_total)


def render(df_result: pd.DataFrame) -> None:
    """Render Tab 4: Tabel hasil clustering dengan filter, halaman, dan unduhan."""
    section_head("Hasil clustering per pelanggan")

    col_k, col_t = st.columns(2)
    with col_k:
        filter_klaster = st.multiselect(
            "Filter klaster",
            options=df_result["Klaster"].unique().tolist(),
            default=df_result["Klaster"].unique().tolist(),
        )
    with col_t:
        filter_tujuan = st.multiselect(
            "Filter tujuan",
            options=df_result["Tujuan"].unique().tolist(),
            default=df_result["Tujuan"].unique().tolist(),
        )

    df_show = df_result[
        df_result["Klaster"].isin(filter_klaster) &
        df_result["Tujuan"].isin(filter_tujuan)
    ].reset_index()
    total = len(df_show)

    tampil_semua = st.checkbox("Tampilkan semua pelanggan", value=False)

    if tampil_semua:
        page_df = df_show
        st.caption(f"Menampilkan semua {id_int(total)} pelanggan")
    else:
        halaman_total = max(1, math.ceil(total / PER_HALAMAN))

        # Kunci halaman mengikuti filter, supaya ganti filter selalu kembali ke halaman 1
        key = f"halaman_{hash((tuple(filter_klaster), tuple(filter_tujuan)))}"
        if key not in st.session_state:
            st.session_state[key] = 1
        st.session_state[key] = min(st.session_state[key], halaman_total)
        halaman = st.session_state[key]

        nav_prev, nav_info, nav_next = st.columns([1, 2, 1])
        with nav_prev:
            st.button(
                "Sebelumnya",
                key=f"prev_{key}",
                disabled=halaman <= 1,
                on_click=_geser_halaman,
                args=(key, -1, halaman_total),
                use_container_width=True,
            )
        with nav_info:
            st.markdown(
                f"<div style='text-align:center; padding-top:0.5rem; color:#5C6662'>"
                f"Halaman <strong style='color:#17201E'>{halaman}</strong> dari {halaman_total}"
                f"</div>",
                unsafe_allow_html=True,
            )
        with nav_next:
            st.button(
                "Berikutnya",
                key=f"next_{key}",
                disabled=halaman >= halaman_total,
                on_click=_geser_halaman,
                args=(key, 1, halaman_total),
                use_container_width=True,
            )

        mulai = (halaman - 1) * PER_HALAMAN
        akhir = min(mulai + PER_HALAMAN, total)
        page_df = df_show.iloc[mulai:akhir]
        if total:
            st.caption(
                f"Menampilkan {id_int(mulai + 1)}–{id_int(akhir)} dari {id_int(total)} pelanggan"
            )
        else:
            st.caption("Tidak ada pelanggan yang cocok dengan filter ini.")

    html_table(page_df)

    csv = df_show.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Unduh hasil sebagai CSV",
        data=csv,
        file_name="hasil_clustering_indore_ola.csv",
        mime="text/csv",
        use_container_width=True,
    )