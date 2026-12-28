import streamlit as st
import random
import math
import time

# ---------------- ข้อมูลสูตรและรูปทรง ----------------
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

# ---------------- ฟังก์ชันสร้างภาพประกอบรูปทรง ----------------
def get_shape_art(q):
    shape = q["shape"]
    raw = q["raw"]
    if shape == "triangle":
        return f"""
         /\\
        /  \\      ความสูง (h) = {raw['h']} cm
       /    \\
      /______\\
    ฐาน (b) = {raw['b']} cm
"""
    elif shape == "rectangle":
        return f"""
    +------------------+
    |                  |  กว้าง (w) = {raw['w']} cm
    |                  |
    +------------------+
       ยาว (l) = {raw['l']} cm
"""
    elif shape == "square":
        return f"""
    +------------+
    |            |
    |            |  ด้าน (s) = {raw['s']} cm
    |            |
    +------------+
      ด้าน (s) = {raw['s']} cm
"""
    elif shape == "circle":
        return f"""
         *****
       **     **
      *    O----*   รัศมี (r) = {raw['r']} cm
       **     **
         *****
"""
    else:
        return f"""
       +--------------+
      /              /  ความสูง (h) = {raw['h']} cm
     /              /
    +--------------+
      ฐาน (b) = {raw['b']} cm
"""

# ---------------- ฟังก์ชันสร้างโจทย์ ----------------
def generate_question():
    shape = random.choice(["triangle", "rectangle", "square", "circle", "parallelogram"])

    if shape == "triangle":
        base = random.choice([4, 6, 8, 10, 12, 14, 16])
        height = random.randint(3, 12)
        area = 0.5 * base * height
        name_th = "รูปสามเหลี่ยม"
        params = {"ฐาน (b)": f"{base} cm", "ความสูง (h)": f"{height} cm"}
        raw = {"b": base, "h": height}
        steps = [
            "สูตร: พื้นที่ = 1/2 x ฐาน x สูง",
            f"แทนค่า: = 1/2 x {base} x {height
