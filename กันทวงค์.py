import streamlit as st
import random
import math
import time

# 1. ข้อมูลสูตรคำนวณ
FORMULAS = {
    "triangle": "1/2 x ฐาน x สูง",
    "rectangle": "กว้าง x ยาว",
    "square": "ด้าน x ด้าน",
    "circle": "3.14 x รัศมี x รัศมี",
    "parallelogram": "ฐาน x สูง",
}

ALL_FORMULA_OPTIONS = [
    "1/2 x ฐาน x สูง",
    "กว้าง x ยาว",
    "ด้าน x ด้าน",
    "3.14 x รัศมี x รัศมี",
    "ฐาน x สูง",
]

# 2. ฟังก์ชันวาดรูปทรงหน้าตาน่ารัก (SVG แบบง่าย ไม่มีปัญหา Syntax)
def get_cute_shape_svg(q):
    shape = q["shape"]
    raw = q["raw"]

    face = (
        '<circle cx="136" cy="122" r="5" fill="#2D3142"/>'
        '<circle cx="164" cy="122" r="5" fill="#2D3142"/>'
        '<circle cx="134" cy="120" r="2" fill="#FFFFFF"/>'
        '<circle cx="162" cy="120" r="2" fill="#FFFFFF"/>'
        '<circle cx="127" cy="131" r="5" fill="#FF9AA2"/>'
        '<circle cx="173" cy="131" r="5" fill="#FF9AA2"/>'
        '<path d="M 142 132 Q 150 140 158 132" stroke="#2D3142" stroke-width="3" fill="none"/>'
    )

    if shape == "triangle":
        body = (
            '<polygon points="150,28 45,185 255,185" fill="#89CFF0" stroke="#4682B4" stroke-width="4"/>'
            '<line x1="150" y1="28" x2="150" y2="185" stroke="#4682B4" stroke-width="2" stroke-dasharray="6,4"/>'
            + face
            + '<text x="150" y="212" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3142">ฐาน b = '
            + str(raw["b"])
            + ' cm</text>'
            + '<text x="160" y="95" text-anchor="start" font-size="15" font-weight="bold" fill="#2D3142">สูง h = '
            + str(raw["h"])
            + ' cm</text>'
        )
    elif shape == "rectangle":
        body = (
            '<rect x="40" y="65" width="220" height="115" rx="10" fill="#B5EAD7" stroke="#52B788" stroke-width="4"/>'
            + face
            + '<text x="150" y="208" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3142">ยาว l = '
            + str(raw["l"])
            + ' cm</text>'
            + '<text x="150" y="52" text-anchor="middle" font-size="15" font-weight="bold" fill="#2D3142">กว้าง w = '
            + str(raw["w"])
            + ' cm</text>'
        )
    elif shape == "square":
        body = (
            '<rect x="85" y="45" width="130" height="130" rx="12" fill="#FFDAC1" stroke="#F4A261" stroke-width="4"/>'
            + face
            + '<text x="150" y="205" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3142">ด้าน s = '
            + str(raw["s"])
            + ' cm</text>'
            + '<text x="225" y="115" text-anchor="start" font-size="14" font-weight="bold" fill="#2D3142">s = '
            + str(raw["s"])
            + ' cm</text>'
        )
    elif shape == "circle":
        body = (
            '<circle cx="150" cy="118" r="72" fill="#E2C2FF" stroke="#9B5DE5" stroke-width="4"/>'
            '<line x1="150" y1="118" x2="222" y2="118" stroke="#6A4C93" stroke-width="3" stroke-dasharray="4,3"/>'
            + face
            + '<text x="190" y="108" text-anchor="middle" font-size="14" font-weight="bold" fill="#2D3142">r='
            + str(raw["r"])
            + '</text>'
            + '<text x="150" y="212" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3142">รัศมี r = '
            + str(raw["r"])
            + ' cm</text>'
        )
    else:
        body = (
            '<polygon points="85,65 260,65 215,178 40,178" fill="#A0E7E5" stroke="#00B4D8" stroke-width="4"/>'
            '<line x1="85" y1="65" x2="85" y2="178" stroke="#0077B6" stroke-width="2" stroke-dasharray="5,4"/>'
            + face
            + '<text x="135" y="208" text-anchor="middle" font-size="16" font-weight="bold" fill="#2D3142">ฐาน b = '
            + str(raw["b"])
            + ' cm</text>'
            + '<text x="92" y="115" text-anchor="start" font-size="14" font-weight="bold" fill="#2D3142">h='
            + str(raw["h"])
            + '</text>'
        )

    return (
        '<div style="text-align:center; background:#FFF5F7; border-radius:16px; padding:10px; border:2px dashed #FFB7C5;">'
        '<svg viewBox="0 0 300 225" width="100%" style="max-width:320px;">'
        + body
        + '</svg></div>'
    )

# 3. ฟังก์ชันสุ่มโจทย์ประจำวัน
def generate_question():
    shape = random.choice(["triangle", "rectangle", "square", "circle", "parallelogram"])

    if shape == "triangle":
        base = random.choice([4, 6, 8, 10, 12, 14, 16])
        height = random.randint(3, 12)
        area = 0.5 * base * height
        name_th = "รูปสามเหลี่ยม"
        params = {"ฐาน (b)": str(base) + " cm", "ความสูง (h)": str(height) + " cm"}
        raw = {"b": base, "h": height}
        steps = [
            "สูตร: พื้นที่ = 1/2 x ฐาน x สูง",
            "แทนค่า: = 1/2 x " + str(base) + " x " +
