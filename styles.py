"""Professional Biometric Security CSS theme for Smart Attendance System."""

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');

/* =========================================================
   CINEMATIC DEEP SPACE BACKGROUND
   ========================================================= */
.stApp {
    background: #0A0A0F;
    background-image:
        radial-gradient(ellipse at 15% 50%, rgba(0, 229, 255, 0.04) 0%, transparent 60%),
        radial-gradient(ellipse at 85% 20%, rgba(0, 255, 0, 0.03) 0%, transparent 50%),
        radial-gradient(ellipse at 50% 90%, rgba(57, 11, 117, 0.08) 0%, transparent 60%);
    min-height: 100vh;
    overflow-x: hidden;
}

/* Star Field */
.star-container {
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    z-index: 0;
    overflow: hidden;
    pointer-events: none;
}

@keyframes drift {
    from { transform: translateY(100vh) translateX(0px); opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 1; }
    to { transform: translateY(-20px) translateX(20px); opacity: 0; }
}

@keyframes twinkle {
    0%, 100% { opacity: 0.3; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.5); }
}

.star {
    position: absolute;
    background: white;
    border-radius: 50%;
    animation: drift linear infinite;
}

.star-twinkle {
    position: absolute;
    background: white;
    border-radius: 50%;
    animation: twinkle ease-in-out infinite;
}

/* =========================================================
   GLOBAL OVERRIDES
   ========================================================= */
*, *::before, *::after { box-sizing: border-box; }

body, .stApp { font-family: 'Inter', sans-serif; }

h1, h2, h3 {
    font-family: 'Inter', sans-serif;
    color: #E2E8F0;
    letter-spacing: -0.5px;
}

.main .block-container {
    padding: 1.5rem 2.5rem;
    max-width: 1400px;
    position: relative;
    z-index: 1;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* =========================================================
   SIDEBAR
   ========================================================= */
[data-testid="stSidebar"] {
    background: rgba(8, 8, 16, 0.95) !important;
    border-right: 1px solid rgba(0, 229, 255, 0.08) !important;
    backdrop-filter: blur(20px);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

/* =========================================================
   BRAND IDENTITY
   ========================================================= */
.brand-header {
    text-align: center;
    padding: 1rem 0 1.5rem 0;
    border-bottom: 1px solid rgba(0, 229, 255, 0.08);
    margin-bottom: 1rem;
}

.brand-logo {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.4rem;
    font-weight: 900;
    letter-spacing: 4px;
    background: linear-gradient(135deg, #00E5FF 0%, #00FF00 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    text-transform: uppercase;
}

.brand-tagline {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.55rem;
    color: rgba(100, 116, 139, 0.8);
    letter-spacing: 5px;
    text-transform: uppercase;
    margin-top: 0.3rem;
}

/* =========================================================
   MASTER PORTAL SWITCH (TOP CENTER)
   ========================================================= */
.portal-switch-wrapper {
    text-align: center;
    margin: 0 auto 2.5rem auto;
    padding: 2rem 1.5rem;
    max-width: 700px;
    background: rgba(10, 15, 25, 0.6);
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.04);
    backdrop-filter: blur(20px);
    position: relative;
    overflow: hidden;
}

.portal-switch-wrapper::before {
    content: '';
    position: absolute;
    top: 0; left: 50%;
    transform: translateX(-50%);
    width: 60%; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0, 229, 255, 0.4), transparent);
}

.portal-switch-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.65rem;
    letter-spacing: 5px;
    color: rgba(100, 116, 139, 0.7);
    text-transform: uppercase;
    margin-bottom: 1rem;
}

@keyframes glow-pulse-cyan {
    0%, 100% { box-shadow: 0 0 20px rgba(0, 229, 255, 0.25), inset 0 0 20px rgba(0, 229, 255, 0.05); }
    50% { box-shadow: 0 0 50px rgba(0, 229, 255, 0.5), 0 0 100px rgba(0, 229, 255, 0.2), inset 0 0 30px rgba(0, 229, 255, 0.08); }
}

