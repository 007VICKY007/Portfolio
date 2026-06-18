import streamlit as st
import streamlit.components.v1 as components

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Vignesh Pandiya G | Full Stack AI Engineer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── SHARED CSS VARS (injected once via st.markdown) ──────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [data-testid="stAppViewContainer"] {
    background: #080B14 !important;
    color: #E8EDF5 !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
[data-testid="stAppViewContainer"] { padding: 0 !important; }
[data-testid="stHeader"]           { display: none !important; }
[data-testid="stToolbar"]          { display: none !important; }
.block-container                   { padding: 0 !important; max-width: 100% !important; }
footer                             { display: none !important; }
section[data-testid="stSidebar"]   { display: none !important; }
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #080B14; }
::-webkit-scrollbar-thumb { background: #00E5FF; border-radius: 2px; }

/* iframe reset — remove borders streamlit adds */
iframe { border: none !important; display: block; }

/* ── NAV ── */
.topnav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 999;
    background: rgba(8,11,20,.88); backdrop-filter: blur(16px);
    border-bottom: 1px solid rgba(255,255,255,.06);
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 6vw;
}
.nav-logo { font-family: 'JetBrains Mono',monospace; font-weight: 700; font-size: 1rem; color: #00E5FF; }
.nav-links { display: flex; gap: 28px; }
.nav-link { color: #8896B3; font-size: .85rem; text-decoration: none; letter-spacing: .04em; transition: color .2s; }
.nav-link:hover { color: #E8EDF5; }
.nav-hire {
    background: rgba(0,229,255,.1); border: 1px solid rgba(0,229,255,.3);
    color: #00E5FF; font-size: .82rem; font-weight: 600;
    padding: 8px 20px; border-radius: 6px; text-decoration: none; transition: background .2s;
}
.nav-hire:hover { background: rgba(0,229,255,.2); }

/* ── HERO ── */
.hero-wrap {
    min-height: 100vh;
    background: radial-gradient(ellipse 80% 60% at 50% -10%, rgba(0,229,255,.13) 0%, transparent 70%),
                radial-gradient(ellipse 50% 40% at 90% 80%, rgba(110,58,255,.10) 0%, transparent 60%),
                #080B14;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    text-align: center; padding: 80px 24px 60px; position: relative; overflow: hidden;
}
.hero-wrap::before {
    content: ''; position: absolute; inset: 0;
    background-image: linear-gradient(rgba(0,229,255,.04) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(0,229,255,.04) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(ellipse 80% 80% at 50% 50%, black 40%, transparent 100%);
}
.available {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(34,197,94,.08); border: 1px solid rgba(34,197,94,.25);
    color: #4ADE80; font-size: .78rem; font-weight: 600;
    padding: 6px 16px; border-radius: 100px; margin-bottom: 20px; position: relative;
}
.available::before {
    content: ''; width: 8px; height: 8px; border-radius: 50%;
    background: #4ADE80; animation: pulse 2s infinite;
}
@keyframes pulse {
    0%,100% { opacity:1; transform:scale(1); }
    50%      { opacity:.4; transform:scale(1.3); }
}
.hero-badge {
    display: inline-block;
    background: rgba(0,229,255,.08); border: 1px solid rgba(0,229,255,.25);
    color: #00E5FF; font-family: 'JetBrains Mono',monospace;
    font-size: .75rem; letter-spacing: .12em; text-transform: uppercase;
    padding: 6px 18px; border-radius: 100px; margin-bottom: 28px; position: relative;
}
.hero-name {
    font-size: clamp(2.8rem, 7vw, 5.5rem); font-weight: 700; line-height: 1.05;
    background: linear-gradient(135deg, #FFFFFF 30%, #00E5FF 70%, #6E3AFF 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 20px; position: relative;
}
.hero-tagline {
    font-size: clamp(.95rem, 2vw, 1.25rem); color: #8896B3;
    max-width: 680px; margin: 0 auto 40px; line-height: 1.7; font-weight: 400; position: relative;
}
.hero-cta-row { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; margin-bottom: 60px; position: relative; }

/* FIX: primary button — white text, subtle gradient border only */
.cta-primary {
    background: transparent;
    border: 2px solid transparent;
    background-image: linear-gradient(#080B14, #080B14),
                      linear-gradient(135deg, #00E5FF, #6E3AFF);
    background-origin: border-box;
    background-clip: padding-box, border-box;
    color: #E8EDF5; font-weight: 700; font-size: .95rem;
    padding: 14px 36px; border-radius: 8px; text-decoration: none;
    letter-spacing: .03em; transition: background-image .2s, color .2s;
}
.cta-primary:hover {
    background-image: linear-gradient(135deg, #00E5FF, #6E3AFF),
                      linear-gradient(135deg, #00E5FF, #6E3AFF);
    color: #080B14;
}
.cta-secondary {
    background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.15);
    color: #E8EDF5; font-weight: 600; font-size: .95rem;
    padding: 14px 36px; border-radius: 8px; text-decoration: none;
    letter-spacing: .03em; transition: background .2s, border-color .2s;
}
.cta-secondary:hover { background: rgba(255,255,255,.1); border-color: rgba(255,255,255,.3); }
.hero-stats-row { display: flex; gap: 48px; flex-wrap: wrap; justify-content: center; position: relative; }
.hero-stat { text-align: center; }
.hero-stat-num {
    font-size: 2rem; font-weight: 700;
    background: linear-gradient(135deg, #00E5FF, #6E3AFF);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.hero-stat-lbl { font-size: .78rem; color: #5A6880; text-transform: uppercase; letter-spacing: .1em; }

/* ── SHARED SECTION STYLES (used by st.markdown blocks) ── */
.section { padding: 80px 6vw; }
.section-alt { background: rgba(255,255,255,.018); }
.eyebrow { font-family: 'JetBrains Mono',monospace; font-size: .7rem; color: #00E5FF; letter-spacing: .18em; text-transform: uppercase; margin-bottom: 12px; }
.section-title { font-size: clamp(1.8rem,3.5vw,2.6rem); font-weight: 700; color: #E8EDF5; margin-bottom: 48px; line-height: 1.2; }
.section-title span { background: linear-gradient(135deg,#00E5FF,#6E3AFF); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }

/* ── SKILLS chips ── */
.skills-grid { display: flex; flex-direction: column; gap: 28px; }
.skill-group-title { font-size: .78rem; font-family: 'JetBrains Mono',monospace; color: #5A6880; letter-spacing: .14em; text-transform: uppercase; margin-bottom: 12px; }
.chips-row { display: flex; flex-wrap: wrap; gap: 10px; }
.chip { background: rgba(0,229,255,.06); border: 1px solid rgba(0,229,255,.18); color: #C5D0E4; font-size: .82rem; font-weight: 500; padding: 7px 16px; border-radius: 6px; letter-spacing: .02em; cursor: default; }
.chip:hover { background: rgba(0,229,255,.14); border-color: rgba(0,229,255,.5); color: #00E5FF; }
.chip-accent { background: rgba(110,58,255,.1); border: 1px solid rgba(110,58,255,.35); color: #B49EFF; font-size: .82rem; font-weight: 500; padding: 7px 16px; border-radius: 6px; letter-spacing: .02em; cursor: default; }
.chip-accent:hover { background: rgba(110,58,255,.22); border-color: rgba(110,58,255,.65); color: #D3C6FF; }

/* ── ACHIEVEMENTS ── */
.ach-list { display: flex; flex-direction: column; gap: 16px; }
.ach-item { display: flex; align-items: flex-start; gap: 16px; background: rgba(255,255,255,.025); border: 1px solid rgba(255,255,255,.06); border-radius: 10px; padding: 20px 24px; transition: border-color .2s; }
.ach-item:hover { border-color: rgba(0,229,255,.2); }
.ach-icon { font-size: 1.5rem; flex-shrink: 0; }
.ach-text { font-size: .9rem; color: #C5D0E4; line-height: 1.5; }

/* ── CERTS ── */
.cert-grid { display: grid; grid-template-columns: repeat(auto-fill,minmax(260px,1fr)); gap: 16px; }
.cert-card { background: rgba(255,255,255,.025); border: 1px solid rgba(255,255,255,.07); border-radius: 10px; padding: 20px 22px; display: flex; align-items: center; gap: 14px; transition: border-color .2s; }
.cert-card:hover { border-color: rgba(110,58,255,.35); }
.cert-icon { font-size: 1.4rem; flex-shrink: 0; }
.cert-name { font-size: .88rem; font-weight: 600; color: #E8EDF5; margin-bottom: 4px; }
.cert-issuer { font-size: .76rem; color: #5A6880; }

/* ── EDUCATION ── */
.edu-grid { display: grid; grid-template-columns: repeat(auto-fill,minmax(320px,1fr)); gap: 24px; }
.edu-card { background: rgba(255,255,255,.028); border: 1px solid rgba(255,255,255,.07); border-radius: 12px; padding: 28px; }
.edu-deg { font-size: 1rem; font-weight: 700; color: #E8EDF5; margin-bottom: 6px; }
.edu-inst { font-size: .88rem; color: #00E5FF; margin-bottom: 10px; }
.edu-meta { display: flex; gap: 20px; flex-wrap: wrap; }
.edu-pill { background: rgba(0,229,255,.07); border: 1px solid rgba(0,229,255,.15); color: #8896B3; font-size: .78rem; padding: 4px 12px; border-radius: 20px; }

/* ── CONTACT ── */
.contact-wrap { background: radial-gradient(ellipse 80% 60% at 50% 100%,rgba(110,58,255,.12) 0%,transparent 70%), rgba(255,255,255,.02); border: 1px solid rgba(255,255,255,.07); border-radius: 20px; padding: 64px 48px; text-align: center; max-width: 720px; margin: 0 auto; }
.contact-links { display: flex; gap: 20px; flex-wrap: wrap; justify-content: center; margin-top: 32px; }
.contact-link { display: flex; align-items: center; gap: 10px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1); color: #C5D0E4; font-size: .9rem; font-weight: 500; padding: 12px 24px; border-radius: 8px; text-decoration: none; transition: background .2s,border-color .2s; }
.contact-link:hover { background: rgba(0,229,255,.08); border-color: rgba(0,229,255,.3); color: #00E5FF; }
</style>
""", unsafe_allow_html=True)

# ─── NAV ──────────────────────────────────────────────────────────────────────
st.markdown("""
<nav class="topnav">
  <div class="nav-logo">VPG</div>
  <div class="nav-links">
    <a class="nav-link" href="#experience">Experience</a>
    <a class="nav-link" href="#projects">Projects</a>
    <a class="nav-link" href="#skills">Skills</a>
    <a class="nav-link" href="#contact">Contact</a>
  </div>
  <a class="nav-hire" href="mailto:vigneshpandiya21@gmail.com">Hire Me &rarr;</a>
</nav>
<div style="height:60px"></div>
""", unsafe_allow_html=True)

# ─── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<section class="hero-wrap" id="hero">
  <div class="available">Open to new roles</div>
  <div class="hero-badge">Full Stack &middot; AI/ML &middot; Cloud &middot; LLMs</div>
  <h1 class="hero-name">Vignesh Pandiya G</h1>
  <p class="hero-tagline">
    Building production-grade AI systems and cloud-native apps with Python, React, and LLMs.
    From real-time facial recognition to fraud detection &mdash; I ship things that work at scale.
  </p>
  <div class="hero-cta-row">
    <a class="cta-primary" href="mailto:vigneshpandiya21@gmail.com">&#128233; Get in Touch</a>
    <a class="cta-secondary" href="https://github.com/007VICKY007" target="_blank">&#9889; View GitHub</a>
    <a class="cta-secondary" href="https://www.linkedin.com/in/vignesh-pandiya-g-099b30296/" target="_blank">&#128188; LinkedIn</a>
  </div>
  <div class="hero-stats-row">
    <div class="hero-stat"><div class="hero-stat-num">1+</div><div class="hero-stat-lbl">Years Exp.</div></div>
    <div class="hero-stat"><div class="hero-stat-num">4</div><div class="hero-stat-lbl">Major Projects</div></div>
    <div class="hero-stat"><div class="hero-stat-num">5+</div><div class="hero-stat-lbl">Certifications</div></div>
    <div class="hero-stat"><div class="hero-stat-num">3</div><div class="hero-stat-lbl">Hackathon Awards</div></div>
  </div>
</section>
""", unsafe_allow_html=True)

# ─── EXPERIENCE (components.html — bypasses Streamlit sanitizer) ──────────────
st.markdown('<div id="experience"></div>', unsafe_allow_html=True)

SHARED_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0;}
body{background:#080B14;font-family:'Space Grotesk',sans-serif;color:#E8EDF5;margin:0;}
.eyebrow{font-family:'JetBrains Mono',monospace;font-size:.7rem;color:#00E5FF;letter-spacing:.18em;text-transform:uppercase;margin-bottom:12px;}
.section-title{font-size:clamp(1.6rem,3.5vw,2.4rem);font-weight:700;color:#E8EDF5;margin-bottom:48px;line-height:1.2;}
.section-title span{background:linear-gradient(135deg,#00E5FF,#6E3AFF);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
"""

components.html(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{SHARED_CSS}
.wrap{{padding:72px 8vw 56px;background:#080B14;}}
.timeline{{position:relative;padding-left:36px;}}
.timeline::before{{content:'';position:absolute;left:0;top:8px;bottom:8px;width:2px;
  background:linear-gradient(180deg,#00E5FF,#6E3AFF,transparent);border-radius:2px;}}
.tl-item{{position:relative;margin-bottom:52px;}}
.tl-dot{{position:absolute;left:-43px;top:5px;width:14px;height:14px;border-radius:50%;
  background:#080B14;border:2px solid #00E5FF;box-shadow:0 0 12px rgba(0,229,255,.6);}}
.tl-dot-purple{{position:absolute;left:-43px;top:5px;width:14px;height:14px;border-radius:50%;
  background:#080B14;border:2px solid #6E3AFF;box-shadow:0 0 12px rgba(110,58,255,.6);}}
.tl-period{{font-family:'JetBrains Mono',monospace;font-size:.72rem;color:#00E5FF;
  letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px;}}
.tl-role{{font-size:1.22rem;font-weight:700;color:#E8EDF5;margin-bottom:4px;}}
.tl-company{{font-size:.9rem;color:#6E3AFF;font-weight:600;margin-bottom:16px;}}
.tl-bullets{{list-style:none;padding:0;display:flex;flex-direction:column;gap:10px;}}
.tl-bullets li{{display:flex;gap:10px;align-items:flex-start;color:#8896B3;font-size:.91rem;line-height:1.65;}}
.tl-bullet-arrow{{color:#00E5FF;font-size:.8rem;flex-shrink:0;margin-top:3px;}}
</style></head><body>
<div class="wrap">
  <div class="eyebrow">Career Timeline</div>
  <h2 class="section-title">Work <span>Experience</span></h2>
  <div class="timeline">

    <div class="tl-item">
      <div class="tl-dot"></div>
      <div class="tl-period">Sep 2025 &ndash; Apr 2026</div>
      <div class="tl-role">Tech Consultant &middot; SDE-1</div>
      <div class="tl-company">Uniqus Consultech &mdash; Chennai, India</div>
      <ul class="tl-bullets">
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Developed responsive React-based web applications for user dashboards, data management, and AI-driven features with component-based architecture.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Integrated backend services with Azure Database for secure data storage, schema design, and efficient querying in production environments.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Built and deployed AI-powered features integrating LangChain, LangGraph, and GPT APIs into backend services, enabling intelligent automation and data-driven insights.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Implemented RESTful API communication with JWT-based authentication and role-based access control across full-stack systems.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Supported deployment workflows &mdash; releasing updates, monitoring system performance, and maintaining reliable web and AI applications.</li>
      </ul>
    </div>

    <div class="tl-item">
      <div class="tl-dot-purple"></div>
      <div class="tl-period">Jun 2025 &ndash; Sep 2025</div>
      <div class="tl-role">AI Architect</div>
      <div class="tl-company">Codenative Technologies &mdash; Chennai, India</div>
      <ul class="tl-bullets">
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Designed cloud-native AI backend services on GCP using Vertex AI, Cloud Run, and GCS, with infrastructure provisioning via Terraform.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Built scalable Python FastAPI microservices integrating LangChain, LangGraph, GPT-4, and FAISS for RAG and intelligent automation workflows.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Developed AI-driven data processing pipelines with SQLAlchemy ORM for reliable structured-data storage for LLM applications.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Exposed AI-powered REST APIs consumed by TypeScript/Angular components with HTTPS, CORS, and API best practices.</li>
        <li><span class="tl-bullet-arrow">&#x25BA;</span>Contributed to GitHub Actions CI/CD workflows for automated testing, Docker builds, and GCP Cloud Run deployments.</li>
      </ul>
    </div>

  </div>
</div>
</body></html>""", height=660, scrolling=False)

# ─── PROJECTS (components.html) ───────────────────────────────────────────────
st.markdown('<div id="projects"></div>', unsafe_allow_html=True)

components.html(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{SHARED_CSS}
.wrap{{padding:72px 8vw 56px;background:rgba(255,255,255,.018);}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:24px;}}
.card{{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);border-radius:14px;
  padding:28px;position:relative;overflow:hidden;transition:border-color .25s,transform .25s,box-shadow .25s;}}
.card::before{{content:'';position:absolute;top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,#00E5FF,#6E3AFF);transform:scaleX(0);
  transform-origin:left;transition:transform .3s;}}
.card:hover{{border-color:rgba(0,229,255,.28);transform:translateY(-4px);
  box-shadow:0 20px 48px rgba(0,229,255,.08);}}
.card:hover::before{{transform:scaleX(1);}}
.icon{{font-size:1.9rem;margin-bottom:16px;}}
.name{{font-size:1.05rem;font-weight:700;color:#E8EDF5;margin-bottom:10px;}}
.desc{{font-size:.87rem;color:#8896B3;line-height:1.7;margin-bottom:18px;}}
.stack{{display:flex;flex-wrap:wrap;gap:8px;}}
.tag{{background:rgba(110,58,255,.1);border:1px solid rgba(110,58,255,.25);color:#B49EFF;
  font-size:.74rem;padding:4px 10px;border-radius:4px;font-family:'JetBrains Mono',monospace;}}
.proj-link{{display:inline-flex;align-items:center;gap:6px;margin-top:14px;
  color:#00E5FF;font-size:.8rem;text-decoration:none;font-family:'JetBrains Mono',monospace;
  border:1px solid rgba(0,229,255,.25);padding:5px 12px;border-radius:5px;transition:background .2s;}}
.proj-link:hover{{background:rgba(0,229,255,.1);}}
</style></head><body>
<div class="wrap">
  <div class="eyebrow">Selected Work</div>
  <h2 class="section-title">Featured <span>Projects</span></h2>
  <div class="grid">

    <div class="card">
      <div class="icon">&#128269;</div>
      <div class="name">Face Vault AI &mdash; Scalable Face Recognition Platform</div>
      <div class="desc">Real-time facial recognition system with WebSocket processing, GPU acceleration, and a RAG-powered chatbot for intelligent data queries. Full-stack &mdash; React frontend with live recognition monitoring dashboard.</div>
      <div class="stack">
        <span class="tag">TypeScript</span><span class="tag">React</span><span class="tag">Flask</span>
        <span class="tag">GPT-4</span><span class="tag">LangChain</span><span class="tag">FAISS</span>
        <span class="tag">MongoDB</span><span class="tag">GCP</span>
      </div>
      <a class="proj-link" href="https://github.com/007VICKY007" target="_blank">&#9889; View on GitHub</a>
    </div>

    <div class="card">
      <div class="icon">&#128179;</div>
      <div class="name">Financial Fraud Detection System</div>
      <div class="desc">LSTM-based transaction fraud detector with Pandas, NumPy, and Scikit-learn. Interactive Streamlit dashboard for real-time predictions, deployed on GCP Cloud Run with GitHub Actions CI/CD pipeline.</div>
      <div class="stack">
        <span class="tag">Python</span><span class="tag">FastAPI</span><span class="tag">TensorFlow/Keras</span>
        <span class="tag">PostgreSQL</span><span class="tag">Angular</span><span class="tag">Docker</span><span class="tag">GCP</span>
      </div>
      <a class="proj-link" href="https://github.com/007VICKY007" target="_blank">&#9889; View on GitHub</a>
    </div>

    <div class="card">
      <div class="icon">&#128737;</div>
      <div class="name">Cyber Intelligence Defense System</div>
      <div class="desc">AI-powered cybersecurity microservices platform detecting phishing, malware, ransomware, and insider attacks in real time. Anomaly detection on network traffic with automated alert mechanisms and monitoring dashboard.</div>
      <div class="stack">
        <span class="tag">Python</span><span class="tag">Flask</span><span class="tag">TensorFlow Lite</span>
        <span class="tag">Docker</span><span class="tag">GCP</span><span class="tag">GitHub Actions</span>
      </div>
      <a class="proj-link" href="https://github.com/007VICKY007" target="_blank">&#9889; View on GitHub</a>
    </div>

    <div class="card">
      <div class="icon">&#127919;</div>
      <div class="name">Techido &mdash; ML Career Guidance Platform</div>
      <div class="desc">Career recommendation web app with ML-driven personalized job matching, bcrypt-secured auth, resume upload, and dynamic CSV job filtering. Built with Flask and MongoDB for full user lifecycle management.</div>
      <div class="stack">
        <span class="tag">Python</span><span class="tag">Flask</span><span class="tag">MongoDB</span>
        <span class="tag">Machine Learning</span><span class="tag">Bcrypt</span><span class="tag">REST APIs</span>
      </div>
      <a class="proj-link" href="https://github.com/007VICKY007" target="_blank">&#9889; View on GitHub</a>
    </div>

  </div>
</div>
</body></html>""", height=860, scrolling=False)

# ─── SKILLS ───────────────────────────────────────────────────────────────────
st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
st.markdown("""
<section class="section">
  <div class="eyebrow">Tech Stack</div>
  <h2 class="section-title">Skills &amp; <span>Technologies</span></h2>
  <div class="skills-grid">
    <div>
      <div class="skill-group-title">Backend &amp; APIs</div>
      <div class="chips-row">
        <span class="chip">Python</span><span class="chip">Flask</span><span class="chip">FastAPI</span>
        <span class="chip">REST APIs</span><span class="chip">SQLAlchemy</span>
        <span class="chip">JWT / OAuth2</span><span class="chip">WebSocket</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">Frontend</div>
      <div class="chips-row">
        <span class="chip">React.js</span><span class="chip">TypeScript</span><span class="chip">Angular</span>
        <span class="chip">HTML5</span><span class="chip">Tailwind CSS</span><span class="chip">Streamlit</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">AI / LLMs / GenAI</div>
      <div class="chips-row">
        <span class="chip-accent">GPT-4</span><span class="chip-accent">LangChain</span>
        <span class="chip-accent">LangGraph</span><span class="chip-accent">RAG Pipelines</span>
        <span class="chip-accent">FAISS</span><span class="chip-accent">OpenAI API</span>
        <span class="chip-accent">Hugging Face</span><span class="chip-accent">Prompt Engineering</span>
        <span class="chip-accent">Vertex AI</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">ML Frameworks</div>
      <div class="chips-row">
        <span class="chip">TensorFlow</span><span class="chip">PyTorch</span>
        <span class="chip">Scikit-learn</span><span class="chip">Keras</span>
        <span class="chip">Pandas</span><span class="chip">NumPy</span><span class="chip">OpenCV</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">Cloud &amp; Infrastructure</div>
      <div class="chips-row">
        <span class="chip">GCP (Vertex AI, Cloud Run, GCS)</span>
        <span class="chip">Azure Database</span><span class="chip">Firebase</span>
        <span class="chip">Docker</span><span class="chip">Terraform</span>
        <span class="chip">GitHub Actions</span><span class="chip">CI/CD Pipelines</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">Databases</div>
      <div class="chips-row">
        <span class="chip">PostgreSQL</span><span class="chip">MySQL</span>
        <span class="chip">MongoDB</span><span class="chip">FAISS (Vector DB)</span>
      </div>
    </div>
    <div>
      <div class="skill-group-title">Languages</div>
      <div class="chips-row">
        <span class="chip">Python</span><span class="chip">TypeScript</span>
        <span class="chip">JavaScript</span><span class="chip">Java</span>
        <span class="chip">C#</span><span class="chip">SQL</span>
      </div>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# ─── ACHIEVEMENTS & CERTIFICATIONS ────────────────────────────────────────────
st.markdown("""
<section class="section section-alt">
  <div class="eyebrow">Recognition &amp; Learning</div>
  <h2 class="section-title">Achievements &amp; <span>Certifications</span></h2>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1], gap="large")
with col1:
    st.markdown("""
    <div style="margin-bottom:12px;font-size:.78rem;font-family:'JetBrains Mono',monospace;color:#5A6880;letter-spacing:.14em;text-transform:uppercase">Hackathons &amp; Competitions</div>
    <div class="ach-list">
      <div class="ach-item">
        <div class="ach-icon">&#129351;</div>
        <div class="ach-text"><strong style="color:#E8EDF5">1st Place Winner</strong><br>Drestien Event &mdash; Saveetha Engineering College, Chennai</div>
      </div>
      <div class="ach-item">
        <div class="ach-icon">&#127775;</div>
        <div class="ach-text"><strong style="color:#E8EDF5">Finalist &mdash; Top 17 Teams Nationally</strong><br>Kochi Hackathon &mdash; Netstrum Company, Kerala</div>
      </div>
      <div class="ach-item">
        <div class="ach-icon">&#11088;</div>
        <div class="ach-text"><strong style="color:#E8EDF5">Shortlisted Top 25</strong><br>Kanam2k24 &mdash; DR.NGP College of Engineering, Coimbatore</div>
      </div>
      <div class="ach-item">
        <div class="ach-icon">&#127807;</div>
        <div class="ach-text"><strong style="color:#E8EDF5">SAP Hack Fest Participant</strong><br>Theme: Harnessing Renewable Energy &mdash; SSN College</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="margin-bottom:12px;font-size:.78rem;font-family:'JetBrains Mono',monospace;color:#5A6880;letter-spacing:.14em;text-transform:uppercase">Certifications</div>
    <div class="cert-grid" style="grid-template-columns:1fr">
      <div class="cert-card">
        <div class="cert-icon">&#129504;</div>
        <div><div class="cert-name">Deep Learning Specialization</div><div class="cert-issuer">DeepLearning.AI &middot; Coursera</div></div>
      </div>
      <div class="cert-card">
        <div class="cert-icon">&#129302;</div>
        <div><div class="cert-name">Machine Learning with Python</div><div class="cert-issuer">Coursera</div></div>
      </div>
      <div class="cert-card">
        <div class="cert-icon">&#9729;&#65039;</div>
        <div><div class="cert-name">AWS Cloud Quest</div><div class="cert-issuer">Amazon Web Services</div></div>
      </div>
      <div class="cert-card">
        <div class="cert-icon">&#128295;</div>
        <div><div class="cert-name">Google IT Professional Certificate</div><div class="cert-issuer">Google &middot; Coursera</div></div>
      </div>
      <div class="cert-card">
        <div class="cert-icon">&#128161;</div>
        <div><div class="cert-name">AI Fundamentals</div><div class="cert-issuer">IBM SkillBuild</div></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</section>", unsafe_allow_html=True)

# ─── EDUCATION ────────────────────────────────────────────────────────────────
st.markdown("""
<section class="section">
  <div class="eyebrow">Academic Background</div>
  <h2 class="section-title">Education</h2>
  <div class="edu-grid">
    <div class="edu-card">
      <div class="edu-deg">B.Tech &mdash; Artificial Intelligence &amp; Data Science</div>
      <div class="edu-inst">Sri Eshwar College of Engineering</div>
      <div class="edu-meta">
        <span class="edu-pill">2023 &ndash; 2026</span>
        <span class="edu-pill">CGPA 8.2</span>
      </div>
    </div>
    <div class="edu-card">
      <div class="edu-deg">Diploma &mdash; Computer Science</div>
      <div class="edu-inst">Alagappa Govt Polytechnic College</div>
      <div class="edu-meta">
        <span class="edu-pill">2020 &ndash; 2023</span>
        <span class="edu-pill">84.7%</span>
      </div>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# ─── CONTACT ──────────────────────────────────────────────────────────────────
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown("""
<section class="section section-alt">
  <div class="contact-wrap">
    <div class="eyebrow" style="margin-bottom:16px">Let's Connect</div>
    <h2 class="section-title" style="margin-bottom:16px">Ready to <span>Build Together?</span></h2>
    <p style="color:#8896B3;font-size:.95rem;line-height:1.7;max-width:480px;margin:0 auto">
      I'm actively looking for full-stack or AI engineering roles where I can ship impactful products. Let's talk.
    </p>
    <div class="contact-links">
      <a class="contact-link" href="mailto:vigneshpandiya21@gmail.com">&#128231; vigneshpandiya21@gmail.com</a>
      <a class="contact-link" href="tel:+918428984290">&#128241; +91 84289 84290</a>
      <a class="contact-link" href="https://github.com/007VICKY007" target="_blank">&#9889; GitHub</a>
      <a class="contact-link" href="https://www.linkedin.com/in/vignesh-pandiya-g-099b30296/" target="_blank">&#128188; LinkedIn</a>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<footer style="text-align:center;padding:32px 24px;border-top:1px solid rgba(255,255,255,.06);
  color:#3A4560;font-size:.8rem;font-family:'JetBrains Mono',monospace;">
  Built by Vignesh Pandiya G &middot; Python &middot; Streamlit &middot; 2025
</footer>
""", unsafe_allow_html=True)
