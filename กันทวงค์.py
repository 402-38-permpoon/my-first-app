import streamlit as st
import random
import math
import time

st.set_page_config(
    page_title="เว็บเรขาคณิตคำนวณพื้นที่",
    page_icon="🍓",
    layout="wide"
)
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #FFF5F7 0%, #F0F8FF 50%, #F5FFF0 100%);
    }
    .cute-card {
        background-color: #FFFFFF;
        border-radius: 20px;
        padding: 18px;
        border: 3px solid #FFD1DC;
        box-shadow: 0 6px 15px rgba(255, 182, 193, 0.25);
        margin-bottom: 12px;
    }
    .cute-title {
        color: #FF6B9D;
        font-size: 32px;
        font-weight: bold;
        margin-bottom: 0px;
    }
    .cute-sub {
        color: #7B8CDE;
        font-size: 16px;
        margin-top: 0px;
    }
    .stat-pill {
        background-color: #FFFFFF;
        border-radius: 16px;
        padding: 10px 14px;
        border: 2px solid #C7E9FB;
        text-align: center;
        box-shadow: 0 4px 10px rgba(0,0,0,0.04);
    }
    .stat-label {
        font-size: 13px;
        color: #666;
    }
    .stat-val {
        font-size: 20px;
        font-weight: bold;
        color: #333;
    }
</style>
""", unsafe_allow_html=True)
FORMULAS = {
    "triangle": "½ × ฐาน × สูง",
    "rectangle": "กว้าง × ยาว",
    "square": "ด้าน × ด้าน",
    "circle": "3.14 × รัศมี × รัศมี",
    "parallelogram": "ฐาน × สูง",
}

ALL_FORMULA_OPTIONS = [
    "½ × ฐาน × สูง",
    "กว้าง × ยาว",
    "ด้าน × ด้าน",
    "3.14 × รัศมี × รัศมี",
    "ฐาน × สูง",
]

def get_cute_shape_svg(q):
    shape = q["shape"]
    raw = q["raw"]
    cute_face = """
        <circle cx="136" cy="122" r="5.5" fill="#2D3142"/>
        <circle cx="164" cy="122" r="5.5" fill="#2D3142"/>
        <circle cx="134" cy="120" r="2" fill="#FFFFFF"/>
        <circle cx="162" cy="120" r="2" fill="#FFFFFF"/>
        <circle cx="127" cy="131" r="5" fill="#FF9AA2" opacity="0.7"/>
        <circle cx="173" cy="131" r="5" fill="#FF9AA2" opacity="0.7"/>
        <path d="M 142 132 Q 150 141 158 132" stroke="#2D3142" stroke-width="3" fill="none" stroke-linecap="round"/>
    """

    if shape == "triangle":
        inner = (
            '<polygon points="150,28 45,185 255,185" fill="#89CFF0" stroke="#4682B4" stroke-width="4" stroke-linejoin="round"/>'
            '<line x1="150" y1="28" x2="150" y2="185" stroke="#4682B4" stroke-width="2" stroke-dasharray="6,4"/>'
            + cute_face
            + '<text x="150" y="212" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3