@keyframes glow-pulse-red {
    0%, 100% { box-shadow: 0 0 20px rgba(225, 29, 72, 0.25), inset 0 0 20px rgba(225, 29, 72, 0.05); }
    50% { box-shadow: 0 0 50px rgba(225, 29, 72, 0.5), 0 0 100px rgba(225, 29, 72, 0.2), inset 0 0 30px rgba(225, 29, 72, 0.08); }
}

.portal-badge {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 1rem 2.5rem;
    border-radius: 60px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    cursor: default;
}

.portal-badge.live {
    background: rgba(0, 229, 255, 0.08);
    border: 2px solid #00E5FF;
    color: #00E5FF;
    animation: glow-pulse-cyan 2.5s ease-in-out infinite;
}

.portal-badge.locked {
    background: rgba(225, 29, 72, 0.08);
    border: 2px solid #E11D48;
    color: #E11D48;
    animation: glow-pulse-red 2.5s ease-in-out infinite;
}

.status-dot {
    width: 10px; height: 10px;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

.status-dot.live {
    background: #00E5FF;
    box-shadow: 0 0 10px #00E5FF;
    animation: dot-pulse-cyan 1s ease-in-out infinite;
}

.status-dot.locked {
    background: #E11D48;
    box-shadow: 0 0 10px #E11D48;
}

@keyframes dot-pulse-cyan {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.5); opacity: 0.7; }
}

/* =========================================================
   STAT CARDS
   ========================================================= */
.stat-card {
    background: rgba(12, 18, 35, 0.7);
    border-radius: 20px;
    padding: 1.8rem 1.5rem;
    border: 1px solid rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    text-align: center;
    transition: transform 0.3s ease, border-color 0.3s ease;
    margin-bottom: 1rem;
}

.stat-card:hover {
    transform: translateY(-4px);
}

.stat-card.total { border-top: 3px solid rgba(0, 229, 255, 0.5); }
.stat-card.present { border-top: 3px solid rgba(0, 255, 0, 0.5); }
.stat-card.absent { border-top: 3px solid rgba(225, 29, 72, 0.5); }

.stat-number {
    font-family: 'Orbitron', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 0.5rem;
}

.stat-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 3px;
    color: rgba(100, 116, 139, 0.8);
    text-transform: uppercase;
}

/* =========================================================
   ALERT CARDS
   ========================================================= */
.alert-card {
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    border: 1px solid;
    backdrop-filter: blur(20px);
    position: relative;
    overflow: hidden;
}

.alert-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, currentColor, transparent);
    opacity: 0.4;
}

.alert-card.danger {
    background: rgba(225, 29, 72, 0.05);
    border-color: rgba(225, 29, 72, 0.25);
    color: #E11D48;
}

.alert-card.success {
    background: rgba(0, 255, 0, 0.04);
    border-color: rgba(0, 255, 0, 0.2);
    color: #00FF00;
}

.alert-title {
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 0.6rem;
}

.alert-body {
    font-size: 0.9rem;
    color: rgba(226, 232, 240, 0.7);
    line-height: 1.6;
}

.live-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    display: inline-block;
    animation: dot-blink 1s ease-in-out infinite;
    flex-shrink: 0;
}

.live-dot.red { background: #E11D48; box-shadow: 0 0 8px #E11D48; }
.live-dot.green { background: #00FF00; box-shadow: 0 0 8px #00FF00; }

@keyframes dot-blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
}

/* =========================================================
   GLASS CARDS (General)
   ========================================================= */
.glass-card {
    background: rgba(10, 15, 30, 0.65);
    backdrop-filter: blur(25px);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 24px;
    padding: 2rem;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.5);
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}

.glass-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0, 229, 255, 0.2), transparent);
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.8rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: rgba(0, 229, 255, 0.8);
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 10px;
}

.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(0, 229, 255, 0.2), transparent);
}

/* =========================================================
   DATA TABLE (Students List)
   ========================================================= */
.data-table {
    width: 100%;
    border-collapse: collapse;
}

.data-table-header {
    display: grid;
    grid-template-columns: 40px 1fr 1fr 120px;
    gap: 1rem;
    padding: 0.8rem 1.2rem;
    border-bottom: 1px solid rgba(0, 229, 255, 0.1);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: rgba(0, 229, 255, 0.5);
    margin-bottom: 0.5rem;
}

