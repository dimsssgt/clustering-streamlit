import io

import joblib
import streamlit as st
from sklearn.metrics import silhouette_score

from data_loader import aggregate_features, load_builtin_dataset, load_uploaded_dataset
from model import attach_labels, cari_k_optimal, preprocess_for_model, run_kmeans


class _Progress:
    """Panel status dengan progress bar dan teks langkah yang sedang berjalan."""

    def __init__(self, title: str):
        self.status = st.status(title, expanded=True)
        self.bar = st.progress(0, text="Menyiapkan…")

    def step(self, pct: int, text: str) -> None:
        self.bar.progress(pct, text=text)
        self.status.update(label=text)

    def done(self, text: str) -> None:
        self.bar.progress(100, text=text)
        self.status.update(label=text, state="complete", expanded=False)

    def fail(self, text: str) -> None:
        self.status.update(label=text, state="error", expanded=True)


def run_builtin_clustering(n_sample: int) -> None:
    """Jalankan clustering menggunakan dataset bawaan (Indore OLA)."""
    prog = _Progress("Menjalankan clustering dengan data default")
    try:
        prog.step(5, "Membaca dataset Indore OLA (pertama kali bisa agak lama)")
        raw = load_builtin_dataset()

        prog.step(15, "Menghitung statistik dataset")
        st.session_state.raw_stats = {
            "total": len(raw),
            "success": int((raw["Booking Status"] == "Success").sum()),
            "cancel_cust": int((raw["Booking Status"] == "Canceled by Customer").sum()),
            "cancel_drv": int((raw["Booking Status"] == "Canceled by Driver").sum()),
        }

        _process_and_save(raw, n_sample, "Bawaan (Indore OLA)", prog)
    except Exception as e:
        prog.fail(f"Gagal: {e}")
        raise


def run_uploaded_clustering(uploaded_xlsx, n_sample: int) -> None:
    """Jalankan clustering menggunakan dataset yang di-upload user."""
    prog = _Progress("Menjalankan clustering dengan dataset kustom")
    try:
        prog.step(5, "Membaca file yang diunggah")
        raw = load_uploaded_dataset(uploaded_xlsx.read(), uploaded_xlsx.name)
        st.session_state.raw_stats = None
        _process_and_save(raw, n_sample, "Kustom", prog)
    except Exception as e:
        prog.fail(f"Gagal: {e}")
        raise


def run_custom_clustering(uploaded_xlsx, uploaded_pkl) -> None:
    """Jalankan clustering kustom (dengan opsional model PKL yang di-upload)."""
    prog = _Progress("Memproses dataset kustom")
    try:
        prog.step(5, "Membaca file yang diunggah")
        raw_c = load_uploaded_dataset(uploaded_xlsx.read(), uploaded_xlsx.name)

        prog.step(20, "Membuat fitur per pelanggan")
        df_base_c = aggregate_features(raw_c)

        prog.step(35, "Pra-proses data")
        df_s_c, df_enc_c, df_scaled_c, scaler_c = preprocess_for_model(
            df_base_c, n_sample=len(df_base_c)
        )

        if uploaded_pkl is not None:
            prog.step(60, "Memuat model PKL dan memberi label")
            km_c = joblib.load(io.BytesIO(uploaded_pkl.read()))
            for col in km_c.feature_names_in_:
                if col not in df_scaled_c.columns:
                    df_scaled_c[col] = 0
            df_scaled_c = df_scaled_c[km_c.feature_names_in_]
            labels_c = km_c.predict(df_scaled_c)
            k_clusters_c = km_c.n_clusters
            best_score_c = silhouette_score(df_scaled_c, labels_c)
        else:
            prog.step(55, "Mencari K optimal (bisa 10–30 detik)")
            k_clusters_c, best_score_c = cari_k_optimal(df_scaled_c)
            prog.step(85, f"Membentuk {k_clusters_c} klaster")
            km_c = run_kmeans(df_scaled_c, k_clusters_c)
            labels_c = km_c.labels_

        df_result_c = attach_labels(df_s_c, labels_c, k_clusters_c)
        st.session_state.result      = df_result_c
        st.session_state.model_km    = km_c
        st.session_state.scaler      = scaler_c
        st.session_state.df_enc_cols = list(df_enc_c.columns)
        st.session_state.k_clusters  = k_clusters_c
        st.session_state.best_score  = best_score_c

        prog.done("Clustering dataset kustom selesai")
    except Exception as e:
        prog.fail(f"Gagal: {e}")
        raise

    st.success(
        f"Clustering dataset kustom selesai — K = **{k_clusters_c}** "
        f"(Silhouette Score = **{best_score_c:.4f}**)"
    )


# ─── INTERNAL HELPER ────────────────────────────────────────────────────────

def _process_and_save(raw, n_sample: int, label: str, prog: _Progress) -> None:
    prog.step(25, "Membuat fitur per pelanggan")
    df_base = aggregate_features(raw)

    prog.step(40, "Sampling dan pra-proses data")
    df_s, df_enc, df_scaled, scaler = preprocess_for_model(df_base, n_sample)

    prog.step(55, "Mencari K optimal (bisa 10–30 detik)")
    k_clusters, best_score = cari_k_optimal(df_scaled)

    prog.step(85, f"Membentuk {k_clusters} klaster")
    km = run_kmeans(df_scaled, k_clusters)
    labels = km.labels_

    df_result = attach_labels(df_s, labels, k_clusters)
    st.session_state.result         = df_result
    st.session_state.model_km       = km
    st.session_state.scaler         = scaler
    st.session_state.df_enc_cols    = list(df_enc.columns)
    st.session_state.k_clusters     = k_clusters
    st.session_state.best_score     = best_score
    st.session_state.auto_run_done  = True

    prog.done(f"Clustering {label} selesai")
    st.success(
        f"Clustering Dataset {label} selesai — K optimal = **{k_clusters}** "
        f"(Silhouette Score = **{best_score:.4f}**)"
    )