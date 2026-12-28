import streamlit as st
import random
import math
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# ตั้งค่าหน้าเว็บ (Wide layout เพื่อให้เหมือน UI Wireframe 3 คอลัมน์)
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
        steps = [
            "สูตร: พื้นที่ = π × r² (ใช้ π ≈ 3.14)",
            f"แทนค่า: = 3.14 × {r}²",
            f"คำนวณ: = 3.14 × {r * r}",
            f"ตอบ: = {area:g} ตร.ซม. (cm²)"
        ]
    else:  # parallelogram
        base = random.randint(4, 15)
        height = random.randint(3, 12)
        area = base * height
        name_th = "รูปสี่เหลี่ยมด้านขนาน"
        params = {"ฐาน (b)": f"{base} cm", "ความสูง (h)": f"{height} cm"}
        raw = {"b": base, "h": height}
        steps = [
            "สูตร: พื้นที่ = ฐาน × สูง",
            f"แทนค่า: = {base} × {height}",
            f"ตอบ: = {area:g} ตร.ซม. (cm²)"
        ]

    return {
        "shape": shape,
        "name_th": name_th,
        "params": params,
        "raw": raw,
        "correct_formula": FORMULAS[shape],
        "correct_area": area,
        "steps": steps,
    }

# ---------------- ฟังก์ชันวาดรูปทรงเรขาคณิต ----------------
def draw_shape(q):
    fig, ax = plt.subplots(figsize=(4.5, 3.8))
    ax.set_aspect('equal')
    ax.axis('off')
    shape = q["shape"]
    raw = q["raw"]

    if shape == "triangle":
        poly = patches.Polygon([[0, 0], [10, 0], [5, 7]], closed=True, facecolor='#64B5F6', edgecolor='#1565C0', linewidth=3)
        ax.add_patch(poly)
        ax.plot([5, 5], [0, 7], linestyle='--', color='#0D47A1', linewidth=1.8)
        ax.text(5, -1.0, f"b = {raw['b']} cm", ha='center', fontsize=12, fontweight='bold')
        ax.text(5.4, 3.5, f"h = {raw['h']} cm", va='center', fontsize=12, fontweight='bold')
        ax.set_xlim(-1.5, 11.5)
        ax.set_ylim(-2, 8.5)

    elif shape == "rectangle":
        rect = patches.Rectangle((0, 0), 10, 6, facecolor='#81C784', edgecolor='#2E7D32', linewidth=3)
        ax.add_patch(rect)
        ax.text(5, -1.0, f"l = {raw['l']} cm", ha='center', fontsize=12, fontweight='bold')
        ax.text(10.5, 3, f"w = {raw['w']} cm", va='center', fontsize=12, fontweight='bold')
        ax.set_xlim(-1.5, 14)
        ax.set_ylim(-2, 7.5)

    elif shape == "square":
        sq = patches.Rectangle((0, 0), 7, 7, facecolor='#FFB74D', edgecolor='#EF6C00', linewidth=3)
        ax.add_patch(sq)
        ax.text(3.5, -1.0, f"s = {raw['s']} cm", ha='center', fontsize=12, fontweight='bold')
        ax.text(7.5, 3.5, f"s = {raw['s']} cm", va='center', fontsize=12, fontweight='bold')
        ax.set_xlim(-1.5, 10.5)
        ax.set_ylim(-2, 8.5)

    elif shape == "circle":
        circ = patches.Circle((5, 5), 4, facecolor='#BA68C8', edgecolor='#6A1B9A', linewidth=3)
        ax.add_patch(circ)
        ax.plot([5, 9], [5, 5], color='#4A148C', linewidth=2.5)
        ax.plot(5, 5, 'o', color='#4A148C')
        ax.text(7, 5.5, f"r = {raw['r']} cm", ha='center', fontsize=12, fontweight='bold')
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)

    elif shape == "parallelogram":
        poly = patches.Polygon([[0, 0], [9, 0], [11.5, 6], [2.5, 6]], closed=True, facecolor='#4DD0E1', edgecolor='#00838F', linewidth=3)
        ax.add_patch(poly)
        ax.plot([2.5, 2.5], [0, 6], linestyle='--', color='#006064', linewidth=1.8)
        ax.text(4.5, -1.0, f"b = {raw['b']} cm", ha='center', fontsize=12, fontweight='bold')
        ax.text(3.0, 3.0, f"h = {raw['h']} cm", va='center', fontsize=12, fontweight='bold')
        ax.set_xlim(-1, 13)
        ax.set_ylim(-2, 7.5)

    return fig

