import streamlit as st
import random
import math
import time

FORMULAS = {
    "triangle": "1/2 x ฐาน x สูง",
    "rectangle": "กว้าง x ยาว",
    "square": "ด้าน x ด้าน",
    "circle": "3.14 x รัศมี x รัศมี",
}
OPTIONS = list(FORMULAS.values())

def draw_cute_shape(q):
    s = q["shape"]
    r = q["raw"]
    face = (
        '<circle cx="136" cy="120" r="5" fill="#333"/>'
        '<circle cx="164" cy="120" r="5" fill="#333"/>'
        '<circle cx="127" cy="129" r="5" fill="#FF9AA2"/>'
        '<circle cx="173" cy="129" r="5" fill="#FF9AA2"/>'
        '<path d="M 142 130 Q 150 138 158 130" stroke="#333" stroke-width="3" fill="none"/>'
    )
    if s == "triangle":
        pic = '<polygon points="150,25 45,180 255,180" fill="#89CFF0" stroke="#4682B4" stroke-width="4"/>' + face
        txt = f'<text x="150" y="205" text-anchor="middle" font-size="16" font-weight="bold">ฐาน={r["b"]} cm | สูง={r["h"]} cm</text>'
    elif s == "rectangle":
        pic = '<rect x="45" y="65" width="210" height="110" rx="10" fill="#B5EAD7" stroke="#52B788" stroke-width="4"/>' + face
        txt = f'<text x="150" y="205" text-anchor="middle" font-size="16" font-weight="bold">กว้าง={r["w"]} cm | ยาว={r["l"]} cm</text>'
    elif s == "square":
        pic = '<rect x="85" y="45" width="130" height="130" rx="12" fill="#FFDAC1" stroke="#F4A261" stroke-width="4"/>' + face
        txt = f'<text x="150" y="205" text-anchor="middle" font-size="16" font-weight="bold">ด้าน={r["s"]} cm</text>'
    else:
        pic = '<circle cx="150" cy="115" r="70" fill="#E2C2FF" stroke="#9B5DE5" stroke-width="4"/>' + face
        txt = f'<text x="150" y="205" text-anchor="middle" font-size="16" font-weight="bold">รัศมี={r["r"]} cm</text>'

    return f'<div style="text-align:center;background:#FFF5F7;border-radius:16px;padding
