'''letters = 'abcdefghijklmnopqrstuvwxyz'
num_letters = len(letters)

def encrypt(plaintext, key):
    cipertext = ''
    for letters in plaintext:
        letter = letter.lower()
        if not letter == ' ':
            index = letters.find(letter)
            if index == -1:
                cipertext += letter
            else:
                new_index = index + key
                if new_index >= num_letters:
                    new_index -= num_letters
                cipertext += letters[new_index]
    return cipertext


def decrypt(cipertext, key):
    plaintext = ''
    for letters in cipertext:
        letter = letter.lower()
        if not letter == ' ':
            index = letters.find(letter)
            if index == -1:
                paintext += letter
            else:
                new_index = index - key
                if new_index < 0:
                    new_index += num_letters
                cipertext += letters[new_index]
    return plaintext

                

print()
print('|||CAESAR CIPHER ENCRYPTION AND DECRYPTION TOOL|||')
print()

print('Do you want to encrypt or decrypt?')
user_input = input('e/d: ').lower()
print()

if user_input == 'e':
    print('Switched to ENCRYPTION MODE!!!')
    print()
    key = int(input('Enter the key (1-26): '))
    text = input('Enter the text to encrypt:')
    cipertext = encrypt(text, key)
    print(f'CIPHERTEXT:{cipertext}')
    
elif user_input == 'd':
    print('Switched to DECRYPTION MODE!!!')
    print()
    key = int(input('Enter the key (1-26): '))
    text = input('Enter the text to decrypt:')
    plaintext = decrypt(text, key)
    print(f'PLAINTEXT:{plaintext}')'''
    
    
