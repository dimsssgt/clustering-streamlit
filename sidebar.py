import os

import streamlit as st

from config import DATASET_PATH


@st.cache_data(show_spinner=False)
def _read_default_dataset() -> bytes:
    """Baca file dataset bawaan sekali, lalu simpan di cache."""
    with open(DATASET_PATH, "rb") as f:
        return f.read()


def render_sidebar() -> dict:
    """
    Render sidebar konfigurasi dan kembalikan dict berisi input user:
      - run_btn: bool
      - run_custom_btn: bool
      - uploaded_xlsx: UploadedFile | None
      - uploaded_pkl: UploadedFile | None
      - n_sample: int
    """
    with st.sidebar:
        st.markdown(
            '<div class="section-head" style="margin-top:0;border-top:none;padding-top:0">Konfigurasi</div>',
            unsafe_allow_html=True,
        )
        st.markdown("---")

        n_sample = 1000

        st.markdown(" ")
        with st.expander("Upload dataset kustom", expanded=False):
            st.caption("Gunakan fitur ini jika ingin mengganti dataset dengan file lain.")
            uploaded_xlsx = st.file_uploader(
                "Upload file dataset (xlsx / csv)",
                type=["xlsx", "csv"],
                key="custom_upload",
            )
            uploaded_pkl = st.file_uploader(
                "Upload model PKL (opsional)",
                type=["pkl"],
                key="custom_pkl",
            )
            use_custom = st.checkbox("Aktifkan dataset kustom", value=False)

            if use_custom and uploaded_xlsx:
                run_custom_btn = st.button(
                    "▶ Jalankan dengan Dataset Kustom",
                    use_container_width=True,
                )
            else:
                run_custom_btn = False
                if use_custom:
                    st.info("Upload file dataset terlebih dahulu.")

        run_btn = st.button(
            "Jalankan dengan data default",
            use_container_width=True,
            type="primary",
        )

        st.markdown(" ")
        if os.path.exists(DATASET_PATH):
            st.download_button(
                "Unduh dataset default (Indore OLA)",
                data=_read_default_dataset(),
                file_name=os.path.basename(DATASET_PATH),
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )
        else:
            st.caption("Dataset default tidak ditemukan.")

    return {
        "run_btn": run_btn,
        "run_custom_btn": run_custom_btn,
        "uploaded_xlsx": uploaded_xlsx,
        "uploaded_pkl": uploaded_pkl,
        "n_sample": n_sample,
    }