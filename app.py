import streamlit as st
import sqlite3
import numpy as np
import cv2
from datetime import datetime
from styles import CUSTOM_CSS
import time
import os

# --- CONFIG ---
ADMIN_ID = "admin01@7150"
ADMIN_PASS = "7150ad"
FACE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# --- DB ---
def init_db():
    conn = sqlite3.connect("attendance.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students
                 (id INTEGER PRIMARY KEY, name TEXT, username TEXT UNIQUE, password TEXT, face_image BLOB)''')
    c.execute('''CREATE TABLE IF NOT EXISTS attendance
                 (date TEXT, slot TEXT, username TEXT, status TEXT,
                  UNIQUE(date, slot, username))''')
    c.execute('''CREATE TABLE IF NOT EXISTS config
                 (key TEXT PRIMARY KEY, value TEXT)''')
    c.execute("INSERT OR IGNORE INTO config (key, value) VALUES ('portal_locked', '0')")
    conn.commit()
    conn.close()

def get_db():
    return sqlite3.connect("attendance.db")

def is_portal_locked():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT value FROM config WHERE key='portal_locked'")
    res = c.fetchone()
    conn.close()
    return res[0] == '1' if res else False

def set_portal_locked(locked):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE config SET value=? WHERE key='portal_locked'", ('1' if locked else '0',))
    conn.commit()
    conn.close()

# --- FACE UTILS ---
def detect_face(image_bgr):
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    faces = FACE_CASCADE.detectMultiScale(gray, 1.1, 5, minSize=(80, 80))
    if len(faces) == 0:
        return None
    x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
    return cv2.resize(gray[y:y+h, x:x+w], (150, 150))

def compare_faces(stored_bytes, live_roi, threshold=0.75):
    stored = cv2.imdecode(np.frombuffer(stored_bytes, np.uint8), cv2.IMREAD_GRAYSCALE)
    if stored is None:
        return False, 0.0
    stored = cv2.resize(stored, (150, 150))
    h1 = cv2.calcHist([stored], [0], None, [256], [0, 256])
    h2 = cv2.calcHist([live_roi], [0], None, [256], [0, 256])
    cv2.normalize(h1, h1)
    cv2.normalize(h2, h2)
    score = cv2.compareHist(h1, h2, cv2.HISTCOMP_CORREL)
    return score >= threshold, score

# --- TIME UTILS ---
def get_active_session():
    now = datetime.now().time()
    if datetime.strptime("08:00", "%H:%M").time() <= now <= datetime.strptime("10:00", "%H:%M").time():
        return "Morning"
    if datetime.strptime("13:00", "%H:%M").time() <= now <= datetime.strptime("14:30", "%H:%M").time():
        return "Afternoon"
    return None

def get_dashboard_stats():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM students")
    total = c.fetchone()[0]
    today = datetime.now().strftime("%Y-%m-%d")
    slot = get_active_session() or "Morning"
    c.execute("SELECT COUNT(*) FROM attendance WHERE date=? AND slot=? AND status='Present'", (today, slot))
    present = c.fetchone()[0]
    conn.close()
    return total, present, total - present

# =====================================================
#  PAGE SETUP
# =====================================================
st.set_page_config(
    page_title="BioAttend | Smart Attendance System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)
init_db()
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Session State
if 'admin_auth' not in st.session_state:
    st.session_state.admin_auth = False
if 'student_auth' not in st.session_state:
    st.session_state.student_auth = False
if 'admin_page' not in st.session_state:
    st.session_state.admin_page = "Dashboard"
if 'scan_success' not in st.session_state:
    st.session_state.scan_success = False

# =====================================================
#  SIDEBAR
# =====================================================
with st.sidebar:
    st.markdown("""
    <div class="brand-header">
        <p class="brand-logo">BioAttend</p>
        <p class="brand-tagline">Biometric Authentication System</p>
    </div>
    """, unsafe_allow_html=True)

    role = st.selectbox("ACCESS LEVEL", ["Admin Control", "Student Portal"], label_visibility="collapsed")

    if role == "Admin Control" and st.session_state.admin_auth:
        st.markdown("---")
        st.markdown('<div class="sidebar-nav">', unsafe_allow_html=True)

        pages = {
            "Dashboard": "⬡",
            "Manual Override": "⬡",
            "Add Student": "⬡",
        }
        for page_name in pages:
            if st.button(f"  {page_name}", key=f"nav_{page_name}", use_container_width=True):
                st.session_state.admin_page = page_name
                st.session_state.scan_success = False

        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown("---")

        st.markdown('<div class="btn-danger">', unsafe_allow_html=True)
        if st.button("Terminate Session", use_container_width=True):
            st.session_state.admin_auth = False
            st.session_state.admin_page = "Dashboard"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    elif role == "Student Portal" and st.session_state.student_auth:
        st.markdown("---")
        st.markdown(f"""
        <div style="padding: 1rem; background: rgba(0,229,255,0.04); border-radius: 14px;
                    border: 1px solid rgba(0,229,255,0.1); margin-bottom: 1rem; text-align: center;">
            <p style="font-family: 'Share Tech Mono', monospace; font-size: 0.65rem;
                      letter-spacing: 3px; color: rgba(100,116,139,0.6); margin-bottom: 0.3rem;">
                IDENTITY CONFIRMED
            </p>
            <p style="font-family: 'Orbitron', sans-serif; font-size: 0.95rem;
                      color: #00E5FF; font-weight: 700; margin: 0;">
                {st.session_state.get("s_name", "").upper()}
            </p>
            <p style="font-family: 'Share Tech Mono', monospace; font-size: 0.7rem;
                      color: rgba(100,116,139,0.6); margin: 0.3rem 0 0 0;">
                {st.session_state.get("s_uid", "")}
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown('<div class="btn-danger">', unsafe_allow_html=True)
        if st.button("Sign Out", use_container_width=True):
            st.session_state.student_auth = False
            st.session_state.scan_success = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ================================================================
#  ADMIN CONTROL
# ================================================================
if role == "Admin Control":
    if not st.session_state.admin_auth:
        # ── Admin Login ──────────────────────────────────────────
        _, col_c, _ = st.columns([1, 1.6, 1])
        with col_c:
            # Card shell (top accent bar rendered via CSS ::before)
            st.markdown("""
            <div class="login-box">
              <div class="login-box-inner">
                <div class="login-icon-circle">🔐</div>
                <div class="login-heading">
                  <h2>MASTER AUTH</h2>
                  <p>Restricted — Authorized Personnel Only</p>
                </div>
                <div class="login-divider"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            # ── Inject login input styles directly (sibling-safe) ──
            st.markdown("""
            <style>
            .stTextInput > div > div > input {
                background: #FFFFFF !important;
                background-color: #FFFFFF !important;
                color: #000000 !important;
                -webkit-text-fill-color: #000000 !important;
                caret-color: #000000 !important;
                font-weight: 600 !important;
                font-size: 1rem !important;
                border: 1.5px solid #cbd5e1 !important;
                border-radius: 10px !important;
                padding: 0.9rem 1.1rem !important;
                opacity: 1 !important;
                color-scheme: light !important;
                box-shadow: 0 1px 4px rgba(0,0,0,0.06) !important;
            }
            .stTextInput > div > div > input:focus {
                border-color: #00F5FF !important;
                box-shadow: 0 0 0 3px rgba(0,245,255,0.2), 0 0 18px rgba(0,245,255,0.15) !important;
                background: #FFFFFF !important;
                background-color: #FFFFFF !important;
                color: #000000 !important;
                -webkit-text-fill-color: #000000 !important;
            }
            .stTextInput > div > div > input::placeholder {
                color: #9CA3AF !important;
                -webkit-text-fill-color: #9CA3AF !important;
                font-weight: 400 !important;
            }
            .stTextInput label p {
                font-family: 'Inter', sans-serif !important;
                font-size: 0.8rem !important;
                font-weight: 600 !important;
                letter-spacing: 0.5px !important;
                text-transform: none !important;
                color: rgba(148,163,184,0.9) !important;
            }
            input:-webkit-autofill,
            input:-webkit-autofill:hover,
            input:-webkit-autofill:focus {
                -webkit-box-shadow: 0 0 0px 1000px #FFFFFF inset !important;
                -webkit-text-fill-color: #000000 !important;
                background-color: #FFFFFF !important;
            }
            </style>
            """, unsafe_allow_html=True)

            aid = st.text_input("Admin ID", placeholder="Enter your Admin ID", key="admin_id_input")
            apw = st.text_input("Passkey", type="password", placeholder="Enter your passkey", key="admin_pw_input")

            st.markdown('<br>', unsafe_allow_html=True)
            st.markdown('<div class="login-btn">', unsafe_allow_html=True)
            if st.button("INITIALIZE SEQUENCE", use_container_width=True):
                if aid == ADMIN_ID and apw == ADMIN_PASS:
                    st.session_state.admin_auth = True
                    st.rerun()
                else:
                    st.error("⚠ ACCESS DENIED: Invalid credentials")
            st.markdown('</div>', unsafe_allow_html=True)

    else:
        # ── Portal Master Switch ──────────────────────────────────
        locked = is_portal_locked()

        if locked:
            badge_bg      = "rgba(225,29,72,0.08)"
            badge_border  = "#E11D48"
            badge_color   = "#E11D48"
            badge_glow    = "0 0 30px rgba(225,29,72,0.4), 0 0 70px rgba(225,29,72,0.15)"
            dot_color     = "#E11D48"
            dot_anim      = "none"
            badge_text    = "🔒 &nbsp;&nbsp; PORTAL LOCKED — ACCESS DENIED"
        else:
            badge_bg      = "rgba(0,229,255,0.06)"
            badge_border  = "#00E5FF"
            badge_color   = "#00E5FF"
            badge_glow    = "0 0 30px rgba(0,229,255,0.4), 0 0 70px rgba(0,229,255,0.15)"
            dot_color     = "#00E5FF"
            dot_anim      = "dot-pulse-cyan 1s ease-in-out infinite"
            badge_text    = "🟢 &nbsp;&nbsp; PORTAL LIVE — ACCEPTING ATTENDANCE"

        st.markdown(f"""
        <div style="text-align:center; margin: 0 auto 2rem auto; padding: 2rem 1.5rem;
                    max-width: 800px; background: rgba(10,15,25,0.6); border-radius: 24px;
                    border: 1px solid rgba(255,255,255,0.04); backdrop-filter: blur(20px);
                    position: relative; overflow: hidden;">
            <div style="position:absolute; top:0; left:50%; transform:translateX(-50%);
                        width:60%; height:1px;
                        background:linear-gradient(90deg,transparent,rgba(0,229,255,0.3),transparent);"></div>
            <p style="font-family:'Share Tech Mono',monospace; font-size:0.65rem;
                      letter-spacing:5px; color:rgba(100,116,139,0.6); text-transform:uppercase;
                      margin-bottom:1.2rem;">Student Portal Master Control</p>
            <div style="display:inline-flex; align-items:center; gap:14px; padding:1rem 2.5rem;
                        border-radius:60px; font-family:'Orbitron',sans-serif; font-weight:700;
                        font-size:0.9rem; letter-spacing:2px; text-transform:uppercase;
                        background:{badge_bg}; border:2px solid {badge_border}; color:{badge_color};
                        box-shadow:{badge_glow};">
                <span style="width:10px;height:10px;border-radius:50%;background:{dot_color};
                             box-shadow:0 0 10px {dot_color}; display:inline-block;
                             flex-shrink:0; animation:{dot_anim};"></span>
                {badge_text}
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns([3, 1])
        with col2:
            toggle_label = "🔓 Unlock Portal" if locked else "🔒 Lock Portal"
            if st.button(toggle_label, use_container_width=True):
                set_portal_locked(not locked)
                st.rerun()

        st.markdown("---")

        # ── Page Routing ─────────────────────────────────────────
        page = st.session_state.admin_page

        # ── Dashboard Page ────────────────────────────────────────
        if page == "Dashboard":
            total, present, absent = get_dashboard_stats()
            today_str = datetime.now().strftime("%A, %d %B %Y")
            session = get_active_session()

            st.markdown(f"""
            <div style="margin-bottom: 0.5rem;">
                <h2 style="font-family: 'Orbitron', sans-serif; font-size: 1rem; font-weight: 700;
                           color: #E2E8F0; letter-spacing: 3px; margin-bottom:0.2rem;">SYSTEM DASHBOARD</h2>
                <p style="font-family: 'Share Tech Mono', monospace; font-size: 0.7rem;
                          color: rgba(100,116,139,0.6); letter-spacing: 2px;">{today_str.upper()} &nbsp;|&nbsp;
                   SESSION: {'ACTIVE — ' + session.upper() if session else 'NO ACTIVE SESSION'}</p>
            </div>
            """, unsafe_allow_html=True)

            # Stat Cards
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"""
                <div class="stat-card total">
                    <div class="stat-number" style="color:#00E5FF;">{total}</div>
                    <div class="stat-label">Total Students</div>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="stat-card present">
                    <div class="stat-number" style="color:#00FF00;">{present}</div>
                    <div class="stat-label">Verified Present</div>
                </div>
                """, unsafe_allow_html=True)
            with c3:
                st.markdown(f"""
                <div class="stat-card absent">
                    <div class="stat-number" style="color:#E11D48;">{absent}</div>
                    <div class="stat-label">Absent / Pending</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Alerts
            st.markdown("""
            <p class="section-title">System Alerts</p>
            """, unsafe_allow_html=True)

            if absent > 0:
                st.markdown(f"""
                <div class="alert-card danger">
                    <div class="alert-title">
                        <span class="live-dot red"></span>
                        ATTENTION — {today_str}: Absentees Detected
                    </div>
                    <div class="alert-body">
                        <strong style="color:#E11D48;">{absent} student{"s" if absent != 1 else ""}</strong>
                        {"have" if absent != 1 else "has"} not verified their biometric identity for the
                        <strong style="color:#E2E8F0;">{session or "current"}</strong> session.
                        Manual override available in the Override panel.
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="alert-card success">
                    <div class="alert-title">
                        <span class="live-dot green"></span>
                        ALL CLEAR — {today_str}
                    </div>
                    <div class="alert-body">
                        All <strong style="color:#00FF00;">{total}</strong> registered students have
                        successfully verified their biometric identity. System nominal.
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Absent students list
            if absent > 0:
                conn = get_db()
                today_date = datetime.now().strftime("%Y-%m-%d")
                slot = get_active_session() or "Morning"
                present_users = [r[0] for r in conn.execute(
                    "SELECT username FROM attendance WHERE date=? AND slot=? AND status='Present'",
                    (today_date, slot)).fetchall()]
                absent_students = conn.execute(
                    "SELECT name, username FROM students ORDER BY name").fetchall()
                absent_students = [(n, u) for n, u in absent_students if u not in present_users]
                conn.close()

                st.markdown('<p class="section-title">Absent Students</p>', unsafe_allow_html=True)
                for n, u in absent_students:
                    initials = "".join(w[0].upper() for w in n.split()[:2])
                    st.markdown(f"""
                    <div class="student-row">
                        <div class="student-avatar">{initials}</div>
                        <div class="student-name">{n}</div>
                        <div class="student-id">{u}</div>
                        <div style="font-family:'Share Tech Mono',monospace; font-size:0.7rem;
                                    color:#E11D48; letter-spacing:1px;">ABSENT</div>
                    </div>
                    """, unsafe_allow_html=True)

        # ── Manual Override Page ──────────────────────────────────
        elif page == "Manual Override":
            st.markdown("""
            <h2 style="font-family:'Orbitron',sans-serif; font-size:1rem; font-weight:700;
                       color:#E2E8F0; letter-spacing:3px; margin-bottom:0.5rem;">MANUAL OVERRIDE</h2>
            <p style="font-family:'Share Tech Mono',monospace; font-size:0.7rem;
                      color:rgba(100,116,139,0.6); letter-spacing:2px; margin-bottom:1.5rem;">
              ADMIN-AUTHORIZED ATTENDANCE CORRECTION
            </p>
            """, unsafe_allow_html=True)

            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<p class="section-title">Registered Students</p>', unsafe_allow_html=True)

            conn = get_db()
            students = conn.execute("SELECT name, username FROM students ORDER BY name").fetchall()

            # Check which students are already present
            today_date = datetime.now().strftime("%Y-%m-%d")
            slot = get_active_session() or "Morning"
            present_set = set(r[0] for r in conn.execute(
                "SELECT username FROM attendance WHERE date=? AND slot=? AND status='Present'",
                (today_date, slot)).fetchall())
            conn.close()

            if not students:
                st.markdown("""
                <div style="text-align:center; padding: 2rem; color:rgba(100,116,139,0.5);">
                    <p style="font-family:'Share Tech Mono',monospace; font-size:0.8rem; letter-spacing:2px;">
                        NO STUDENTS REGISTERED IN DATABASE
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                for idx, (n, u) in enumerate(students):
                    initials = "".join(w[0].upper() for w in n.split()[:2])
                    is_present = u in present_set
                    col_a, col_b = st.columns([6, 1])
                    with col_a:
                        st.markdown(f"""
                        <div class="student-row" style="margin-bottom: 0;">
                            <div class="student-avatar">{initials}</div>
                            <div class="student-name">{n}</div>
                            <div class="student-id">{u}</div>
                            <div style="font-family:'Share Tech Mono',monospace; font-size:0.7rem;
                                        letter-spacing:1px;
                                        color:{'#00FF00' if is_present else '#E11D48'};">
                                {'PRESENT' if is_present else 'ABSENT'}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col_b:
                        if not is_present:
                            if st.button("Mark Present", key=f"ov_{u}", use_container_width=True):
                                conn = get_db()
                                conn.execute(
                                    "INSERT OR REPLACE INTO attendance VALUES (?,?,?,?)",
                                    (today_date, slot, u, "Present"))
                                conn.commit()
                                conn.close()
                                st.success(f"✓ {n} marked Present")
                                st.rerun()
                        else:
                            st.markdown("""
                            <div style="display:flex; align-items:center; justify-content:center;
                                        height:100%; padding: 0.4rem;">
                            <span style="color:#00FF00; font-size:1.2rem;">✓</span>
                            </div>
                            """, unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

        # ── Add Student Page ──────────────────────────────────────
        elif page == "Add Student":
            st.markdown("""
            <h2 style="font-family:'Orbitron',sans-serif; font-size:1rem; font-weight:700;
                       color:#E2E8F0; letter-spacing:3px; margin-bottom:0.5rem;">ENROLL NEW STUDENT</h2>
            <p style="font-family:'Share Tech Mono',monospace; font-size:0.7rem;
                      color:rgba(100,116,139,0.6); letter-spacing:2px; margin-bottom:1.5rem;">
              BIOMETRIC DATABASE REGISTRATION
            </p>
            """, unsafe_allow_html=True)

            col_form, col_guide = st.columns([3, 2])
            with col_form:
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown('<p class="section-title">Student Information</p>', unsafe_allow_html=True)

                name = st.text_input("FULL NAME", placeholder="e.g. Arun Kumar")
                uid = st.text_input("STUDENT ID", placeholder="e.g. CS2024001")
                pwd = st.text_input("ACCESS PASSKEY", type="password", placeholder="Create a passkey")

                st.markdown('<p class="section-title" style="margin-top:1rem;">Biometric Data Upload</p>',
                           unsafe_allow_html=True)
                st.markdown("""
                <div class="upload-zone">
                    <div class="upload-icon">🧬</div>
                    <div class="upload-text-main">Drop Photo Here or Click to Browse</div>
                    <div class="upload-text-sub">Clear, front-facing photo — JPG / PNG — Max 5MB</div>
                </div>
                """, unsafe_allow_html=True)

                up = st.file_uploader("Upload Face Photo",
                                     type=['jpg', 'png', 'jpeg'],
                                     label_visibility="collapsed")

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
                if st.button("REGISTER STUDENT", use_container_width=True):
                    if name and uid and pwd and up:
                        img_bytes = np.frombuffer(up.read(), np.uint8)
                        img = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)
                        face = detect_face(img)
                        if face is not None:
                            _, enc = cv2.imencode('.png', face)
                            conn = get_db()
                            try:
                                conn.execute(
                                    "INSERT INTO students (name, username, password, face_image) VALUES (?,?,?,?)",
                                    (name, uid, pwd, enc.tobytes()))
                                conn.commit()
                                st.success(f"✅ Student **{name}** registered successfully")
                            except sqlite3.IntegrityError:
                                st.error("⚠ Student ID already exists in the database")
                            finally:
                                conn.close()
                        else:
                            st.error("⚠ No face detected in the uploaded image. Please use a clear, front-facing photo.")
                    else:
                        st.error("⚠ Please complete all fields and upload a photo")
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            with col_guide:
                st.markdown("""
                <div class="glass-card">
                    <p class="section-title">Upload Guidelines</p>
                    <div style="display:flex; flex-direction:column; gap:1rem;">
                        <div style="display:flex; gap:12px; align-items:flex-start;">
                            <span style="color:#00E5FF; font-size:1.2rem;">◈</span>
                            <div>
                                <div style="font-weight:600; color:#E2E8F0; margin-bottom:2px;">Clear Face</div>
                                <div style="font-size:0.8rem; color:rgba(100,116,139,0.7);">
                                    Use a well-lit, front-facing photo with no obstructions.</div>
                            </div>
                        </div>
                        <div style="display:flex; gap:12px; align-items:flex-start;">
                            <span style="color:#00E5FF; font-size:1.2rem;">◈</span>
                            <div>
                                <div style="font-weight:600; color:#E2E8F0; margin-bottom:2px;">No Accessories</div>
                                <div style="font-size:0.8rem; color:rgba(100,116,139,0.7);">
                                    Remove sunglasses, hats or masks for best encoding accuracy.</div>
                            </div>
                        </div>
                        <div style="display:flex; gap:12px; align-items:flex-start;">
                            <span style="color:#00E5FF; font-size:1.2rem;">◈</span>
                            <div>
                                <div style="font-weight:600; color:#E2E8F0; margin-bottom:2px;">File Format</div>
                                <div style="font-size:0.8rem; color:rgba(100,116,139,0.7);">
                                    Accepted: JPG, JPEG, PNG. Max 5MB per upload.</div>
                            </div>
                        </div>
                        <div style="display:flex; gap:12px; align-items:flex-start;">
                            <span style="color:#00E5FF; font-size:1.2rem;">◈</span>
                            <div>
                                <div style="font-weight:600; color:#E2E8F0; margin-bottom:2px;">Single Person</div>
                                <div style="font-size:0.8rem; color:rgba(100,116,139,0.7);">
                                    Only one person should appear prominently in the frame.</div>
                            </div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Show registered students
                conn = get_db()
                all_students = conn.execute(
                    "SELECT name, username FROM students ORDER BY name").fetchall()
                conn.close()

                if all_students:
                    st.markdown(f"""
                    <div class="glass-card">
                        <p class="section-title">Registered ({len(all_students)})</p>
                    """, unsafe_allow_html=True)
                    for n, u in all_students:
                        initials = "".join(w[0].upper() for w in n.split()[:2])
                        st.markdown(f"""
                        <div class="student-row">
                            <div class="student-avatar" style="width:30px;height:30px;font-size:0.7rem;">{initials}</div>
                            <div class="student-name" style="font-size:0.85rem;">{n}</div>
                            <div class="student-id" style="font-size:0.75rem;">{u}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)

# ================================================================
#  STUDENT PORTAL
# ================================================================
elif role == "Student Portal":

    # ── State A: Portal Locked ────────────────────────────────────
    if is_portal_locked():
        st.markdown("""
        <div style="display:flex; justify-content:center; align-items:center;
                    min-height:75vh; padding:2rem;">
            <div style="text-align:center; max-width:560px; width:100%;
                        padding:5rem 3rem;
                        background: rgba(225,29,72,0.05);
                        border: 2px solid rgba(225,29,72,0.25);
                        border-radius:32px;
                        backdrop-filter:blur(30px);
                        box-shadow: 0 0 80px rgba(225,29,72,0.12), 0 40px 80px rgba(0,0,0,0.5);
                        position:relative; overflow:hidden;">
                <div style="position:absolute;top:0;left:0;right:0;height:1px;
                            background:linear-gradient(90deg,transparent,rgba(225,29,72,0.5),transparent);"></div>
                <div style="font-size:5rem; line-height:1; margin-bottom:1.5rem;
                            filter:drop-shadow(0 0 20px rgba(225,29,72,0.6));">🔒</div>
                <p style="font-family:'Orbitron',sans-serif; font-size:1.1rem; font-weight:800;
                           color:#E11D48; letter-spacing:1px; text-transform:uppercase;
                           margin-bottom:1rem; text-shadow:0 0 20px rgba(225,29,72,0.4);">
                    Attendance Portal Locked
                </p>
                <p style="font-size:0.95rem; color:rgba(148,163,184,0.7); line-height:1.7;">
                    The Attendance Portal is currently locked by Administration.<br>
                    Please check back later or contact your faculty.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── State B: Portal Live ──────────────────────────────────────
    else:
        # ── Login Screen ──────────────────────────────────────────
        if not st.session_state.student_auth:
            _, col_c, _ = st.columns([1, 1.6, 1])
            with col_c:
                # Card shell
                st.markdown("""
                <div class="login-box">
                  <div class="login-box-inner">
                    <div class="login-icon-circle">🔬</div>
                    <div class="login-heading">
                      <h2>STUDENT LOGIN</h2>
                      <p>Biometric Attendance Portal</p>
                    </div>
                    <div class="login-divider"></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                # ── Inject login input styles (same as admin) ──
                st.markdown("""
                <style>
                .stTextInput > div > div > input {
                    background: #FFFFFF !important;
                    background-color: #FFFFFF !important;
                    color: #000000 !important;
                    -webkit-text-fill-color: #000000 !important;
                    caret-color: #000000 !important;
                    font-weight: 600 !important;
                    font-size: 1rem !important;
                    border: 1.5px solid #cbd5e1 !important;
                    border-radius: 10px !important;
                    padding: 0.9rem 1.1rem !important;
                    opacity: 1 !important;
                    color-scheme: light !important;
                    box-shadow: 0 1px 4px rgba(0,0,0,0.06) !important;
                }
                .stTextInput > div > div > input:focus {
                    border-color: #00F5FF !important;
                    box-shadow: 0 0 0 3px rgba(0,245,255,0.2), 0 0 18px rgba(0,245,255,0.15) !important;
                    background: #FFFFFF !important;
                    background-color: #FFFFFF !important;
                    color: #000000 !important;
                    -webkit-text-fill-color: #000000 !important;
                }
                .stTextInput > div > div > input::placeholder {
                    color: #9CA3AF !important;
                    -webkit-text-fill-color: #9CA3AF !important;
                    font-weight: 400 !important;
                }
                .stTextInput label p {
                    font-family: 'Inter', sans-serif !important;
                    font-size: 0.8rem !important;
                    font-weight: 600 !important;
                    letter-spacing: 0.5px !important;
                    text-transform: none !important;
                    color: rgba(148,163,184,0.9) !important;
                }
                input:-webkit-autofill,
                input:-webkit-autofill:hover,
                input:-webkit-autofill:focus {
                    -webkit-box-shadow: 0 0 0px 1000px #FFFFFF inset !important;
                    -webkit-text-fill-color: #000000 !important;
                    background-color: #FFFFFF !important;
                }
                </style>
                """, unsafe_allow_html=True)

                s_uid = st.text_input("Student ID", placeholder="Enter your Student ID", key="stu_id_input")
                s_pwd = st.text_input("Passkey", type="password", placeholder="Enter your passkey", key="stu_pw_input")

                st.markdown('<br>', unsafe_allow_html=True)
                st.markdown('<div class="login-btn">', unsafe_allow_html=True)
                if st.button("ACCESS PORTAL", use_container_width=True):
                    conn = get_db()
                    u = conn.execute(
                        "SELECT * FROM students WHERE username=? AND password=?",
                        (s_uid, s_pwd)).fetchone()
                    conn.close()
                    if u:
                        st.session_state.student_auth = True
                        st.session_state.s_uid = s_uid
                        st.session_state.s_name = u[1]
                        st.session_state.s_face = u[4]
                        st.session_state.scan_success = False
                        st.rerun()
                    else:
                        st.error("⚠ Invalid credentials. Please verify your Student ID and Passkey.")
                st.markdown('</div>', unsafe_allow_html=True)


        # ── Biometric Scanner Authenticated ───────────────────────
        else:
            today_str = datetime.now().strftime("%A, %d %B %Y")
            slot = get_active_session()

            # Welcome header
            st.markdown(f"""
            <div style="text-align:center; margin-bottom: 2rem;">
                <p style="font-family:'Share Tech Mono',monospace; font-size:0.65rem;
                          letter-spacing:5px; color:rgba(100,116,139,0.6); margin-bottom:0.5rem;">
                    {today_str.upper()}
                </p>
                <h2 style="font-family:'Orbitron',sans-serif; font-size:1.4rem; font-weight:800;
                           color:#E2E8F0; letter-spacing:2px; margin:0;">
                    WELCOME, <span style="color:#00E5FF;">{st.session_state.s_name.upper()}</span>
                </h2>
                <p style="font-family:'Share Tech Mono',monospace; font-size:0.7rem;
                          color:rgba(0,255,0,0.6); letter-spacing:3px; margin-top:0.5rem;">
                    SESSION: {'ACTIVE — ' + slot.upper() if slot else 'NO ACTIVE SESSION — PREVIEW MODE'}
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.session_state.scan_success:
                # ── Success State ───────────────────────────────
                st.markdown(f"""
                <div class="success-screen">
                    <div class="success-check">✅</div>
                    <p class="success-title">IDENTITY VERIFIED</p>
                    <p class="success-info">MARKED PRESENT — {today_str.upper()}</p>
                    <p style="font-family:'Share Tech Mono',monospace; font-size:0.75rem;
                               color:rgba(0,229,255,0.7); margin-top:0.5rem; letter-spacing:2px;">
                        {st.session_state.s_uid.upper()} &nbsp;·&nbsp;
                        SESSION: {(slot or 'OVERRIDE').upper()}
                    </p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("SCAN AGAIN", use_container_width=True):
                    st.session_state.scan_success = False
                    st.rerun()

            else:
                # ── Active Scanner ──────────────────────────────
                st.markdown("""
                <div class="scanner-section">
                    <p class="scanner-label">⬡ &nbsp; Biometric Identity Verification &nbsp; ⬡</p>
                </div>
                """, unsafe_allow_html=True)

                # Build scanner UI
                st.markdown("""
                <div class="scanner-container" style="margin: 0 auto 1.5rem auto;">
                    <!-- Spinning bio rings -->
                    <div class="bio-ring bio-ring-1" style="position:absolute;width:370px;height:370px;
                         top:50%;left:50%;margin-left:-185px;margin-top:-185px;border-radius:50%;
                         border:1px solid transparent;border-top-color:rgba(0,255,0,0.3);
                         border-bottom-color:rgba(0,255,0,0.3);
                         animation:spin-cw 12s linear infinite;"></div>
                    <div class="bio-ring bio-ring-2" style="position:absolute;width:340px;height:340px;
                         top:50%;left:50%;margin-left:-170px;margin-top:-170px;border-radius:50%;
                         border:2px solid transparent;border-left-color:rgba(0,229,255,0.25);
                         border-right-color:rgba(0,229,255,0.25);
                         animation:spin-ccw 8s linear infinite;"></div>
                    <!-- HUD corners -->
                    <div class="hud-corner hud-tl"></div>
                    <div class="hud-corner hud-tr"></div>
                    <div class="hud-corner hud-bl"></div>
                    <div class="hud-corner hud-br"></div>
                    <!-- Camera window with inner laser overlays -->
                    <div class="cam-window" style="position:relative;z-index:2;">
                        <div class="laser-line"></div>
                        <div class="crosshair ch-tl"></div>
                        <div class="crosshair ch-tr"></div>
                        <div class="crosshair ch-bl"></div>
                        <div class="crosshair ch-br"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Camera input (centered)
                col_l, col_cam, col_r = st.columns([1, 2, 1])
                with col_cam:
                    cam = st.camera_input("Position your face in the frame", label_visibility="visible")

                st.markdown("""
                <p class="scanner-status">● SCANNING — ALIGN YOUR FACE WITH THE FRAME</p>
                """, unsafe_allow_html=True)

                if cam:
                    img = cv2.imdecode(np.frombuffer(cam.getvalue(), np.uint8), cv2.IMREAD_COLOR)
                    face = detect_face(img)

                    if face is not None:
                        matched, score = compare_faces(st.session_state.s_face, face)
                        if matched:
                            # Write attendance
                            conn = get_db()
                            today_date = datetime.now().strftime("%Y-%m-%d")
                            active_slot = get_active_session() or "Morning"
                            conn.execute(
                                "INSERT OR REPLACE INTO attendance VALUES (?,?,?,?)",
                                (today_date, active_slot, st.session_state.s_uid, "Present"))
                            conn.commit()
                            conn.close()
                            st.session_state.scan_success = True
                            st.rerun()
                        else:
                            st.error(f"⚠ Identity mismatch — match confidence: {score:.0%}. Please try again.")
                    else:
                        st.error("⚠ No face detected. Ensure your face is visible and well-lit.")