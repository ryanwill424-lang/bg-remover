"""
Background Remover — upload an image, get back a transparent PNG.
Uses rembg (a local U2Net AI model — no API key, no cloud).
UI styled to match the image-convertor / video-converter projects.
"""

import io
from pathlib import Path

import streamlit as st
from PIL import Image
from rembg import remove

st.set_page_config(page_title="Background Remover", layout="centered")

# ── Theme (matches image-convertor / video-converter) ─────────────────────────
st.markdown("""
<style>
:root {
  --bg:#0f1220; --panel:#171a2b; --panel-2:#1f2338; --text:#e8eaf3;
  --muted:#9aa0bd; --accent:#5b8cff; --accent-2:#3f6fe0; --good:#34d399;
  --border:#2a2f49;
}
* { font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif !important; }
/* Don't override Streamlit's Material icon font — the rule above turns the
   upload-icon ligature into literal "upload" text otherwise. */
[data-testid="stIconMaterial"], .material-icons, .material-symbols-rounded,
span[class*="material-symbols"], span[class*="material-icons"] {
  font-family: "Material Symbols Rounded","Material Symbols Outlined","Material Icons" !important;
}
.stApp { background: var(--bg) !important; }
.block-container { max-width: 780px; padding-top: 2.4rem; }

/* Header */
.hdr { text-align:center; margin-bottom: 22px; }
.hdr h1 {
  margin:0; font-size:2.4rem; font-weight:800; letter-spacing:.5px;
  background: linear-gradient(90deg,#7aa2ff,#b69cff);
  -webkit-background-clip:text; background-clip:text; color:transparent;
}
.hdr .sub { color:var(--muted); margin:8px 0 0; font-size:1rem; }

/* File uploader -> dropzone */
section[data-testid="stFileUploaderDropzone"] {
  background: var(--panel) !important;
  border: 2px dashed var(--border) !important;
  border-radius: 14px !important;
  padding: 28px 18px !important;
  transition: border-color .15s, background .15s;
}
section[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--accent) !important; background: var(--panel-2) !important;
}
section[data-testid="stFileUploaderDropzone"] * { color: var(--text) !important; }
section[data-testid="stFileUploaderDropzone"] small { color: var(--muted) !important; }
section[data-testid="stFileUploaderDropzone"] button {
  background: var(--accent) !important; color:#fff !important;
  border:1px solid var(--accent) !important; border-radius:9px !important; font-weight:600 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
  color: var(--muted) !important; letter-spacing:1px; text-transform:uppercase; font-size:.78rem;
}

/* Download button (green, like the converters' Download) */
[data-testid="stDownloadButton"] button {
  background: var(--good) !important; color:#06281c !important;
  border:1px solid var(--good) !important; border-radius:10px !important;
  font-weight:700 !important; letter-spacing:.3px;
}
[data-testid="stDownloadButton"] button:hover { filter: brightness(1.05); }

/* Spinner / images */
.stSpinner > div { border-top-color: var(--accent) !important; }
[data-testid="stImage"] img { border-radius:10px; border:1px solid var(--border); }

/* Footer */
.foot { text-align:center; color:var(--muted); font-size:.78rem; margin-top:34px; }

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hdr">
  <h1>Background Remover</h1>
  <p class="sub">Remove image backgrounds with a local AI model. Everything runs on
  your own machine — no cloud, no API, no account.</p>
</div>
""", unsafe_allow_html=True)

# ── Upload ────────────────────────────────────────────────────────────────────
uploaded = st.file_uploader(
    "Drag & drop an image here, or click to browse",
    type=["jpg", "jpeg", "png", "webp"],
    label_visibility="collapsed",
)

if uploaded:
    original = Image.open(uploaded).convert("RGBA")

    col1, col2 = st.columns(2)
    with col1:
        st.caption("Original")
        st.image(original, use_container_width=True)

    with st.spinner("Removing background…"):
        result: Image.Image = remove(original)

    with col2:
        st.caption("Background removed")
        st.image(result, use_container_width=True)

    buf = io.BytesIO()
    result.save(buf, format="PNG")
    buf.seek(0)

    stem = Path(uploaded.name).stem
    w, h = result.size
    st.caption(f"Output: {w} × {h} px · PNG with transparency")

    st.download_button(
        label="Download PNG",
        data=buf,
        file_name=f"{stem}_no_bg.png",
        mime="image/png",
        use_container_width=True,
    )

st.markdown(
    '<div class="foot">100% local · powered by rembg (U2Net) · no accounts · no cloud</div>',
    unsafe_allow_html=True,
)
