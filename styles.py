import streamlit as st

STAGES = [
    ("Data mentah", "Rekaman booking"),
    ("Perjalanan sukses", "Booking Success"),
    ("Pelanggan", "Agregasi per Customer Id"),
    ("Sampel", "Stratified, tanpa outlier"),
    ("Klaster", "K-Means, K optimal"),
]


def inject_styles() -> None:
    """Injeksi CSS: satu keluarga huruf (Public Sans), dibedakan lewat bobot dan ukuran."""
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&display=swap');

.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stSidebar"] {
    font-family: 'Public Sans', system-ui, sans-serif;
}

.masthead { padding-top: 0.6rem; }
.masthead h1 {
    font-family: 'Public Sans', system-ui, sans-serif;
    font-weight: 700; font-size: 2.4rem; line-height: 1.12;
    letter-spacing: -0.02em; color: #17201E; margin: 0; max-width: 22ch;
}
.masthead p { margin: 0.9rem 0 0; color: #5C6662; font-size: 0.95rem; }

.route { position: relative; display: flex; margin: 2.2rem 0 0.2rem; }
.route::before {
    content: ""; position: absolute; top: 6px; left: 7px; right: 7px;
    height: 2px; background: #0E6B6B;
}
.stop {
    flex: 1; position: relative; padding: 22px 0.6rem 0 0;
    font-size: 0.8rem; line-height: 1.35; color: #5C6662;
}
.stop::before {
    content: ""; position: absolute; top: 0; left: 0;
    width: 14px; height: 14px; border-radius: 50%;
    background: #EEF0EB; border: 2px solid #0E6B6B; box-sizing: border-box;
}
.stop.end::before { background: #0E6B6B; }
.stop b { display: block; color: #17201E; font-weight: 600; font-size: 0.88rem; }

.section-head {
    font-family: 'Public Sans', system-ui, sans-serif;
    font-size: 1.25rem; font-weight: 600; line-height: 1.3; letter-spacing: -0.005em;
    color: #17201E; border-top: 1px solid #C9CFCA; padding-top: 0.85rem; margin: 2.4rem 0 1rem;
}

.figures {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    border-top: 2px solid #17201E;
}
.figure { padding: 0.95rem 1rem 0.95rem 0; border-bottom: 1px solid #C9CFCA; }
.figure .label { font-size: 0.8rem; color: #5C6662; }
.figure .value {
    font-family: 'Public Sans', system-ui, sans-serif;
    font-size: 2rem; font-weight: 600; line-height: 1.15;
    color: #17201E; margin-top: 0.25rem; font-variant-numeric: tabular-nums;
}
.figure .value.small { font-size: 1.2rem; line-height: 1.3; padding-top: 0.4rem; }

.cluster {
    display: grid; grid-template-columns: 14px minmax(0, 1fr); gap: 0.9rem;
    padding: 1.05rem 0; border-bottom: 1px solid #C9CFCA;
}
.cluster .swatch { width: 14px; height: 14px; border-radius: 3px; margin-top: 0.3rem; }
.cluster .name {
    font-size: 1.1rem; font-weight: 600; color: #17201E;
}
.cluster .meta { color: #5C6662; font-size: 0.92rem; line-height: 1.55; margin-top: 0.15rem; }
.cluster .meta strong { color: #17201E; font-weight: 600; }
.cluster .track { height: 6px; background: #DDE1DA; border-radius: 3px; margin-top: 0.6rem; max-width: 420px; }
.cluster .track span { display: block; height: 100%; border-radius: 3px; }

.note {
    border-left: 3px solid #0E6B6B; padding: 0.1rem 0 0.1rem 1rem;
    color: #17201E; line-height: 1.6; max-width: 72ch;
}

div[data-testid="stTabs"] button { font-weight: 500; }

@media (min-width: 641px) {
    .figure + .figure { padding-left: 1rem; border-left: 1px solid #C9CFCA; }
}
@media (max-width: 640px) {
    .masthead h1 { font-size: 1.9rem; }
    .stop span { display: none; }
    .stop b { font-size: 0.8rem; }
    .figure { padding-right: 0; }
}

/* tombol utama "Jalankan dengan data default": latar teal, teks putih */
[data-testid="stBaseButton-primary"],
button[kind="primary"] {
    background-color: #0E6B6B !important;
    border: 1px solid #0E6B6B !important;
}
[data-testid="stBaseButton-primary"]:hover,
button[kind="primary"]:hover {
    background-color: #0A5555 !important;
    border-color: #0A5555 !important;
}
[data-testid="stBaseButton-primary"] p,
[data-testid="stBaseButton-primary"] span,
button[kind="primary"] p {
    color: #FFFFFF !important;
}

/* label tab di bagian utama: gelap, tab aktif teal */
div[data-testid="stTabs"] button,
div[data-testid="stTabs"] button p {
    color: #17201E !important;
}
div[data-testid="stTabs"] button[aria-selected="true"],
div[data-testid="stTabs"] button[aria-selected="true"] p {
    color: #0E6B6B !important;
}
div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    background-color: #0E6B6B !important;
}
div[data-testid="stTabs"] [data-baseweb="tab-border"] {
    background-color: #C9CFCA !important;
}

/* paksa palet terang di seluruh aplikasi, termasuk sidebar dan isinya */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
[data-testid="stMain"] {
    background-color: #EEF0EB !important;
    color: #17201E !important;
}

[data-testid="stSidebar"],
[data-testid="stSidebarContent"],
[data-testid="stSidebarUserContent"] {
    background-color: #E2E6DF !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] small,
[data-testid="stExpander"] summary,
[data-testid="stExpander"] p {
    color: #17201E !important;
}

[data-testid="stFileUploaderDropzone"],
[data-testid="stFileUploader"] section {
    background-color: #EEF0EB !important;
    border-color: #C9CFCA !important;
}
[data-testid="stFileUploaderDropzone"] * {
    color: #17201E !important;
}

/* tombol Browse files dan tombol hapus file di dalam uploader */
[data-testid="stFileUploader"] button {
    background-color: #FFFFFF !important;
    border: 1px solid #C9CFCA !important;
    color: #17201E !important;
}
[data-testid="stFileUploader"] button:hover {
    border-color: #0E6B6B !important;
    color: #0E6B6B !important;
}
[data-testid="stFileUploader"] button p,
[data-testid="stFileUploader"] button span,
[data-testid="stFileUploader"] button svg {
    color: #17201E !important;
    fill: #17201E !important;
}

/* expander "Upload dataset kustom": header, isi, dan panahnya */
[data-testid="stExpander"] {
    background-color: #E2E6DF !important;
    border: 1px solid #C9CFCA !important;
    border-radius: 8px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary:hover,
[data-testid="stExpanderDetails"] {
    background-color: #E2E6DF !important;
    color: #17201E !important;
}
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary svg {
    color: #17201E !important;
    fill: #17201E !important;
}

/* checklist "Aktifkan dataset kustom" */
[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] label p,
[data-testid="stCheckbox"] label span {
    color: #17201E !important;
}
[data-testid="stCheckbox"] [data-baseweb="checkbox"] > div:first-child {
    background-color: #FFFFFF !important;
    border: 1px solid #7A847F !important;
}
[data-testid="stCheckbox"] [data-baseweb="checkbox"] input:checked + div {
    background-color: #0E6B6B !important;
    border-color: #0E6B6B !important;
}
/* tabel HTML (evaluasi dan data hasil) */
.tbl {
    overflow-x: auto; border-top: 2px solid #17201E; margin-top: 0.4rem;
}
.tbl table {
    width: 100%; border-collapse: collapse; font-size: 0.9rem; color: #17201E;
}
.tbl th {
    text-align: left; font-weight: 600; font-size: 0.8rem; color: #5C6662;
    padding: 0.6rem 0.9rem 0.6rem 0; border-bottom: 1px solid #C9CFCA;
    white-space: nowrap; background-color: #EEF0EB;
}
.tbl td {
    padding: 0.55rem 0.9rem 0.55rem 0; border-bottom: 1px solid #DDE1DA;
    background-color: #EEF0EB; font-variant-numeric: tabular-nums; white-space: nowrap;
}
.tbl tr:hover td { background-color: #E2E6DF; }
/* grafik matplotlib adalah gambar statis, tombol fullscreen dan download tidak perlu */
[data-testid="stElementToolbar"] {
    display: none !important;
}
/* tombol unduh dataset default di sidebar: putih dengan teks gelap dan garis tipis */
[data-testid="stDownloadButton"] button {
    background-color: #FFFFFF !important;
    border: 1px solid #C9CFCA !important;
    color: #17201E !important;
}
[data-testid="stDownloadButton"] button:hover {
    border-color: #0E6B6B !important;
    color: #0E6B6B !important;
}
[data-testid="stDownloadButton"] button p,
[data-testid="stDownloadButton"] button span,
[data-testid="stDownloadButton"] button svg {
    color: inherit !important;
    fill: currentColor !important;
}
/* spasi: halaman, jarak antar blok, dan sidebar */
.block-container,
[data-testid="stMainBlockContainer"] {
    padding-top: 2.5rem !important;
    padding-left: 3rem !important;
    padding-right: 3rem !important;
    padding-bottom: 3rem !important;
    max-width: 1280px;
}

[data-testid="stVerticalBlock"] {
    gap: 1.25rem !important;
}

[data-testid="stSidebarUserContent"],
[data-testid="stSidebarContent"] {
    padding: 1.75rem 1.25rem !important;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.9rem !important;
}

[data-testid="stSidebar"] hr {
    margin: 1rem 0 !important;
}

[data-testid="stColumn"] {
    padding: 0 0.5rem;
}

[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 1.75rem !important;
    margin-bottom: 0.75rem;
}

@media (max-width: 640px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
    }
}
/* filter multiselect (tab Data Hasil): label gelap, kotak putih, tag teal */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
[data-testid="stMultiSelect"] label p {
    color: #17201E !important;
}
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-color: #C9CFCA !important;
}
[data-testid="stMultiSelect"] [data-baseweb="select"] input,
[data-testid="stMultiSelect"] [data-baseweb="select"] div {
    color: #17201E !important;
}
[data-testid="stMultiSelect"] [data-baseweb="tag"] {
    background-color: #E2E6DF !important;
    border: 1px solid #C9CFCA !important;
    border-radius: 6px !important;
}
[data-testid="stMultiSelect"] [data-baseweb="tag"] span,
[data-testid="stMultiSelect"] [data-baseweb="tag"] div {
    color: #17201E !important;
}
[data-testid="stMultiSelect"] [data-baseweb="tag"] svg {
    fill: #5C6662 !important;
}
/* daftar pilihan yang terbuka */
[data-baseweb="popover"] [data-baseweb="menu"],
[data-baseweb="popover"] ul {
    background-color: #FFFFFF !important;
}
[data-baseweb="popover"] li {
    color: #17201E !important;
    background-color: #FFFFFF !important;
}
[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: #E2E6DF !important;
}
/* tombol sekunder: Sebelumnya dan Berikutnya di tab Data Hasil */
[data-testid="stBaseButton-secondary"] {
    background-color: #FFFFFF !important;
    border: 1px solid #C9CFCA !important;
    color: #17201E !important;
}
[data-testid="stBaseButton-secondary"]:hover {
    border-color: #0E6B6B !important;
    color: #0E6B6B !important;
}
[data-testid="stBaseButton-secondary"]:disabled {
    background-color: #E2E6DF !important;
    border-color: #DDE1DA !important;
    color: #8A938E !important;
}
[data-testid="stBaseButton-secondary"] p {
    color: inherit !important;
}
/* banner st.success / st.info / st.warning: latar pucat, teks gelap, garis kiri teal */
[data-testid="stAlert"],
[data-testid="stNotification"],
[data-baseweb="notification"] {
    background-color: #E2E6DF !important;
    border: 1px solid #C9CFCA !important;
    border-left: 3px solid #0E6B6B !important;
    border-radius: 6px !important;
    color: #17201E !important;
}
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] strong,
[data-baseweb="notification"] p,
[data-baseweb="notification"] span,
[data-baseweb="notification"] div {
    color: #17201E !important;
}
[data-testid="stAlert"] svg,
[data-baseweb="notification"] svg {
    fill: #0E6B6B !important;
    color: #0E6B6B !important;
}
/* navigasi bagian: tampil seperti tab, garis bawah teal untuk yang aktif */
[data-testid="stRadio"] [role="radiogroup"] {
    gap: 1.75rem !important;
    border-bottom: 1px solid #C9CFCA;
    margin-bottom: 0.75rem;
}
[data-testid="stRadio"] [role="radiogroup"] > label {
    padding: 0.5rem 0 0.6rem;
    margin: 0 !important;
    cursor: pointer;
    border-bottom: 2px solid transparent;
    margin-bottom: -1px !important;
}
[data-testid="stRadio"] [role="radiogroup"] > label > div:first-child {
    display: none !important;
}
[data-testid="stRadio"] [role="radiogroup"] > label p {
    color: #5C6662 !important;
    font-weight: 500;
    font-size: 0.98rem;
}
[data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) {
    border-bottom-color: #0E6B6B;
}
[data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) p {
    color: #0E6B6B !important;
}

</style>
""", unsafe_allow_html=True)


def render_masthead() -> None:
    """Judul utama dengan garis rute: alur data dari mentah sampai klaster."""
    stops = "".join(
        f'<div class="stop{" end" if i == len(STAGES) - 1 else ""}">'
        f'<b>{title}</b><span>{sub}</span></div>'
        for i, (title, sub) in enumerate(STAGES)
    )
    st.markdown(
        '<div class="masthead">'
        '<h1>Pola konsumsi pengguna transportasi online, dibaca sebagai rute</h1>'
        '<p>Dataset Indore OLA · Algoritma K-Means · Clustering per pelanggan</p>'
        f'<div class="route">{stops}</div>'
        '</div>',
        unsafe_allow_html=True,
    )