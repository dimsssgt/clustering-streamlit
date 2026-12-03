import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from config import PALETTE
from theme import HEAT, INK, MUTED, PAPER, RULE, section_head


def _style_axes(ax) -> None:
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis="y", color=RULE)
    ax.set_axisbelow(True)


def render(df_result: pd.DataFrame, k_val: int) -> None:
    """Render Tab 2: Visualisasi hasil clustering."""
    urutan = [f"Klaster {i + 1}" for i in range(k_val)]
    colors = [PALETTE[i % len(PALETTE)] for i in range(k_val)]
    total = len(df_result)

    col_a, col_b = st.columns(2)

    with col_a:
        section_head("Jumlah pelanggan per klaster")
        fig, ax = plt.subplots(figsize=(6, 4))
        counts = df_result["Klaster"].value_counts().reindex(urutan).fillna(0)
        bars = ax.bar(urutan, counts.values, color=colors, width=0.6)
        for bar, c in zip(bars, counts.values):
            ax.annotate(f"{int(c):,}".replace(",", "."),
                        (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                        xytext=(0, 4), textcoords="offset points",
                        ha="center", va="bottom", fontweight="bold", color=INK)
        ax.set_ylabel("Pelanggan")
        _style_axes(ax)
        st.pyplot(fig, bbox_inches="tight")
        plt.close(fig)

    with col_b:
        section_head("Rata-rata frekuensi per klaster")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        profil_raw = df_result.groupby("Klaster")["Frekuensi_Perjalanan"].mean().reindex(urutan).fillna(0)
        bars2 = ax2.bar(urutan, profil_raw.values, color=colors, width=0.6)
        for bar, v in zip(bars2, profil_raw.values):
            ax2.annotate(f"{v:.2f}".replace(".", ","),
                         (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                         xytext=(0, 4), textcoords="offset points",
                         ha="center", va="bottom", fontweight="bold", color=INK)
        ax2.set_ylabel("Perjalanan per pelanggan")
        ax2.set_ylim(0, max(profil_raw.max() * 1.18, 1))
        _style_axes(ax2)
        st.pyplot(fig2, bbox_inches="tight")
        plt.close(fig2)

    section_head("Pola tujuan perjalanan per klaster")
    fig3, ax3 = plt.subplots(figsize=(11, 3.2))
    ct = pd.crosstab(df_result["Klaster"], df_result["Tujuan"]).reindex(urutan).fillna(0)
    sns.heatmap(ct, annot=True, fmt=".0f", cmap=HEAT, linewidths=2, linecolor=PAPER,
                mask=(ct == 0), vmin=0, cbar=False, annot_kws={"color": INK, "size": 11}, ax=ax3)
    ax3.set_ylabel("")
    ax3.set_xlabel("")
    ax3.tick_params(length=0, colors=MUTED)
    ax3.set_yticklabels(ax3.get_yticklabels(), rotation=0)
    st.pyplot(fig3, bbox_inches="tight")
    plt.close(fig3)

    col_c, col_d = st.columns(2)

    with col_c:
        section_head("Komposisi klaster")
        fig4, ax4 = plt.subplots(figsize=(6, 4.2))
        sizes = [int((df_result["Klaster"] == kl).sum()) for kl in urutan]
        wedges = ax4.pie(
            sizes, colors=colors, startangle=90, counterclock=False,
            wedgeprops=dict(width=0.36, edgecolor=PAPER, linewidth=2),
        )[0]
        ax4.text(0, 0.06, f"{total:,}".replace(",", "."), ha="center", va="center",
                 fontsize=18, fontweight="bold", color=INK)
        ax4.text(0, -0.14, "pelanggan", ha="center", va="center", fontsize=9, color=MUTED)
        ax4.legend(
            wedges,
            [f"{kl}   {s / total:.1%}".replace(".", ",") for kl, s in zip(urutan, sizes)],
            loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=10,
        )
        ax4.set_aspect("equal")
        st.pyplot(fig4, bbox_inches="tight")
        plt.close(fig4)

    with col_d:
        section_head("Sebaran frekuensi per klaster")
        fig5, ax5 = plt.subplots(figsize=(6, 4.2))
        data_box = [
            df_result[df_result["Klaster"] == kl]["Frekuensi_Perjalanan"].values
            for kl in urutan
        ]
        bp = ax5.boxplot(data_box, patch_artist=True, widths=0.5,
                         medianprops=dict(color=INK, linewidth=1.5),
                         whiskerprops=dict(color=MUTED), capprops=dict(color=MUTED),
                         flierprops=dict(markeredgecolor=MUTED, markersize=4))
        for patch, color in zip(bp["boxes"], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.35)
            patch.set_edgecolor(color)
        ax5.set_xticks(range(1, len(urutan) + 1), urutan)
        ax5.set_ylabel("Frekuensi perjalanan")
        _style_axes(ax5)
        st.pyplot(fig5, bbox_inches="tight")
        plt.close(fig5)