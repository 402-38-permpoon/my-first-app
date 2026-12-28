import streamlit as st
import random
import time
from datetime import date
from streamlit_autorefresh import st_autorefresh

# ==========================================
# ตั้งค่าหน้าเว็บไซต์
# ==========================================
st.set_page_config(
    page_title="เกมคำนวณพื้นที่รูปทรงเรขาคณิต",
    page_icon="📐",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #eef5fb;
}
.main-title {
    background: linear-gradient(90deg,#9bc9ff,#d4eaff);
    padding: 18px;
    border-radius: 16px;
    text-align: center;
    color: #17365d;
    font-size: 27px;
    font-weight: bold;
}
.info-card {
    background: white;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #cbd9e8;
    margin-bottom: 10px;
}
.question-box {
    background: #e0f0ff;
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    font-size: 20px;
}
.success-box {
    background: #d8f5df;
    padding: 15px;
    border-radius: 10px;
    color: #17652b;
}
.error-box {
    background: #ffe0e0;
    padding: 15px;
    border-radius: 10px;
    color: #a51e1e;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# คลังโจทย์
# ==========================================
QUESTIONS = [
    {
        "shape": "สามเหลี่ยม",
        "emoji": "🔺",
        "a": 12, "b": 8,
        "unit": "ซม.",
        "formula": "พื้นที่ = 1/2 × ฐาน × สูง",
        "choices": [
            "พื้นที่ = ฐาน × สูง",
            "พื้นที่ = 1/2 × ฐาน × สูง",
            "พื้นที่ = กว้าง × ยาว",
            "พื้นที่ = π × รัศมี²"
        ],
        "correct_formula": "พื้นที่ = 1/2 × ฐาน × สูง",
        "answer": 48,
        "solution": "1/2 × 12 × 8 = 48 ตารางเซนติเมตร",
        "description": "รูปสามเหลี่ยมมีฐาน 12 ซม. และสูง 8 ซม. จงหาพื้นที่"
    },
    {
        "shape": "สี่เหลี่ยมผืนผ้า",
        "emoji": "▭",
        "a": 10, "b": 6,
        "unit": "ซม.",
        "formula": "พื้นที่ = กว้าง × ยาว",
        "choices": [
            "พื้นที่ = กว้าง × ยาว",
            "พื้นที่ = 1/2 × ฐาน × สูง",
            "พื้นที่ = π × รัศมี²",
            "พื้นที่ = ด้าน × ด้าน"
        ],
        "correct_formula": "พื้นที่ = กว้าง × ยาว",
        "answer": 60,
        "solution": "10 × 6 = 60 ตารางเซนติเมตร",
        "description": "รูปสี่เหลี่ยมผืนผ้ามีกว้าง 6 ซม. และยาว 10 ซม. จงหาพื้นที่"
    },
    {
        "shape": "วงกลม",
        "emoji": "⭕",
        "a": 7, "b": 0,
        "unit": "ซม.",
        "formula": "พื้นที่ = π × รัศมี²",
        "choices": [
            "พื้นที่ = กว้าง × ยาว",
            "พื้นที่ = ด้าน × ด้าน",
            "พื้นที่ = π × รัศมี²",
            "พื้นที่ = 1/2 × ฐาน × สูง"
        ],
        "correct_formula": "พื้นที่ = π × รัศมี²",
        "answer": 154,
        "solution": "22/7 × 7 × 7 = 154 ตารางเซนติเมตร",
        "description": "วงกลมมีรัศมี 7 ซม. กำหนดให้ π = 22/7 จงหาพื้นที่"
    },
    {
        "shape": "สี่เหลี่ยมจัตุรัส",
        "emoji": "◻️",
        "a": 9, "b": 0,
        "unit": "ซม.",
        "formula": "พื้นที่ = ด้าน × ด้าน",
        "choices": [
            "พื้นที่ = π × รัศมี²",
            "พื้นที่ = ด้าน × ด้าน",
            "พื้นที่ = กว้าง × ยาว",
            "พื้นที่ = 1/2 × ฐาน × สูง"
        ],
        "correct_formula": "พื้นที่ = ด้าน × ด้าน",
        "answer": 81,
        "solution": "9 × 9 = 81 ตารางเซนติเมตร",
        "description": "สี่เหลี่ยมจัตุรัสมีความยาวด้านละ 9 ซม. จงหาพื้นที่"
    },
    {
        "shape": "สามเหลี่ยม",
        "emoji": "🔺",
        "a": 10, "b": 6,
        "unit": "ซม.",
        "formula": "พื้นที่ = 1/2 × ฐาน × สูง",
        "choices": [
            "พื้นที่ = กว้าง × ยาว",
            "พื้นที่ = ด้าน × ด้าน",
            "พื้นที่ = 1/2 × ฐาน × สูง",
            "พื้นที่ = π × รัศมี²"
        ],
        "correct_formula": "พื้นที่ = 1/2 × ฐาน × สูง",
        "answer": 30,
        "solution": "1/2 × 10 × 6 = 30 ตารางเซนติเมตร",
        "description": "สามเหลี่ยมมีฐาน 10 ซม. และสูง 6 ซม. จงหาพื้นที่"
    }
]

# ==========================================
# กำหนดข้อมูลเริ่มต้น
# ==========================================
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    st.session_state.player = "ผู้เล่น"
    st.session_state.score = 0
    st.session_state.hearts = 3
    st.session_state.index = 0
    st.session_state.answered = False
    st.session_state.finished = False
    st.session_state.start_time = time.time()
    st.session_state.time_limit = 120
    st.session_state.results = []
    st.session_state.leaderboard = []
    st.session_state.questions = random.sample(QUESTIONS, len(QUESTIONS))

# ==========================================
# ตรวจสอบเวลา
# ==========================================
remaining = max(
    0,
    st.session_state.time_limit -
    int(time.time() - st.session_state.start_time)
)

if remaining <= 0 or st.session_state.hearts <= 0:
    st.session_state.finished = True

if not st.session_state.finished:
    st_autorefresh(interval=1000, key="timer")

# ==========================================
# ส่วนหัวเว็บไซต์
# ==========================================
st.markdown(
    '<div class="main-title">🎮 เกมคำนวณพื้นที่รูปทรงเรขาคณิต ⭐</div>',
    unsafe_allow_html=True
)

st.write("")

# ==========================================
# แถบข้อมูลผู้เล่น
# ==========================================
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("🏆 คะแนน", st.session_state.score)

with c2:
    st.metric("❤️ หัวใจ", "❤️" * st.session_state.hearts)

with c3:
    st.metric("⏱️ เวลาที่เหลือ", f"{remaining} วินาที")

with c4:
    st.metric("📝 ข้อที่", f"{min(st.session_state.index + 1, 5)}/5")

st.progress(min(st.session_state.index / 5, 1.0))

# ==========================================
# หน้าจอเล่นเกม
# ==========================================
if not st.session_state.finished:

    q = st.session_state.questions[st.session_state.index]

    left, middle, right = st.columns([1, 1.1, 1])

    # คอลัมน์ซ้าย: โจทย์
    with left:
        st.markdown("### 📐 1. โจทย์ประจำวัน")

        st.markdown(
            f"""
            <div class="info-card">
                <h2 style="text-align:center;">{q['emoji']}</h2>
                <h3 style="text-align:center;">{q['shape']}</h3>
                <p>{q['description']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if q["shape"] == "สามเหลี่ยม":
            st.info(f"ฐาน = {q['a']} {q['unit']}\n\nสูง = {q['b']} {q['unit']}")
        elif q["shape"] == "สี่เหลี่ยมผืนผ้า":
            st.info(f"กว้าง = {q['b']} {q['unit']}\n\nยาว = {q['a']} {q['unit']}")
        elif q["shape"] == "วงกลม":
            st.info(f"รัศมี = {q['a']} {q['unit']}\n\nπ = 22/7")
        else:
            st.info(f"ความยาวด้าน = {q['a']} {q['unit']}")

    # คอลัมน์กลาง: ตอบคำถาม
    with middle:
        st.markdown("### 🧮 2. เลือกสูตรและตอบคำถาม")

        with st.form("answer_form"):
            formula = st.radio(
                "เลือกสูตรคำนวณที่ถูกต้อง",
                q["choices"],
                key=f"formula_{st.session_state.index}"
            )

            answer = st.number_input(
                "กรอกคำตอบพื้นที่",
                min_value=0.0,
                step=1.0,
                key=f"answer_{st.session_state.index}"
            )

            submitted = st.form_submit_button(
                "🚀 ส่งคำตอบ",
                use_container_width=True
            )

        if submitted and not st.session_state.answered:

            correct = (
                formula == q["correct_formula"]
                and abs(answer - q["answer"]) < 0.01
            )

            if correct:
                st.session_state.score += 100
                st.session_state.results.append("ถูก")
                st.success("🎉 ตอบถูกต้อง! ได้รับ 100 คะแนน")
            else:
                st.session_state.hearts -= 1
                st.session_state.results.append("ผิด")
                st.error("❌ คำตอบไม่ถูกต้อง ลองศึกษาวิธีทำด้านล่าง")

            st.session_state.answered = True
            st.rerun()

        # แสดงวิธีทำ
        if st.session_state.answered:
            st.markdown("### 💡 3. เฉลยและวิธีทำ")

            st.markdown(
                f"""
                <div class="info-card">
                    <b>สูตร:</b> {q['formula']}<br><br>
                    <b>แทนค่า:</b> {q['solution']}<br><br>
                    <b>คำตอบ:</b> {q['answer']} ตารางเซนติเมตร
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button("➡️ ไปข้อถัดไป", use_container_width=True):
                st.session_state.index += 1
                st.session_state.answered = False

                if st.session_state.index >= len(st.session_state.questions):
                    st.session_state.finished = True

                st.rerun()

    # คอลัมน์ขวา: ผลคะแนน
    with right:
        st.markdown("### 🏅 4. ผลการเล่น")

        st.markdown(
            f"""
            <div class="info-card">
                <h3>⭐ คะแนนสะสม</h3>
                <h1 style="text-align:center;color:#2375c5;">
                    {st.session_state.score}
                </h1>
                <hr>
                <h3>❤️ หัวใจคงเหลือ</h3>
                <h2 style="text-align:center;">
                    {"❤️" * st.session_state.hearts}
                </h2>
                <hr>
                <p>ตอบถูก: {st.session_state.results.count("ถูก")} ข้อ</p>
                <p>ตอบผิด: {st.session_state.results.count("ผิด")} ข้อ</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### 📊 ตารางอันดับคะแนน")

        rankings = st.session_state.leaderboard + [
            {
                "name": st.session_state.player,
                "score": st.session_state.score
            }
        ]

        rankings.sort(key=lambda x: x["score"], reverse=True)

        st.dataframe(
            [
                {
                    "อันดับ": i + 1,
                    "ผู้เล่น": item["name"],
                    "คะแนน": item["score"]
                }
                for i, item in enumerate(rankings)
            ],
            use_container_width=True,
            hide_index=True
        )

# ==========================================
# หน้าสรุปผลเมื่อจบเกม
# ==========================================
else:

    st.balloons()

    st.markdown("## 🏆 สิ้นสุดการเล่นเกม!")

    total = len(st.session_state.results)
    correct = st.session_state.results.count("ถูก")
    wrong = st.session_state.results.count("ผิด")

    st.success("ขอบคุณที่ร่วมเล่นเกมคำนวณพื้นที่รูปทรงเรขาคณิต")

    a, b, c = st.columns(3)

    a.metric("คะแนนรวม", st.session_state.score)
    b.metric("ตอบถูก", correct)
    c.metric("ตอบผิด", wrong)

    st.markdown("### 📋 สรุปผลการเล่น")

    st.write(f"จำนวนข้อที่ทำ: {total} ข้อ")
    st.write(f"หัวใจที่เหลือ: {'❤️' * st.session_state.hearts}")
    st.write(f"คะแนนที่ได้รับ: {st.session_state.score} คะแนน")

    st.markdown("### 🥇 ตารางคะแนน")

    rankings = st.session_state.leaderboard + [
        {
            "name": st.session_state.player,
            "score": st.session_state.score
        }
    ]

    rankings.sort(key=lambda x: x["score"], reverse=True)

    st.table([
        {
            "อันดับ": i + 1,
            "ผู้เล่น": item["name"],
            "คะแนน": item["score"]
        }
        for i, item in enumerate(rankings)
    ])

    if st.button("🔄 เริ่มเล่นใหม่", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# ==========================================
# ส่วนท้ายเว็บไซต์
# ==========================================
st.markdown("---")
st.caption(
    "📐 Geometry Calculator Game | "
    "เว็บไซต์เกมเพื่อการเรียนรู้คณิตศาสตร์"
)