.student-row {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 0.9rem 1.2rem;
    border-radius: 12px;
    margin-bottom: 0.4rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid transparent;
    transition: all 0.2s ease;
}

.student-row:hover {
    background: rgba(0, 229, 255, 0.04);
    border-color: rgba(0, 229, 255, 0.1);
}

.student-avatar {
    width: 36px; height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, rgba(0, 229, 255, 0.2), rgba(0, 255, 0, 0.2));
    border: 1px solid rgba(0, 229, 255, 0.3);
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
    font-weight: 600;
    color: #00E5FF;
    flex-shrink: 0;
    font-family: 'Inter', sans-serif;
}

.student-name {
    font-weight: 600;
    color: #E2E8F0;
    font-size: 0.95rem;
    flex: 1;
}

.student-id {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    color: rgba(100, 116, 139, 0.8);
    flex: 1;
}

/* =========================================================
   UPLOAD ZONE
   ========================================================= */
.upload-zone {
    border: 2px dashed rgba(0, 229, 255, 0.25);
    border-radius: 20px;
    padding: 3rem 2rem;
    text-align: center;
    background: rgba(0, 229, 255, 0.02);
    cursor: pointer;
    transition: all 0.3s ease;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}

.upload-zone::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at 50% 50%, rgba(0, 229, 255, 0.04), transparent 70%);
    opacity: 0;
    transition: opacity 0.3s;
}

.upload-zone:hover {
    border-color: rgba(0, 229, 255, 0.5);
    background: rgba(0, 229, 255, 0.04);
}

.upload-zone:hover::before { opacity: 1; }

.upload-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    filter: drop-shadow(0 0 12px rgba(0, 229, 255, 0.5));
}

.upload-text-main {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.8rem;
    letter-spacing: 2px;
    color: #00E5FF;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

.upload-text-sub {
    font-size: 0.8rem;
    color: rgba(100, 116, 139, 0.7);
}

/* =========================================================
   LOGIN SCREEN
   ========================================================= */
.login-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 80vh;
    padding: 2rem;
}

.login-card {
    width: 100%;
    max-width: 480px;
    background: rgba(10, 15, 30, 0.8);
    backdrop-filter: blur(30px);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 28px;
    padding: 3rem 2.5rem;
    box-shadow: 0 40px 80px rgba(0, 0, 0, 0.6);
    position: relative;
    overflow: hidden;
}

.login-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00E5FF 30%, #00FF00 70%, transparent);
    opacity: 0.6;
}

.login-logo-container {
    text-align: center;
    margin-bottom: 2rem;
}

.login-logo-icon {
    width: 64px; height: 64px;
    margin: 0 auto 1rem auto;
    border-radius: 50%;
    background: rgba(0, 229, 255, 0.08);
    border: 1px solid rgba(0, 229, 255, 0.2);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.8rem;
    box-shadow: 0 0 30px rgba(0, 229, 255, 0.15);
}

.login-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.3rem;
    font-weight: 800;
    color: #E2E8F0;
    letter-spacing: 3px;
    margin-bottom: 0.3rem;
}

.login-subtitle {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.65rem;
    color: rgba(100, 116, 139, 0.7);
    letter-spacing: 4px;
    text-transform: uppercase;
}

/* =========================================================
   STUDENT PORTAL — LOCKED STATE
   ========================================================= */
.locked-portal-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 75vh;
    padding: 2rem;
}

.locked-card {
    text-align: center;
    max-width: 560px;
    width: 100%;
    padding: 4rem 3rem;
    background: rgba(225, 29, 72, 0.04);
    border: 2px solid rgba(225, 29, 72, 0.2);
    border-radius: 32px;
    backdrop-filter: blur(30px);
    box-shadow: 0 0 80px rgba(225, 29, 72, 0.1), 0 40px 80px rgba(0, 0, 0, 0.5);
    position: relative;
    overflow: hidden;
}

.locked-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(225, 29, 72, 0.4), transparent);
}

@keyframes lock-pulse {
    0%, 100% { text-shadow: 0 0 20px rgba(225, 29, 72, 0.4), 0 0 40px rgba(225, 29, 72, 0.2); }
    50% { text-shadow: 0 0 40px rgba(225, 29, 72, 0.7), 0 0 80px rgba(225, 29, 72, 0.4), 0 0 120px rgba(225, 29, 72, 0.1); }
}

