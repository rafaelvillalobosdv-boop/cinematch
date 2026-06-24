from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="CineMatch", page_icon="🍿", layout="centered")

st.markdown(
    """
    <style>
        .block-container { padding: 0.5rem 0 0; max-width: 480px; }
        #MainMenu, header, footer { visibility: hidden; }
        iframe { border-radius: 28px; }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "dist" / "index.html"
html = html_path.read_text(encoding="utf-8")

components.html(html, height=860, scrolling=True)