# ---------------- เริ่มต้น Session State ----------------
def init_game():
    st.session_state.score = 0
    st.session_state.hearts = 3
    st.session_state.combo = 0
    st.session_state.current_q_num = 1
    st.session_state.total_q = 10
    st.session_state.question = generate_question()
    st.session_state.answered = False
    st.session_state.last_result = None
    st.session_state.hint_used = False
    st.session_state.game_over = False
    st.session_state.start_time = time.time()
    st.session_state.time_limit = 300  # 5 นาที (300 วินาที)
    st.session_state.leaderboard = [
        {"name": "น้องคิดเลข (ม.4)", "score": 850},
        {"name": "สมชาย (ม.4/1)", "score": 720},
        {"name": "วันทนา (ม.4/2)", "score": 650},
    ]

if "score" not in st.session_state:
    init_game()

if "player_name" not in st.session_state:
    st.session_state.player_name = "ผู้เล่นทั่วไป"

# คำนวณเวลาที่เหลือ
elapsed = int(time.time() - st.session_state.start_time)
remaining_time = max(0, st.session_state.time_limit - elapsed)
mins, secs = divmod(remaining_time, 60)

if remaining_time == 0 and not st.session_state.game_over:
    st.session_state.game_over = True

# ---------------- แถบด้านบน (Header) ----------------
h1, h2, h3, h4, h5 = st.columns([2.5, 1.5, 1.2, 1.5, 1.5])
with h1:
    st.title("📐 เว็บเรขาคณิตคำนวณพื้นที่")
    st.caption("เกมฝึกจำสูตรและคำนวณพื้นที่รูปทรงเรขาคณิต")
with h2:
    st.metric("⭐ คะแนน", st.session_state.score, f"คอมโบ x{st.session_state.combo}")
with h3:
    hearts_str = "❤️" * st.session_state.hearts + "🤍" * (3 - st.session_state.hearts)
    st.markdown(f"**ชีวิต:**\n\n### {hearts_str}")
    st.caption(f"ด่าน: {st.session_state.current_q_num}/{st.session_state.total_q}")
with h4:
    st.metric("⏳ เวลาที่เหลือ", f"{mins:02d}:{secs:02d}")
with h5:
    focus_mode = st.toggle("โหมดเน้นสมาธิ", value=False)
    st.session_state.player_name = st.text_input("ชื่อผู้เล่น", value=st.session_state.player_name, label_visibility="collapsed")

st.divider()

# ---------------- หน้าสรุปผลเมื่อจบเกม ----------------
if st.session_state.game_over:
    st.balloons()
    st.header("🏆 สรุปผลการเล่นเกม")
    st.success(f"ยินดีด้วยคุณ **{st.session_state.player_name}** ทำคะแนนรวมได้ **{st.session_state.score} คะแนน**!")
    st.write(f"ทำไปทั้งหมด {min(st.session_state.current_q_num, st.session_state.total_q)} / {st.session_state.total_q} ข้อ | หัวใจที่เหลือ: {st.session_state.hearts}")

    # อัปเดตตารางอันดับคะแนน
    board = list(st.session_state.leaderboard)
    board.append({"name": st.session_state.player_name, "score": st.session_state.score})
    board = sorted(board, key=lambda x: x["score"], reverse=True)

    st.subheader("🥇 อันดับคะแนนสูงสุด (High Scores)")
    st.table(board[:5])

    if st.button("🔄 เล่นใหม่อีกครั้ง", type="primary", use_container_width=True):
        init_game()
        st.rerun()
    st.stop()

# ---------------- หน้าเล่นเกม 3 คอลัมน์ (ตาม UI Wireframe) ----------------
q = st.session_state.question
if focus_mode:
    col1, col2 = st.columns([1.1, 1.3], gap="large")
    col3 = None
else:
    col1, col2, col3 = st.columns([1.1, 1.2, 1.1], gap="medium")

# คอลัมน์ที่ 1: โจทย์ประจำด่าน
with col1:
    st.subheader(f"⭐ 1. โจทย์ประจำด่าน ({q['name_th']})")
    fig = draw_shape(q)
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("**ข้อมูลของรูปทรง:**")
    for k, v in q["params"].items():
        st.write(f"- **{k}:** {v}")

    if st.button("💡 ดูคำใบ้สูตร (-10 คะแนน)", disabled=st.session_state.hint_used or st.session_state.answered):
        st.session_state.hint_used = True
        st.session_state.score = max(0, st.session_state.score - 10)
        st.rerun()

    if st.session_state.hint_used:
        st.info(f"คำใบ้สูตร: **พื้นที่ = {q['correct_formula']}**")