.lock-icon-big {
    font-size: 5rem;
    color: #E11D48;
    animation: lock-pulse 2.5s ease-in-out infinite;
    margin-bottom: 1.5rem;
    display: block;
    line-height: 1;
}

.locked-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.1rem;
    font-weight: 800;
    color: #E11D48;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.locked-subtitle {
    font-size: 0.9rem;
    color: rgba(100, 116, 139, 0.7);
    line-height: 1.6;
}

/* =========================================================
   FACE SCANNER (STUDENT BIOMETRIC UI)
   ========================================================= */
.scanner-section {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 1.5rem;
    padding: 2rem 0;
}

.scanner-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 5px;
    color: rgba(0, 229, 255, 0.6);
    text-transform: uppercase;
    text-align: center;
    margin-bottom: 0.5rem;
}

.scanner-container {
    position: relative;
    width: 380px;
    height: 380px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto;
}

/* Outer spinning rings */
@keyframes spin-cw { to { transform: rotate(360deg); } }
@keyframes spin-ccw { to { transform: rotate(-360deg); } }

.bio-ring {
    position: absolute;
    border-radius: 50%;
    border-style: solid;
    top: 50%; left: 50%;
    transform-origin: center;
}

.bio-ring-1 {
    width: 370px; height: 370px;
    margin-left: -185px; margin-top: -185px;
    border-width: 1px;
    border-color: rgba(0, 255, 0, 0.25) transparent rgba(0, 255, 0, 0.25) transparent;
    animation: spin-cw 12s linear infinite;
}

.bio-ring-2 {
    width: 340px; height: 340px;
    margin-left: -170px; margin-top: -170px;
    border-width: 2px;
    border-color: transparent rgba(0, 229, 255, 0.2) transparent rgba(0, 229, 255, 0.2);
    animation: spin-ccw 8s linear infinite;
}

.bio-ring-3 {
    width: 310px; height: 310px;
    margin-left: -155px; margin-top: -155px;
    border-width: 1px;
    border-color: rgba(0, 255, 0, 0.4) transparent transparent transparent;
    animation: spin-cw 6s linear infinite;
}

/* Corner tick marks */
.bio-ring-ticks {
    position: absolute;
    width: 356px; height: 356px;
    margin-left: -178px; margin-top: -178px;
    top: 50%; left: 50%;
    border-radius: 50%;
}

/* Camera window */
.cam-window {
    width: 260px;
    height: 260px;
    border-radius: 20px;
    overflow: hidden;
    border: 3px solid rgba(0, 255, 0, 0.6);
    box-shadow:
        0 0 0 1px rgba(0, 255, 0, 0.1),
        0 0 30px rgba(0, 255, 0, 0.3),
        0 0 60px rgba(0, 255, 0, 0.1),
        inset 0 0 20px rgba(0, 255, 0, 0.05);
    position: relative;
    z-index: 2;
    background: #000;
}

/* Laser scanning line */
@keyframes laser-scan {
    0% { top: 0%; opacity: 0; }
    5% { opacity: 1; }
    95% { opacity: 1; }
    100% { top: 100%; opacity: 0; }
}

.laser-line {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, transparent, #00FF00 20%, #00FF00 80%, transparent);
    box-shadow: 0 0 12px #00FF00, 0 0 25px rgba(0, 255, 0, 0.6), 0 -3px 15px rgba(0, 255, 0, 0.3);
    z-index: 10;
    animation: laser-scan 2.5s cubic-bezier(0.45, 0, 0.55, 1) infinite;
}

/* Corner crosshairs */
.crosshair {
    position: absolute;
    width: 20px;
    height: 20px;
    border-color: #00FF00;
    border-style: solid;
    z-index: 11;
    filter: drop-shadow(0 0 4px rgba(0, 255, 0, 0.8));
}
.ch-tl { top: 8px; left: 8px; border-width: 2px 0 0 2px; }
.ch-tr { top: 8px; right: 8px; border-width: 2px 2px 0 0; }
.ch-bl { bottom: 8px; left: 8px; border-width: 0 0 2px 2px; }
.ch-br { bottom: 8px; right: 8px; border-width: 0 2px 2px 0; }

