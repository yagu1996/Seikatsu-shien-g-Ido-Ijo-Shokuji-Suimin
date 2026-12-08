import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="生活支援技術 ワークシート",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit標準の余白やヘッダーを最小化してスマホで見やすくするCSS
st.markdown(
    """
    <style>
        .block-container {
            padding: 0rem !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"] {
            display: none;
        }
        footer {
            display: none;
        }
        iframe {
            border: none;
            width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# HTMLファイルを読み込んで描画
html_path = pathlib.Path(__file__).parent / "care_work_mobile_worksheet.html"
html_content = html_path.read_text(encoding="utf-8")

# iPhoneの画面サイズに合わせて十分な高さを確保し、内部スクロールを有効化
components.html(html_content, height=850, scrolling=True)