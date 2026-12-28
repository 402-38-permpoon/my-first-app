import streamlit as st
import random
import math
import time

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

def get_shape_art(q):
    shape = q["shape"]
    raw = q["raw"]
    if shape == "triangle":
        return (
            "        /\\\n"
            "       /  \\     ความสูง (h) = " + str(raw["h"]) + " cm\n"
            "      /    \\\n"
            "     /______\\\n"
            "   ฐาน (b) = " + str(raw["b"]) + " cm"
        )
    elif shape == "rectangle":
        return (
            "   +------------------+\n"
            "   |                  |  กว้าง (w) = " + str(raw["w"]) + " cm\n"
            "   |                  |\n"
            "   +------------------+\n"
            "      ยาว (l) = " + str(raw["l"]) + " cm"
        )
    elif shape == "square":
        return (
            "   +------------+\n"
            "   |            |\n"
            "   |            |  ด้าน (s) = " + str(raw["s"]) + " cm\n"
            "   |            |\n"
            "   +------------+\n"
            "     ด้าน (s) = " + str(raw["s"]) + " cm"
        )
    elif shape == "circle":
        return (
            "        *****\n"
            "      **     **\n"
            "     *    O----*   รัศมี (r) = " + str(raw["r"]) + " cm\n"
            "      **     **\n"
            "        *****"
        )
    else:
        return (
            "      +--------------+\n"
            "     /              /  ความสูง (h) = " + str(raw["h"]) + " cm\n"
            "    /              /\n"
            "   +--------------+\n"
            "     ฐาน (b) = " + str(raw["b"]) + " cm"
        )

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
            "แทนค่า: = 1/2 x " + str(base) + " x " + str(height),
            "คำนวณ: = " + str(base // 2) + " x " + str(height),
            "ตอบ: = " + str(area) + " ตร.ซม."
        ]
    elif shape == "rectangle":
        w = random.randint(3, 15)
        l = random.randint(w + 1, 20)
        area = w * l
        name_th = "รูปสี่เหลี่ยมผืนผ้า"
        params = {"ความกว้าง (w)": str(w)