/* HUD Corners (outside box) */
.hud-corner {
    position: absolute;
    width: 22px;
    height: 22px;
    z-index: 3;
}
.hud-tl { top: 55px; left: 55px; border-top: 2px solid rgba(0, 229, 255, 0.7); border-left: 2px solid rgba(0, 229, 255, 0.7); }
.hud-tr { top: 55px; right: 55px; border-top: 2px solid rgba(0, 229, 255, 0.7); border-right: 2px solid rgba(0, 229, 255, 0.7); }
.hud-bl { bottom: 55px; left: 55px; border-bottom: 2px solid rgba(0, 229, 255, 0.7); border-left: 2px solid rgba(0, 229, 255, 0.7); }
.hud-br { bottom: 55px; right: 55px; border-bottom: 2px solid rgba(0, 229, 255, 0.7); border-right: 2px solid rgba(0, 229, 255, 0.7); }

/* Scanner status text */
.scanner-status {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: rgba(0, 255, 0, 0.7);
    letter-spacing: 3px;
    text-align: center;
    animation: dot-blink 1.5s ease-in-out infinite;
}

/* Success Overlay */
@keyframes success-pop {
    0% { transform: scale(0.8); opacity: 0; }
    60% { transform: scale(1.05); }
    100% { transform: scale(1); opacity: 1; }
}

.success-screen {
    text-align: center;
    padding: 3rem 2rem;
    background: rgba(0, 255, 0, 0.04);
    border: 1px solid rgba(0, 255, 0, 0.2);
    border-radius: 24px;
    animation: success-pop 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    max-width: 500px;
    margin: 2rem auto;
}

.success-check {
    font-size: 5rem;
    line-height: 1;
    filter: drop-shadow(0 0 25px rgba(0, 255, 0, 0.6));
    margin-bottom: 1rem;
}

.success-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.2rem;
    font-weight: 800;
    color: #00FF00;
    letter-spacing: 2px;
    text-shadow: 0 0 20px rgba(0, 255, 0, 0.4);
    margin-bottom: 0.5rem;
}

.success-info {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.85rem;
    color: rgba(100, 116, 139, 0.8);
    letter-spacing: 2px;
}

/* =========================================================
   INPUT STYLES — GLOBAL (Dark panels)
   ========================================================= */
.stTextInput > div > div > input {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(0, 229, 255, 0.18) !important;
    color: #E2E8F0 !important;
    border-radius: 12px !important;
    padding: 0.8rem 1rem !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
    caret-color: #00E5FF !important;
}

.stTextInput > div > div > input:focus {
    border-color: rgba(0, 229, 255, 0.55) !important;
    box-shadow: 0 0 0 3px rgba(0, 229, 255, 0.1), 0 0 18px rgba(0, 229, 255, 0.18) !important;
    background: rgba(0, 229, 255, 0.04) !important;
    outline: none !important;
}

.stTextInput > div > div > input::placeholder {
    color: rgba(100, 116, 139, 0.45) !important;
}

/* ── LOGIN-SPECIFIC INPUT OVERRIDES ─────────────────────────
   Uses maximum specificity + -webkit-text-fill-color to force
   black-on-white inputs regardless of Streamlit dark theme.
   ────────────────────────────────────────────────────────── */

/* Base input — white background, black text */
.login-input-zone .stTextInput > div > div > input,
.login-input-zone [data-testid="stTextInput"] > div > div > input,
.login-input-zone input[type="text"],
.login-input-zone input[type="password"] {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    color-scheme: light !important;
    border: 1.5px solid #cbd5e1 !important;
    border-radius: 10px !important;
    padding: 0.9rem 1.1rem !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    caret-color: #000000 !important;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06) !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    opacity: 1 !important;
}

/* Focus state — cyan glow border */
.login-input-zone .stTextInput > div > div > input:focus,
.login-input-zone [data-testid="stTextInput"] > div > div > input:focus,
.login-input-zone input[type="text"]:focus,
.login-input-zone input[type="password"]:focus {
    border-color: #00F5FF !important;
    box-shadow: 0 0 0 3px rgba(0, 245, 255, 0.2), 0 0 18px rgba(0, 245, 255, 0.15) !important;
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    outline: none !important;
}

