import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

from config import PALETTE
from model import preprocess_for_model
from theme import INK, MUTED, RULE, figures, html_table, id_dec, id_int, section_head


def render(df_result: pd.DataFrame, k_val: int) -> None:
    """Render Tab 3: Evaluasi model (Elbow & Silhouette)."""
    section_head("Elbow dan silhouette")

    with st.spinner("Menghitung skor untuk semua nilai K…"):
        df_tmp = df_result.reset_index()[["Customer Id", "Frekuensi_Perjalanan", "Tujuan"]]
        _, _, df_scaled_eval, _ = preprocess_for_model(df_tmp, n_sample=min(500, len(df_tmp)))

        inertia_list, sil_list = [], []
        K_range = list(range(2, 11))
        for k in K_range:
            km_tmp = KMeans(n_clusters=k, random_state=42, n_init=10)
            km_tmp.fit(df_scaled_eval)
            inertia_list.append(km_tmp.inertia_)
            sil_list.append(silhouette_score(df_scaled_eval, km_tmp.labels_))

    accent = PALETTE[1]
    fig6, (ax6, ax7) = plt.subplots(1, 2, figsize=(12, 4.2))

    for ax, ys, ylabel in [
        (ax6, inertia_list, "Inertia"),
        (ax7, sil_list, "Silhouette score"),
    ]:
        ax.plot(K_range, ys, color=PALETTE[0], linewidth=2, marker="o", markersize=6,
                markerfacecolor=PALETTE[0], markeredgecolor=PALETTE[0])
        ax.margins(y=0.14)
        ax.axvline(k_val, color=accent, linestyle=(0, (3, 3)), linewidth=1.5)
        ax.text(k_val + 0.12, 0.96, f"K = {k_val}", color=accent, fontsize=10,
                fontweight="bold", va="top", transform=ax.get_xaxis_transform())
        ax.set_xlabel("Jumlah klaster (K)")
        ax.set_ylabel(ylabel)
        ax.set_xticks(K_range)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
        ax.grid(axis="y", color=RULE)
        ax.set_axisbelow(True)

    st.pyplot(fig6, bbox_inches="tight")
    plt.close(fig6)

    cur_sil = sil_list[k_val - 2]
    cur_ine = inertia_list[k_val - 2]
    figures([
        ("K optimal", str(k_val)),
        ("Silhouette score", id_dec(cur_sil, 4)),
        ("Inertia", id_int(round(cur_ine))),
    ])

    quality = (
        "sangat baik" if cur_sil > 0.5
        else ("cukup baik" if cur_sil > 0.3 else "kurang baik")
    )
    st.markdown(
        f'<div class="note"><strong>Interpretasi.</strong> Silhouette score '
        f'{id_dec(cur_sil, 4)} berarti kualitas klaster <strong>{quality}</strong>. '
        f'Nilai mendekati 1 menunjukkan klaster yang terpisah jelas. '
        f'Di atas 0,5 umumnya dianggap baik. Lihat catatan fitur di bagian ringkasan '
        f'sebelum menafsirkan nilai setinggi ini.</div>',
        unsafe_allow_html=True,
    )

    section_head("Perbandingan semua nilai K")
    df_eval = pd.DataFrame({
        "K": K_range,
        "Inertia": [id_int(round(v)) for v in inertia_list],
        "Silhouette score": [id_dec(v, 4) for v in sil_list],
        "Status": ["Optimal" if k == k_val else "" for k in K_range],
    })
    html_table(df_eval)