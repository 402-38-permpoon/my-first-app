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

    return f'<div style="text-align:center;background:#FFF5F7;border-radius:16px;padding:8px;border:2px dashed #FFB7C5;"><svg viewBox="0 0 300 220" width="100%" style="max-width:300px;">{pic}{txt}</svg></div>'

def new_question():
    s = random.choice(list(FORMULAS.keys()))
    if s == "triangle":
        b, h = random.choice([4, 6, 8, 10, 12]), random.randint(3, 10)
        area, name, raw = 0.5 * b * h, "รูปสามเหลี่ยม", {"b": b, "h": h}
        info, steps = f"ฐาน = {b} cm, สูง = {h} cm", ["สูตร: 1/2 x ฐาน x สูง", f"แทนค่า: 1/2 x {b} x {h}", f"ตอบ: {area:g} ตร.ซม."]
    elif s == "rectangle":
        w, l = random.randint(3, 10), random.randint(5, 14)
        area, name, raw = w * l, "รูปสี่เหลี่ยมผืนผ้า", {"w": w, "l": l}
        info, steps = f"กว้าง = {w} cm, ยาว = {l} cm", ["สูตร: กว้าง x ยาว", f"แทนค่า: {w} x {l}", f"ตอบ: {area:g} ตร.ซม."]
    elif s == "square":
        side = random.randint(3, 12)
        area, name, raw = side * side, "รูปสี่เหลี่ยมจัตุรัส", {"s": side}
        info, steps = f"ด้าน = {side} cm", ["สูตร: ด้าน x ด้าน", f"แทนค่า: {side} x {side}", f"ตอบ: {area:g} ตร.ซม."]
    else:
        r = random.choice([2, 3, 4, 5, 10])
        area, name, raw = round(3.14 * r * r, 2), "รูปวงกลม", {"r": r}
        info, steps = f"รัศมี = {r} cm", ["สูตร: 3.14 x รัศมี x รัศมี", f"แทนค่า: 3.14 x {r} x {r}", f"ตอบ: {
        