/* Placeholder text — light grey */
.login-input-zone .stTextInput > div > div > input::placeholder,
.login-input-zone input::placeholder {
    color: #9CA3AF !important;
    -webkit-text-fill-color: #9CA3AF !important;
    font-weight: 400 !important;
    opacity: 1 !important;
}

/* Autofill override — browsers inject blue/yellow bg */
.login-input-zone input:-webkit-autofill,
.login-input-zone input:-webkit-autofill:hover,
.login-input-zone input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0px 1000px #FFFFFF inset !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #FFFFFF !important;
    color: #000000 !important;
    font-weight: 600 !important;
    caret-color: #000000 !important;
}

/* Password dots — ensure visible */
.login-input-zone input[type="password"] {
    letter-spacing: 3px !important;
}

/* Label styling for login area */
.login-input-zone label p,
.login-input-zone .stTextInput label p {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    text-transform: none !important;
    color: rgba(148, 163, 184, 0.9) !important;
}

/* Eye icon (password toggle) */
.login-input-zone .stTextInput button {
    color: #64748b !important;
}

/* Global label (non-login) */
label p, .stTextInput label p {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: rgba(100, 116, 139, 0.7) !important;
}

/* =========================================================
   LOGIN FULL-SCREEN CENTERING WRAPPER
   ========================================================= */
.login-fullscreen {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: calc(100vh - 80px);
    padding: 2rem 1rem;
}

/* =========================================================
   LOGIN CARD
   ========================================================= */
.login-box {
    width: 100%;
    max-width: 440px;
    background: rgba(10, 17, 35, 0.88);
    backdrop-filter: blur(32px) saturate(160%);
    border: 1px solid rgba(0, 229, 255, 0.12);
    border-radius: 24px;
    padding: 0;
    box-shadow:
        0 0 0 1px rgba(255,255,255,0.03),
        0 30px 70px rgba(0, 0, 0, 0.6),
        0 0 60px rgba(0, 229, 255, 0.05);
    overflow: hidden;
    position: relative;
}

/* Cyan-to-green top accent bar */
.login-box::before {
    content: '';
    display: block;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, transparent 0%, #00E5FF 30%, #00FF00 70%, transparent 100%);
    opacity: 0.7;
}

.login-box-inner {
    padding: 2.5rem 2.5rem 2.8rem 2.5rem;
}

/* Icon circle */
.login-icon-circle {
    width: 60px; height: 60px;
    border-radius: 50%;
    background: rgba(0, 229, 255, 0.08);
    border: 1px solid rgba(0, 229, 255, 0.18);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.6rem;
    margin: 0 auto 1.4rem auto;
    box-shadow: 0 0 24px rgba(0, 229, 255, 0.12);
}

.login-heading {
    text-align: center;
    margin-bottom: 2rem;
}

.login-heading h2 {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1.3rem !important;
    font-weight: 800 !important;
    color: #f1f5f9 !important;
    letter-spacing: 3px !important;
    margin: 0 0 0.4rem 0 !important;
}

.login-heading p {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.62rem;
    color: rgba(100, 116, 139, 0.65);
    letter-spacing: 4px;
    text-transform: uppercase;
    margin: 0;
}

/* Divider inside card */
.login-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,229,255,0.12), transparent);
    margin: 0 0 1.8rem 0;
}

