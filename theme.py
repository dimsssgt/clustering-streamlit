"""Sistem visual bersama: warna, format angka, dan komponen HTML kecil."""

import matplotlib as mpl
import pandas as pd
import streamlit as st
from matplotlib.colors import LinearSegmentedColormap

from config import PALETTE

PAPER = "#EEF0EB"
INK = "#17201E"
MUTED = "#5C6662"
RULE = "#C9CFCA"
ROUTE = PALETTE[0]

HEAT = LinearSegmentedColormap.from_list("rute", [PAPER, "#A9D1CA", "#6FAFA6"])


def apply_chart_style() -> None:
    """Terapkan gaya matplotlib yang sama untuk semua grafik."""
    mpl.rcParams.update({
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "axes.edgecolor": RULE,
        "axes.labelcolor": MUTED,
        "axes.titlecolor": INK,
        "axes.titlesize": 13,
        "axes.titleweight": "normal",
        "axes.labelsize": 10,
        "text.color": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "font.family": ["Public Sans", "DejaVu Sans"],
        "font.size": 10,
        "grid.color": RULE,
        "grid.linewidth": 0.8,
        "legend.frameon": False,
    })


def id_int(n) -> str:
    """Format bilangan bulat gaya Indonesia: 1.000."""
    return f"{int(n):,}".replace(",", ".")


def id_dec(x: float, nd: int = 1) -> str:
    """Format desimal gaya Indonesia: 1,5."""
    return f"{x:,.{nd}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def section_head(text: str) -> None:
    st.markdown(f'<div class="section-head">{text}</div>', unsafe_allow_html=True)


def figures(items: list[tuple[str, str]]) -> None:
    """Baris angka dengan garis tipis, bukan kartu."""
    cells = "".join(
        f'<div class="figure"><div class="label">{label}</div>'
        f'<div class="value{" small" if len(val) > 12 else ""}">{val}</div></div>'
        for label, val in items
    )
    st.markdown(f'<div class="figures">{cells}</div>', unsafe_allow_html=True)


def html_table(df: pd.DataFrame) -> None:
    """Tabel HTML biasa. Warnanya dikontrol CSS, tidak mengikuti tema browser."""
    head = "".join(f"<th>{c}</th>" for c in df.columns)
    rows = "".join(
        "<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>"
        for row in df.itertuples(index=False)
    )
    st.markdown(
        f'<div class="tbl"><table><thead><tr>{head}</tr></thead>'
        f'<tbody>{rows}</tbody></table></div>',
        unsafe_allow_html=True,
    )