# คอลัมน์ที่ 2: ตอบคำถาม
with col2:
    st.subheader("⏱️ 2. ตอบคำถามภายในเวลา!")
    st.markdown("**ขั้นที่ 1: เลือกสูตรคำนวณที่ถูกต้อง**")
    selected_formula = st.radio(
        "เลือกสูตร:",
        ALL_FORMULA_OPTIONS,
        disabled=st.session_state.answered,
        label_visibility="collapsed"
    )

    st.markdown("**ขั้นที่ 2: คำนวณหาพื้นที่แล้วใส่คำตอบ (ตร.ซม.)**")
    user_answer = st.number_input(
        "คำตอบ:",
        min_value=0.0,
        step=0.5,
        format="%.2f",
        disabled=st.session_state.answered,
        label_visibility="collapsed"
    )

    b1, b2 = st.columns(2)
    with b1:
        submit_btn = st.button("🚀 ส่งคำตอบ!", type="primary", use_container_width=True, disabled=st.session_state.answered)
    with b2:
        next_btn = st.button("➡️ ข้อต่อไป", use_container_width=True, disabled=not st.session_state.answered)

    if submit_btn:
        formula_ok = (selected_formula == q["correct_formula"])
        answer_ok = math.isclose(user_answer, q["correct_area"], abs_tol=0.1)

        if formula_ok and answer_ok:
            st.session_state.combo += 1
            bonus = 100 + (st.session_state.combo - 1) * 10
            st.session_state.score += bonus
            st.session_state.last_result = {
                "ok": True,
                "msg": f"✅ ตอบถูก! +{bonus} คะแนน 🎉",
            }
        else:
            st.session_state.combo = 0
            st.session_state.hearts = max(0, st.session_state.hearts - 1)
            reason = []
            if not formula_ok:
                reason.append("เลือกสูตรไม่ถูกต้อง")
            if not answer_ok:
                reason.append("คำนวณตัวเลขไม่ถูกต้อง")
            st.session_state.last_result = {
                "ok": False,
                "msg": f"❌ ตอบผิด ({', '.join(reason)}) | คำตอบที่ถูกคือ {q['correct_area']:g} ตร.ซม.",
            }

        st.session_state.answered = True
        st.rerun()

    if next_btn:
        if st.session_state.current_q_num >= st.session_state.total_q or st.session_state.hearts <= 0:
            st.session_state.game_over = True
        else:
            st.session_state.current_q_num += 1
            st.session_state.question = generate_question()
            st.session_state.answered = False
            st.session_state.last_result = None
            st.session_state.hint_used = False
        st.rerun()

# คอลัมน์ที่ 3: ผลลัพธ์ เฉลยวิธีทำ และอันดับคะแนน
def render_result_panel():
    st.subheader("🎉 3. ผลลัพธ์และเฉลยวิธีทำ")
    if st.session_state.answered and st.session_state.last_result:
        res = st.session_state.last_result
        if res["ok"]:
            st.success(res["msg"])
        else:
            st.error(res["msg"])

        with st.container(border=True):
            st.markdown("**💡 ขั้นตอนวิธีทำอย่างละเอียด:**")
            for step in q["steps"]:
                st.write(step)
    else:
        st.info("เลือกสูตรและกรอกคำตอบ จากนั้นกด **ส่งคำตอบ!** เพื่อดูผลและวิธีทำอย่างละเอียด")

    if not focus_mode:
        st.markdown("---")
        st.markdown("**🏆 อันดับคะแนนสูงสุดวันนี้ (High Scores)**")
        board = list(st.session_state.leaderboard)
        board.append({"name": f"{st.session_state.player_name} (คุณ)", "score": st.session_state.score})
        board = sorted(board, key=lambda x: x["score"], reverse=True)
        for idx, row in enumerate(board[:3], 1):
            medal = ["🥇", "🥈", "🥉"][idx - 1]
            st.write(f"{medal} {idx}. **{row['name']}** — {row['score']} คะแนน")

if col3 is not None:
    with col3:
        render_result_panel()
else:
    if st.session_state.answered:
        st.divider()
        render_result_panel()