/* Login button */
.login-btn .stButton > button {
    background: linear-gradient(135deg, #0ea5e9 0%, #00E5FF 50%, #00c4b4 100%) !important;
    color: #000000 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.78rem !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.9rem 1.5rem !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(0, 229, 255, 0.3) !important;
    transition: all 0.25s ease !important;
    cursor: pointer !important;
}

.login-btn .stButton > button:hover {
    background: linear-gradient(135deg, #0284c7 0%, #00b8d4 50%, #00a896 100%) !important;
    box-shadow: 0 6px 30px rgba(0, 229, 255, 0.45) !important;
    transform: translateY(-2px) !important;
}

.login-btn .stButton > button:active {
    transform: translateY(0px) !important;
    box-shadow: 0 2px 10px rgba(0, 229, 255, 0.2) !important;
}

/* =========================================================
   BUTTONS
   ========================================================= */
.stButton > button {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    border-radius: 10px !important;
    padding: 0.75rem 1.5rem !important;
    border: 1px solid rgba(0, 229, 255, 0.3) !important;
    background: rgba(0, 229, 255, 0.06) !important;
    color: #00E5FF !important;
    transition: all 0.25s ease !important;
    cursor: pointer !important;
}

.stButton > button:hover {
    background: rgba(0, 229, 255, 0.12) !important;
    border-color: rgba(0, 229, 255, 0.6) !important;
    box-shadow: 0 0 20px rgba(0, 229, 255, 0.2) !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* Primary action button */
.btn-primary > .stButton > button {
    background: linear-gradient(135deg, rgba(0, 229, 255, 0.15), rgba(0, 255, 0, 0.1)) !important;
    border: 1px solid rgba(0, 229, 255, 0.5) !important;
    color: #00E5FF !important;
    padding: 1rem 2rem !important;
    font-size: 0.8rem !important;
}

/* Danger button */
.btn-danger > .stButton > button {
    border-color: rgba(225, 29, 72, 0.3) !important;
    background: rgba(225, 29, 72, 0.06) !important;
    color: #E11D48 !important;
}

.btn-danger > .stButton > button:hover {
    background: rgba(225, 29, 72, 0.12) !important;
    border-color: rgba(225, 29, 72, 0.6) !important;
    box-shadow: 0 0 20px rgba(225, 29, 72, 0.2) !important;
}

/* =========================================================
   SIDEBAR NAV BUTTONS
   ========================================================= */
.sidebar-nav .stButton > button {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.5px !important;
    text-transform: none !important;
    text-align: left !important;
    border-radius: 10px !important;
    border: none !important;
    background: transparent !important;
    color: rgba(148, 163, 184, 0.8) !important;
    padding: 0.7rem 1rem !important;
    width: 100% !important;
}

.sidebar-nav .stButton > button:hover {
    background: rgba(0, 229, 255, 0.06) !important;
    color: #00E5FF !important;
    border: none !important;
    box-shadow: none !important;
    transform: none !important;
}

/* =========================================================
   FILE UPLOADER
   ========================================================= */
[data-testid="stFileUploader"] {
    background: transparent !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(0, 229, 255, 0.02) !important;
    border: 2px dashed rgba(0, 229, 255, 0.2) !important;
    border-radius: 16px !important;
    transition: all 0.3s ease !important;
}

[data-testid="stFileUploaderDropzone"]:hover {
    background: rgba(0, 229, 255, 0.04) !important;
    border-color: rgba(0, 229, 255, 0.4) !important;
}

/* =========================================================
   SELECTBOX
   ========================================================= */
.stSelectbox > div > div {
    background: rgba(10, 15, 30, 0.8) !important;
    border: 1px solid rgba(0, 229, 255, 0.15) !important;
    border-radius: 12px !important;
    color: #E2E8F0 !important;
}

/* =========================================================
   SLIDE IN ANIMATION
   ========================================================= */
@keyframes slide-in-up {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.slide-in {
    animation: slide-in-up 0.4s ease forwards;
}

/* =========================================================
   DIVIDERS
   ========================================================= */
hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, rgba(0, 229, 255, 0.1), transparent) !important;
    margin: 1.5rem 0 !important;
}

/* =========================================================
   CAMERA INPUT
   ========================================================= */
[data-testid="stCameraInput"] > div {
    border: none !important;
    background: transparent !important;
}

[data-testid="stCameraInput"] video,
[data-testid="stCameraInput"] img {
    border-radius: 16px !important;
}

/* =========================================================
   SCROLLBAR
   ========================================================= */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: rgba(15, 23, 42, 0.3); }
::-webkit-scrollbar-thumb {
    background: rgba(0, 229, 255, 0.2);
    border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover { background: rgba(0, 229, 255, 0.4); }

</style>

<!-- DYNAMIC STAR FIELD -->
<div class="star-container" id="bio-star-field"></div>

<script>
(function() {
    function initStars() {
        const container = document.getElementById('bio-star-field');
        if (!container) { setTimeout(initStars, 200); return; }
        container.innerHTML = '';

        // Standard drifting stars
        for (let i = 0; i < 120; i++) {
            const star = document.createElement('div');
            star.className = 'star';
            const size = Math.random() * 2 + 0.5;
            star.style.cssText = `
                left: ${Math.random() * 100}%;
                top: ${Math.random() * 100}%;
                width: ${size}px;
                height: ${size}px;
                animation-duration: ${15 + Math.random() * 50}s;
                animation-delay: -${Math.random() * 50}s;
                opacity: ${0.2 + Math.random() * 0.6};
            `;
            container.appendChild(star);
        }

        // Twinkling accent stars
        for (let i = 0; i < 30; i++) {
            const star = document.createElement('div');
            star.className = 'star-twinkle';
            const size = Math.random() * 2.5 + 1;
            const hue = Math.random() > 0.5 ? '180, 100%, 80%' : '120, 100%, 80%';
            star.style.cssText = `
                left: ${Math.random() * 100}%;
                top: ${Math.random() * 100}%;
                width: ${size}px;
                height: ${size}px;
                background: hsl(${hue});
                animation-duration: ${2 + Math.random() * 4}s;
                animation-delay: -${Math.random() * 4}s;
            `;
            container.appendChild(star);
        }
    }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initStars);
    } else {
        initStars();
    }
    // Reinitialize after Streamlit re-renders
    const observer = new MutationObserver(function(mutations) {
        if (!document.getElementById('bio-star-field').children.length) {
            initStars();
        }
    });
    observer.observe(document.body, { childList: true, subtree: true });
})();