import streamlit as st
import time
import string

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="CipherVault | Enterprise SecOps",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------
# ADVANCED CUSTOM CSS & ANIMATIONS
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Fira+Code:wght@400;500;700&display=swap');
    
    /* Base Theme */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #070B14; /* Deep Navy */
        color: #E2E8F0;
    }
    
    .stApp {
        background: radial-gradient(circle at 15% 50%, rgba(20, 30, 50, 1), #070B14 50%);
        background-attachment: fixed;
    }
    
    /* Hide Streamlit UI */
    #MainMenu, header, footer {visibility: hidden; display: none;}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #070B14; }
    ::-webkit-scrollbar-thumb { background: #1E293B; border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: #00E5FF; }

    /* Hero Section */
    .hero-container {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 20px 40px;
        background: rgba(13, 20, 35, 0.6);
        border: 1px solid rgba(0, 229, 255, 0.1);
        border-radius: 16px;
        backdrop-filter: blur(12px);
        margin-bottom: 25px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.3);
    }
    
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00E5FF, #8B5CF6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: -1px;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #94A3B8;
        font-weight: 400;
        margin-top: 5px;
    }
    
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        color: #22C55E;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        background-color: #22C55E;
        border-radius: 50%;
        animation: pulse-dot 2s infinite;
    }

    @keyframes pulse-dot {
        0% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7); }
        70% { box-shadow: 0 0 0 10px rgba(34, 197, 94, 0); }
        100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0); }
    }

    /* Glassmorphism Cards */
    .sec-card {
        background: rgba(13, 20, 35, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        margin-bottom: 20px;
    }
    .sec-card:hover {
        border-color: rgba(0, 229, 255, 0.3);
        box-shadow: 0 8px 32px 0 rgba(0, 229, 255, 0.1);
        transform: translateY(-2px);
    }
    
    .card-header {
        font-size: 0.9rem;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
        margin-bottom: 15px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Dashboard Metrics */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 15px;
        margin-bottom: 25px;
    }
    .metric-box {
        background: rgba(13, 20, 35, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-left: 3px solid #00E5FF;
        border-radius: 12px;
        padding: 15px 20px;
        transition: 0.3s;
    }
    .metric-box:hover {
        background: rgba(13, 20, 35, 0.9);
        border-left-color: #8B5CF6;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.15);
    }
    .metric-title { font-size: 0.8rem; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px; }
    .metric-value { font-size: 1.5rem; font-weight: 700; color: #E2E8F0; margin-top: 5px; }
    .metric-highlight { color: #00E5FF; }

    /* Inputs */
    .stTextArea textarea {
        background-color: #0A0F1C !important;
        color: #00E5FF !important;
        border: 1px solid #1E293B !important;
        border-radius: 12px;
        font-family: 'Fira Code', monospace !important;
        padding: 16px;
        transition: 0.3s;
    }
    .stTextArea textarea:focus {
        border-color: #00E5FF !important;
        box-shadow: 0 0 15px rgba(0, 229, 255, 0.2) !important;
    }

    /* Buttons */
    .primary-btn button {
        background: linear-gradient(90deg, #00E5FF, #3B82F6);
        color: #070B14 !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.75rem 2rem !important;
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        transition: 0.3s !important;
    }
    .primary-btn button:hover {
        box-shadow: 0 0 20px rgba(0, 229, 255, 0.4) !important;
        transform: translateY(-2px) !important;
    }
    
    /* Terminal Console */
    .terminal-window {
        background: #05080F;
        border: 1px solid #1E293B;
        border-radius: 8px;
        padding: 15px;
        font-family: 'Fira Code', monospace;
        font-size: 0.85rem;
        height: 180px;
        overflow-y: auto;
        color: #A1A1AA;
    }
    .term-info { color: #3B82F6; }
    .term-success { color: #22C55E; }
    .term-warn { color: #FACC15; }
    .term-err { color: #EF4444; }
    
    /* Output Box */
    .output-box {
        font-family: 'Fira Code', monospace;
        color: #22C55E;
        background: #05080F;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #1E293B;
        font-size: 1.2rem;
        word-break: break-all;
        margin-top: 15px;
        box-shadow: inset 0 0 20px rgba(0,0,0,0.5);
    }
    
    /* Character Stats Progress */
    .stat-row { display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 0.85rem;}
    .stat-bar-bg { width: 100%; background: #1E293B; height: 6px; border-radius: 3px; overflow: hidden; }
    .stat-bar-fg { height: 100%; background: #00E5FF; border-radius: 3px; }
    
    /* Visualization */
    .viz-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        justify-content: center;
        background: #05080F;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #1E293B;
    }
    .viz-block {
        display: flex;
        flex-direction: column;
        align-items: center;
        background: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 6px;
        padding: 8px 12px;
    }
    .viz-in { color: #94A3B8; font-family: 'Fira Code', monospace; font-size: 0.9rem;}
    .viz-out { color: #00E5FF; font-family: 'Fira Code', monospace; font-size: 1.1rem; font-weight: 700;}
    .viz-arrow { color: #334155; font-size: 0.8rem; margin: 4px 0;}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# CORE LOGIC
# ---------------------------------------------------------
ALPHABET = string.ascii_lowercase

def process_cipher(text, key, mode):
    result = ""
    for char in text:
        if char.isalpha():
            is_upper = char.isupper()
            idx = ALPHABET.index(char.lower())
            new_idx = (idx + key) % 26 if mode == "Encrypt" else (idx - key) % 26
            new_char = ALPHABET[new_idx]
            result += new_char.upper() if is_upper else new_char
        else:
            result += char
    return result

def get_stats(text):
    if not text: return {"upper":0, "lower":0, "num":0, "sym":0, "space":0, "total":0, "words":0}
    return {
        "upper": sum(1 for c in text if c.isupper()),
        "lower": sum(1 for c in text if c.islower()),
        "num": sum(1 for c in text if c.isdigit()),
        "space": sum(1 for c in text if c.isspace()),
        "sym": sum(1 for c in text if not c.isalnum() and not c.isspace()),
        "total": len(text),
        "words": len(text.split())
    }

# Session State for Logs
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'exec_time' not in st.session_state:
    st.session_state.exec_time = 0.0

def add_log(msg, level="INFO"):
    ts = time.strftime("%H:%M:%S")
    if level == "INFO": color = "term-info"
    elif level == "SUCCESS": color = "term-success"
    elif level == "WARN": color = "term-warn"
    else: color = "term-err"
    
    st.session_state.logs.append(f"[{ts}] <span class='{color}'>[{level}]</span> {msg}")

# ---------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------
st.markdown("""
<div class="hero-container">
    <div>
        <h1 class="hero-title">CipherVault</h1>
        <div class="hero-subtitle">Classical Cryptography Laboratory &bull; Secure. Encrypt. Analyze. Learn.</div>
    </div>
    <div style="text-align: right;">
        <div class="status-badge"><div class="status-dot"></div> SYSTEM ONLINE</div>
        <div style="color: #64748B; font-size: 0.8rem; margin-top: 5px; font-family: monospace;">VERSION 2.4.0-ENTERPRISE</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# LAYOUT ARCHITECTURE
# ---------------------------------------------------------
# 1. Left Panel (Controls & Stats) | 2. Right Panel (Workspace)
left_col, right_col = st.columns([1, 2.2], gap="large")

with left_col:
    # --- CONFIGURATION MODULE ---
    st.markdown("""
    <div class="sec-card" style="padding:20px;">
        <div class="card-header">⚙️ System Configuration</div>
    """, unsafe_allow_html=True)
    
    operation = st.radio("Cryptographic Operation", ["Encrypt", "Decrypt"], horizontal=True, label_visibility="collapsed")
    
    st.markdown("<div style='margin-top:15px; color:#94A3B8; font-size:0.85rem; margin-bottom:5px;'>Symmetric Shift Key (Offset)</div>", unsafe_allow_html=True)
    shift_key = st.slider("Key", min_value=1, max_value=25, value=3, label_visibility="collapsed")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # --- ALPHABET SHIFT VISUALIZER ---
    st.markdown("""
    <div class="sec-card" style="padding:20px;">
        <div class="card-header">🔄 Shift Matrix Visualization</div>
    """, unsafe_allow_html=True)
    
    shifted_alpha = process_cipher(string.ascii_uppercase, shift_key, "Encrypt")
    st.markdown(f"""
    <div style="background:#05080F; padding:10px; border-radius:8px; border:1px solid #1E293B; text-align:center;">
        <div style="font-family:'Fira Code', monospace; color:#94A3B8; letter-spacing:2px; font-size:0.8rem;">{string.ascii_uppercase}</div>
        <div style="color:#00E5FF; font-size:12px; margin:5px 0;">▼</div>
        <div style="font-family:'Fira Code', monospace; color:#22C55E; letter-spacing:2px; font-size:0.8rem;">{shifted_alpha}</div>
    </div>
    </div>
    """, unsafe_allow_html=True)
    
    # --- CHARACTER ANALYTICS ---
    st.markdown("""
    <div class="sec-card" style="padding:20px;">
        <div class="card-header">📊 Payload Analytics</div>
    """, unsafe_allow_html=True)
    
    stats_placeholder = st.empty()
    st.markdown("</div>", unsafe_allow_html=True)
    
    # --- SECURITY RATING ---
    st.markdown("""
    <div class="sec-card" style="padding:20px; background: rgba(239, 68, 68, 0.05); border-color: rgba(239, 68, 68, 0.2);">
        <div class="card-header" style="color: #EF4444;">⚠️ Security Audit</div>
        <div style="color: #E2E8F0; font-size: 0.85rem; line-height: 1.5;">
            Algorithm: <b>Caesar Cipher</b><br>
            Keyspace: <b>25 combinations</b><br>
            Rating: <b style="color:#EF4444;">CRITICALLY VULNERABLE</b><br>
            <span style="color:#94A3B8;">Highly susceptible to automated brute-force and frequency analysis attacks.</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with right_col:
    # --- METRICS DASHBOARD ---
    st.markdown(f"""
    <div class="metric-grid">
        <div class="metric-box">
            <div class="metric-title">Active Algorithm</div>
            <div class="metric-value">Caesar <span class="metric-highlight">Symmetric</span></div>
        </div>
        <div class="metric-box">
            <div class="metric-title">Operation Target</div>
            <div class="metric-value" style="color:{'#EF4444' if operation=='Encrypt' else '#22C55E'}">{operation.upper()}</div>
        </div>
        <div class="metric-box">
            <div class="metric-title">Last Execution Time</div>
            <div class="metric-value">{st.session_state.exec_time:.2f} <span class="metric-highlight">ms</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # --- INPUT WORKSPACE ---
    st.markdown("<div class='sec-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-header'>📥 Input Workspace</div>", unsafe_allow_html=True)
    
    payload = st.text_area("Payload", height=120, placeholder="Enter secure payload data here...", label_visibility="collapsed")
    
    # Update Analytics in Left Panel
    current_stats = get_stats(payload)
    if current_stats['total'] > 0:
        stat_html = ""
        for key, color, label in [('upper', '#3B82F6', 'Uppercase'), ('lower', '#00E5FF', 'Lowercase'), ('num', '#F59E0B', 'Numbers'), ('sym', '#EF4444', 'Symbols'), ('space', '#94A3B8', 'Spaces')]:
            pct = (current_stats[key] / current_stats['total']) * 100
            stat_html += f"""
            <div class="stat-row"><span>{label}</span> <span>{current_stats[key]}</span></div>
            <div class="stat-bar-bg"><div class="stat-bar-fg" style="width:{pct}%; background:{color};"></div></div>
            <div style="height:12px;"></div>
            """
        stats_placeholder.markdown(stat_html, unsafe_allow_html=True)
    else:
        stats_placeholder.markdown("<div style='color:#64748B; font-size:0.85rem; text-align:center; padding:20px 0;'>Waiting for payload data...</div>", unsafe_allow_html=True)

    col_btn1, col_btn2 = st.columns([3, 1])
    with col_btn1:
        st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
        execute_trigger = st.button(f"Initialize {operation}ion")
        st.markdown("</div>", unsafe_allow_html=True)
    with col_btn2:
        if st.button("Clear Logs"):
            st.session_state.logs = []
            st.experimental_rerun() if hasattr(st, 'experimental_rerun') else st.rerun()
            
    st.markdown("</div>", unsafe_allow_html=True)

    # --- EXECUTION & OUTPUT ---
    if execute_trigger:
        if not payload.strip():
            add_log("Execution aborted. Payload is empty.", "ERR")
        else:
            # Fake Terminal Animation
            st.markdown("<div class='sec-card'>", unsafe_allow_html=True)
            st.markdown("<div class='card-header'>💻 Terminal Execution Log</div>", unsafe_allow_html=True)
            term_placeholder = st.empty()
            
            # Animation sequence
            st.session_state.logs = []
            add_log(f"Initializing {operation.lower()}ion sequence...")
            term_placeholder.markdown(f"<div class='terminal-window'>{'<br>'.join(st.session_state.logs)}</div>", unsafe_allow_html=True)
            time.sleep(0.3)
            
            add_log(f"Allocating symmetric key offset: [ {shift_key} ]")
            term_placeholder.markdown(f"<div class='terminal-window'>{'<br>'.join(st.session_state.logs)}</div>", unsafe_allow_html=True)
            time.sleep(0.3)
            
            add_log(f"Analyzing payload (Length: {len(payload)} bytes)...")
            term_placeholder.markdown(f"<div class='terminal-window'>{'<br>'.join(st.session_state.logs)}</div>", unsafe_allow_html=True)
            time.sleep(0.4)
            
            # Actual execution
            start_t = time.time()
            output_payload = process_cipher(payload, shift_key, operation)
            st.session_state.exec_time = (time.time() - start_t) * 1000
            
            add_log("Transformation matrix applied successfully.", "SUCCESS")
            term_placeholder.markdown(f"<div class='terminal-window'>{'<br>'.join(st.session_state.logs)}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
            # --- OUTPUT WORKSPACE ---
            st.markdown("<div class='sec-card' style='border-color: rgba(34, 197, 94, 0.4); box-shadow: 0 0 30px rgba(34, 197, 94, 0.1);'>", unsafe_allow_html=True)
            st.markdown("<div class='card-header' style='color:#22C55E;'>📤 Secure Output Buffer</div>", unsafe_allow_html=True)
            
            st.markdown(f"<div class='output-box'>{output_payload}</div>", unsafe_allow_html=True)
            

            
            st.markdown("<br>", unsafe_allow_html=True)
            st.caption("Standard Copy:")
            st.code(output_payload, language="text")
            st.markdown("</div>", unsafe_allow_html=True)
            
            # --- BRUTE FORCE LAB ---
            st.markdown("<div class='sec-card'>", unsafe_allow_html=True)
            st.markdown("<div class='card-header' style='color:#F59E0B;'>⚔️ Brute Force Penetration Lab</div>", unsafe_allow_html=True)
            
            with st.expander("Launch Automated Keyspace Attack"):
                st.markdown("<div style='font-family:monospace; color:#A1A1AA; font-size:0.85rem; margin-bottom:15px;'>Executing sequential dictionary attack against all 25 possible keys...</div>", unsafe_allow_html=True)
                
                bf_html = "<div style='background:#05080F; padding:15px; border-radius:8px; border:1px solid #1E293B; max-height: 400px; overflow-y:auto; font-family:\"Fira Code\", monospace; font-size:0.85rem;'>"
                
                for k in range(1, 26):
                    bf_mode = "Decrypt" if operation == "Encrypt" else "Encrypt"
                    attempt = process_cipher(output_payload, k, bf_mode)
                    
                    if k == shift_key:
                        bf_html += f"<div style='color:#22C55E; background:rgba(34,197,94,0.1); padding:8px; border-radius:4px; margin-bottom:4px; border-left:3px solid #22C55E;'><b>[KEY {k:02d}]</b> {attempt} &lt;-- MATCH DETECTED</div>"
                    else:
                        bf_html += f"<div style='color:#64748B; padding:8px; border-bottom:1px solid #1E293B;'><b>[KEY {k:02d}]</b> {attempt}</div>"
                        
                bf_html += "</div>"
                st.markdown(bf_html, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# ABOUT & DOCUMENTATION (Full Width Bottom)
# ---------------------------------------------------------
st.markdown("<div class='sec-card' style='margin-top:20px;'>", unsafe_allow_html=True)
st.markdown("<div class='card-header'>📚 Intelligence Brief & Documentation</div>", unsafe_allow_html=True)

tab_hist, tab_mech, tab_modern = st.tabs(["🏛️ Historical Context", "⚙️ Technical Mechanics", "🛡️ Modern Alternatives (AES/RSA)"])

with tab_hist:
    st.markdown("""
    <div style='color:#E2E8F0; line-height:1.6; font-size:0.95rem; padding:10px;'>
        <p>The <b>Caesar Cipher</b> is one of the earliest recorded forms of cryptography, historically utilized by Julius Caesar to protect messages of military significance. Operating as a fundamental <i>substitution cipher</i>, it replaces each letter in the payload with a letter situated a fixed numerical distance away in the alphabet.</p>
        <p>While revolutionary in classical antiquity, it represents the absolute baseline of cryptographic theory today, serving primarily as an educational model rather than a functional security tool.</p>
    </div>
    """, unsafe_allow_html=True)

with tab_mech:
    st.markdown("""
    <div style='display:flex; gap:20px; margin-top:10px;'>
        <div style='flex:1; background:rgba(59, 130, 246, 0.1); border-left:3px solid #3B82F6; padding:15px; border-radius:6px;'>
            <h4 style='color:#3B82F6; margin-top:0; font-size:1rem;'>Encryption Logic</h4>
            <p style='color:#A1A1AA; font-size:0.9rem;'>Advances alphanumeric characters linearly.</p>
            <code style='color:#00E5FF; background:transparent;'>E(x) = (x + n) mod 26</code>
        </div>
        <div style='flex:1; background:rgba(34, 197, 94, 0.1); border-left:3px solid #22C55E; padding:15px; border-radius:6px;'>
            <h4 style='color:#22C55E; margin-top:0; font-size:1rem;'>Decryption Logic</h4>
            <p style='color:#A1A1AA; font-size:0.9rem;'>Reverses the advancement symmetrically.</p>
            <code style='color:#00E5FF; background:transparent;'>D(x) = (x - n) mod 26</code>
        </div>
    </div>
    """, unsafe_allow_html=True)

with tab_modern:
    st.markdown("""
    <div style='color:#E2E8F0; line-height:1.6; font-size:0.95rem; padding:10px;'>
        <p>The fundamental vulnerability of classical algorithms like the Caesar Cipher is their <b>miniscule keyspace</b> (25 keys). Modern enterprise architecture relies on mathematically rigorous algorithms:</p>
        <ul style='color:#A1A1AA;'>
            <li><b style='color:#00E5FF;'>AES (Advanced Encryption Standard):</b> The global standard for symmetric encryption. Operating with 128, 192, or 256-bit keys, a 256-bit key yields a keyspace of <b>2<sup>256</sup></b>—a number so vast it is mathematically impervious to brute-force decryption by current computational boundaries.</li>
            <li><b style='color:#8B5CF6;'>RSA & ECC (Asymmetric Cryptography):</b> Utilizes public/private key pairs for secure data transmission over insecure networks, solving the key-distribution flaw inherent to symmetric ciphers.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)