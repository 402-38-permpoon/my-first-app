import streamlit as st
import random
import math
import time
from datetime import date

# ตั้งค่าหน้าเว็บไซต์
st.set_page_config(
    page_title="เกมคำนวณพื้นที่",
    page_icon="📐",
    layout="wide"
)

st.title("📐 เกมคำนวณพื้นที่รูปทรงเรขาคณิต")

# สูตรคำนวณพื้นที่
FORMULAS = [
    "½ × ฐาน × สูง",
    "กว้าง × ยาว",
    "π × รัศมี²",
    "ด้าน × ด้าน",
    "½ × (ฐานบน + ฐานล่าง) × สูง"
]

# สร้างโจทย์ประจำวัน
def make_questions():
    rng = random.Random(date.today().toordinal())
    questions = []

    for i in range(10):
        kind = i % 5
        a = rng.randint(3, 15)
        b = rng.randint(3, 15)

        # รูปสามเหลี่ยม
        if kind == 0:
            name = "สามเหลี่ยม"
            dims = f"ฐาน {a} ซม. สูง {b} ซม."
            ans = a * b / 2
            work = f"½ × {a} × {b} = {ans:g}"

        # รูปสี่เหลี่ยมผืนผ้า
        elif kind == 1:
            name = "สี่เหลี่ยมผืนผ้า"
            dims = f"กว้าง {a} ซม. ยาว {b} ซม."
            ans = a * b
            work = f"{a} × {b} = {ans:g}"

        # รูปวงกลม
        elif kind == 2:
            name = "วงกลม"
            dims = f"รัศมี {a} ซม. (ใช้ π = 3.14)"
            ans = 3.14 * a * a
            work = f"3.14 × {a}² = {ans:.2f}"

        # รูปสี่เหลี่ยมจัตุรัส
        elif kind == 3:
            name = "สี่เหลี่ยมจัตุรัส"
            dims = f"ด้านละ {a} ซม."
            ans = a * a
            work = f"{a} × {a} = {ans:g}"

        # รูปสี่เหลี่ยมคางหมู
        else:
            name = "สี่เหลี่ยมคางหมู"
            dims = (
                f"ฐานบน {a} ซม. "
                f"ฐานล่าง {b} ซม. สูง 6 ซม."
            )
            ans = (a + b) * 6 / 2
            work = f"½ × ({a} + {b}) × 6 = {ans:g}"

        questions.append({
            "kind": kind,
            "name": name,
            "dims": dims,
            "answer": ans,
            "work": work
        })

    rng.shuffle(questions)
    return questions


# เริ่มต้นเกม
def start():
    st.session_state.update(
        questions=make_questions(),
        index=0,
        score=0,
        hearts=3,
        end=time.time() + 300,
        feedback=None,
        finished=False,
        started=True
    )


if "started" not in st.session_state:
    start()


# ระบบเกม
@st.fragment(run_every="1s")
def game():
    s = st.session_state

    remaining = max(
        0, math.ceil(s.end - time.time())
    )

    # ตรวจสอบการจบเกม
    if (
        remaining == 0
        or s.hearts <= 0
        or s.index >= len(s.questions)
    ):
        s.finished = True

    # สรุปผลเมื่อจบเกม
    if s.finished:
        st.success(f"🏆 จบเกม! คะแนนรวม {s.score} คะแนน")

        st.write(
            f"ทำไปแล้ว {min(s.index + (1 if s.feedback is not None else 0), len(s.questions))} ข้อ"
        )

        if st.button("🔄 เล่นอีกครั้ง"):
            start()
            st.rerun()

        return

    # แสดงคะแนน หัวใจ และเวลา
    c1, c2, c3 = st.columns(3)

    c1.metric("⭐ คะแนน", s.score)
    c2.metric("❤️ หัวใจ", "❤️" * s.hearts)
    c3.metric(
        "⏰ เวลาที่เหลือ",
        f"{remaining // 60:02d}:{remaining % 60:02d}"
    )

    q = s.questions[s.index]

    left, middle, right = st.columns([1, 1.2, 1.2])

    # ส่วนที่ 1 โจทย์และรูปภาพ
    with left:
        st.subheader(f"โจทย์ข้อ {s.index + 1}/10")
        st.write(q["name"])

        shapes = [
            "<polygon points='100,20 20,140 180,140'/>",
            "<rect x='20' y='40' width='160' height='100'/>",
            "<circle cx='100' cy='85' r='65'/>",
            "<rect x='40' y='25' width='120' height='120'/>",
            "<polygon points='60,35 140,35 185,140 15,140'/>"
        ]

        st.markdown(
            f"""
            <svg viewBox='0 0 200 165'
                 width='100%'
                 style='max-width:260px'>
                <g fill='#a5d8ff'
                   stroke='#2374b8'
                   stroke-width='3'>
                    {shapes[q['kind']]}
                </g>
            </svg>
            """,
            unsafe_allow_html=True
        )

        st.write(q["dims"])

    # ส่วนที่ 2 ตอบคำถาม
    with middle:
        st.subheader("📝 ตอบคำถาม")

        if s.feedback is None:

            with st.form(f"answer_{s.index}"):

                choice = st.radio(
                    "เลือกสูตรพื้นที่",
                    FORMULAS,
                    index=None
                )

                value = st.number_input(
                    "คำตอบ (ตารางเซนติเมตร)",
                    min_value=0.0,
                    step=0.01
                )

                submitted = st.form_submit_button(
                    "ส่งคำตอบ"
                )

            if submitted:
                if choice is None:
                    st.warning("กรุณาเลือกสูตรก่อนส่งคำตอบ")

                else:
                    correct = (
                        choice == FORMULAS[q["kind"]]
                        and abs(value - q["answer"]) < 0.005
                    )

                    s.feedback = correct

                    if correct:
                        s.score += 100
                    else:
                        s.hearts -= 1

                    st.rerun()

        else:
            if s.feedback:
                st.success("ตอบถูก! +100 คะแนน")
            else:
                st.error(
                    f"ตอบผิด คำตอบที่ถูกคือ "
                    f"{q['answer']:g} ตร.ซม."
                )

            if st.button("ข้อต่อไป"):
                s.index += 1
                s.feedback = None
                st.rerun()

    # ส่วนที่ 3 เฉลยและวิธีทำ
    with right:
        st.subheader("💡 เฉลยและวิธีทำ")

        if s.feedback is not None:

            st.write(
                "สูตร:",
                FORMULAS[q["kind"]]
            )

            st.write(
                "แทนค่า:",
                q["work"]
            )

            st.write(
                f"พื้นที่ = {q['answer']:g} ตารางเซนติเมตร"
            )

        else:
            st.info("เฉลยจะแสดงหลังส่งคำตอบ")

    st.caption(
        "คะแนนสะสมในรอบนี้: "
        + str(s.score)
        + " คะแนน"
    )


game()