// ─── LOGIN INPUT FORCE-STYLING ───────────────────────────────
// Streamlit's dark theme injects inline styles that override CSS.
// This observer directly sets inline styles on inputs inside
// .login-input-zone to guarantee black text on white background.
(function() {
    function forceLoginInputStyles() {
        const zones = document.querySelectorAll('.login-input-zone');
        zones.forEach(function(zone) {
            const inputs = zone.querySelectorAll('input');
            inputs.forEach(function(inp) {
                inp.style.setProperty('background-color', '#FFFFFF', 'important');
                inp.style.setProperty('background', '#FFFFFF', 'important');
                inp.style.setProperty('color', '#000000', 'important');
                inp.style.setProperty('-webkit-text-fill-color', '#000000', 'important');
                inp.style.setProperty('caret-color', '#000000', 'important');
                inp.style.setProperty('font-weight', '600', 'important');
                inp.style.setProperty('font-size', '1rem', 'important');
                inp.style.setProperty('opacity', '1', 'important');
                inp.style.setProperty('border', '1.5px solid #cbd5e1', 'important');
                inp.style.setProperty('border-radius', '10px', 'important');
                inp.style.setProperty('padding', '0.9rem 1.1rem', 'important');

                // Focus listener for cyan glow
                if (!inp.dataset.loginStyled) {
                    inp.dataset.loginStyled = 'true';
                    inp.addEventListener('focus', function() {
                        inp.style.setProperty('border-color', '#00F5FF', 'important');
                        inp.style.setProperty('box-shadow', '0 0 0 3px rgba(0,245,255,0.2), 0 0 18px rgba(0,245,255,0.15)', 'important');
                    });
                    inp.addEventListener('blur', function() {
                        inp.style.setProperty('border-color', '#cbd5e1', 'important');
                        inp.style.setProperty('box-shadow', '0 1px 4px rgba(0,0,0,0.06)', 'important');
                    });
                }
            });
        });
    }

    // Run immediately and on every DOM change (Streamlit re-renders)
    const loginObserver = new MutationObserver(function() {
        forceLoginInputStyles();
    });
    if (document.body) {
        loginObserver.observe(document.body, { childList: true, subtree: true, attributes: true });
    }
    // Also run periodically for first load
    setInterval(forceLoginInputStyles, 300);
    document.addEventListener('DOMContentLoaded', forceLoginInputStyles);
    setTimeout(forceLoginInputStyles, 500);
    setTimeout(forceLoginInputStyles, 1500);
})();
</script>
"""

