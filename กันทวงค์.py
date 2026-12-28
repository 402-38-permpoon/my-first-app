import streamlit as st
import random
import math
import time

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="เว็บเรขาคณิตคำนวณพื้นที่",
    page_icon="📐",
    layout="wide"
)

# ---------------- ข้อมูลรูปทรงและสูตร ----------------
FORMULAS = {
    "square": "ด้าน × ด้าน",
    "rectangle": "กว้าง × ยาว",
    "triangle": "½ × ฐาน × สูง",
    "circle": "π × r² (ใช้ π ≈ 3.14)",
    "parallelogram": "ฐาน × สูง",
}

ALL_FORMULA_OPTIONS = [
    "ด้าน × ด้าน",
    "กว้าง × ยาว",
    "½ × ฐาน × สูง",
    "π × r² (ใช้ π ≈ 3.14)",
    "ฐาน × สูง",
]

# ---------------- ฟังก์ชันสร้างโจทย์ ----------------
def generate_question():
    shapes = ["triangle", "rectangle", "square", "circle", "parallelogram"]
    shape = random.choice(shapes)

    if shape == "triangle":
        base = random.choice([4, 6, 8, 10, 12, 14, 16])
        height = random.randint(3, 12)
        area = 0.5 * base * height
        name_th = "รูปสามเหลี่ยม"
        params = {"ฐาน (b)": f"{base} cm", "ความสูง (h)": f"{height} cm"}
        raw = {"b": base, "h": height}
        steps = [
            "สูตร: พื้นที่ = ½ × ฐาน × สูง",
            f"แทนค่า: = ½ × {base} × {height}",
            f"คำนวณ: = {base // 2} × {height}",
            f"ตอบ: = {area:g} ตร.ซม. (cm²)"
        ]
    elif shape == "rectangle":
        w = random.randint(3, 15)
        l = random.randint(w + 1, 20)
        area = w * l
        name_th = "รูปสี่เหลี่ยมผืนผ้า"
        params = {"ความกว้าง (w)": f"{w} cm", "ความยาว (l)": f"{l} cm"}
        raw = {"w": w, "l": l}
        steps = [
            "สูตร: พื้นที่ = กว้าง × ยาว",
            f"แทนค่า: = {w} × {l}",
            f"ตอบ: = {area:g} ตร.ซม. (cm²)"
        ]
    elif shape == "square":
        s = random.randint(3, 15)
        area = s * s
        name_th = "รูปสี่เหลี่ยมจัตุรัส"
        params = {"ด้าน (s)": f"{s} cm"}
        raw = {"s": s}
        steps = [
            "สูตร: พื้นที่ = ด้าน × ด้าน",
            f"แทนค่า: = {s} × {s}",
            f"ตอบ: = {area:g} ตร.ซม. (cm²)"
        ]
    elif shape == "circle":
        r = random.choice([2, 3, 4, 5, 7, 10])
        area = round(3.14 * r * r, 2)
        name_th = "รูปวงกลม"
        params = {"รัศมี (r)": f"{r} cm"}
        raw = {"r": r}
        steps
        
