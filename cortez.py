
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Andrewnil C. Cortez | Garage Journal",
    page_icon="🏍️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

def show_image(filename, caption=None):
    path = IMAGE_DIR / filename
    if path.exists():
        st.image(str(path), caption=caption, use_container_width=True)
    else:
        st.caption(f"[ Add image: {filename} ]")

# -------------------- DESIGN --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800;900&family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&display=swap');

.stApp {
    background: #eee9dc;
    color: #202020;
}

header {visibility: hidden;}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Barlow Condensed', sans-serif !important;
    color: #202020 !important;
    text-transform: uppercase;
}

p, li, label {
    font-family: 'DM Sans', sans-serif;
    color: #383838;
    line-height: 1.8;
}

[data-testid="stSidebar"] {
    background: #202020;
}

[data-testid="stSidebar"] * {
    color: #eee9dc !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-family: 'DM Mono', monospace;
}

.stRadio > label {
    color: #eee9dc !important;
}

.brand {
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    letter-spacing: 3px;
    color: #bd352c;
    font-weight: bold;
}

.topline {
    border-top: 4px solid #202020;
    border-bottom: 1px solid #202020;
    padding: 12px 0;
    margin-bottom: 35px;
    display: flex;
    justify-content: space-between;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
}

.cover {
    background: #202020;
    color: #eee9dc;
    padding: 48px 38px;
    position: relative;
    border-left: 10px solid #bd352c;
    margin-bottom: 30px;
}

.cover small {
    color: #e66b5e;
    font-family: 'DM Mono', monospace;
    letter-spacing: 3px;
}

.cover h1 {
    color: #eee9dc !important;
    font-size: clamp(48px, 8vw, 90px);
    line-height: .95;
    margin: 20px 0;
}

.cover p {
    color: #d2cfc5;
    max-width: 570px;
}

.big-number {
    font-family: 'Barlow Condensed', sans-serif;
    color: #bd352c;
    font-size: 80px;
    font-weight: 900;
    line-height: 1;
}

.red-label {
    color: #bd352c;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: bold;
}

.paper-box {
    border-top: 2px solid #202020;
    border-bottom: 1px solid #aaa397;
    padding: 22px 0;
    margin: 12px 0;
}

.stButton > button {
    background: #bd352c;
    color: white;
    border: none;
    border-radius: 0;
}

.stButton > button:hover {
    background: #202020;
    color: white;
}

hr {
    border-color: #aaa397;
}

.caption-text {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    color: #777064;
}

</style>
""", unsafe_allow_html=True)

# -------------------- TOP BRAND --------------------
st.markdown("""
<div class="topline">
    <span>AC / GARAGE JOURNAL</span>
    <span>MECHANICS • MACHINES • MOVEMENT</span>
    <span>VOL. 01 — NEMSU</span>
</div>
""", unsafe_allow_html=True)

# -------------------- NAVIGATION --------------------
pages = [
    "Cover",
    "The Owner",
    "Education",
    "Workshop",
    "Engineering",
    "Next Chapter"
]

page = st.radio(
    "EXPLORE THE JOURNAL",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")

# -------------------- COVER --------------------
if page == "Cover":

    left, right = st.columns([1.5, 1], gap="large")

    with left:
        st.markdown("""
        <div class="brand">PERSONAL PROFILE / 001</div>
        <div class="cover">
            <small>THE GARAGE JOURNAL PRESENTS</small>
            <h1>ANDREWNIL<br>C. CORTEZ</h1>
            <p>
                A personal collection of interests, education,
                mechanical curiosity, and the passion for
                understanding how machines work.
            </p>
            <br>
            <small>BUILT ON CURIOSITY. DRIVEN BY LEARNING.</small>
        </div>
        """, unsafe_allow_html=True)

    with right:
        show_image("profile.jpg", "THE OWNER — ANDREWNIL C. CORTEZ")

    st.markdown("## A DIFFERENT KIND OF PERSONAL JOURNEY")
    st.write("""
    Some people enjoy discovering stories through books, while others
    enjoy exploring the world through machines. My interest in repairing
    motor scooters gives me the opportunity to understand mechanical
    parts, learn practical skills, and appreciate how different systems
    work together.
    """)

    st.markdown("---")
    st.markdown('<div class="red-label">INSIDE THIS JOURNAL</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown('<div class="big-number">01</div>', unsafe_allow_html=True)
        st.markdown("**PERSONAL PROFILE**")
        st.caption("The person behind the portfolio.")

    with c2:
        st.markdown('<div class="big-number">02</div>', unsafe_allow_html=True)
        st.markdown("**THE WORKSHOP**")
        st.caption("An interest in motor scooter repair.")

    with c3:
        st.markdown('<div class="big-number">03</div>', unsafe_allow_html=True)
        st.markdown("**ENGINEERING**")
        st.caption("Understanding machines and technology.")

# -------------------- THE OWNER --------------------
elif page == "The Owner":

    st.markdown('<div class="red-label">CHAPTER 01 / PERSONAL PROFILE</div>', unsafe_allow_html=True)
    st.title("The Person Behind the Tools")
    st.markdown("---")

    left, right = st.columns([1, 1.3], gap="large")

    with left:
        show_image("profile.jpg", "Andrewnil C. Cortez")

    with right:
        st.markdown('<div class="big-number">AC.</div>', unsafe_allow_html=True)
        st.subheader("A Little About Me")
        st.write("""
        Hello! I am **Andrewnil C. Cortez**. I have an interest in
        repairing motor scooters and learning about the different
        components that make them function.

        I enjoy understanding how machines operate, identifying
        mechanical problems, and discovering how things can be
        maintained and improved. I believe that learning practical
        skills and gaining knowledge are important parts of personal growth.
        """)

    st.markdown("---")
    st.markdown("### PERSONAL DETAILS")

    st.markdown("""
    <div class="paper-box">
        <span class="caption-text">FULL NAME</span>
        <h2>ANDREWNIL C. CORTEZ</h2>
    </div>
    <div class="paper-box">
        <span class="caption-text">MAIN INTEREST</span>
        <h2>MOTOR SCOOTER REPAIR</h2>
    </div>
    <div class="paper-box">
        <span class="caption-text">COLLEGE</span>
        <h2>NORTH EASTERN MINDANAO STATE UNIVERSITY</h2>
    </div>
    """, unsafe_allow_html=True)

# -------------------- EDUCATION --------------------
elif page == "Education":

    st.markdown('<div class="red-label">CHAPTER 02 / ACADEMIC RECORD</div>', unsafe_allow_html=True)
    st.title("The Learning Journey")
    st.write("Every institution is another chapter in building knowledge and experience.")
    st.markdown("---")

    st.markdown("### 01 — SENIOR HIGH SCHOOL")
    left, right = st.columns([1.2, 1])

    with left:
        st.markdown('<div class="big-number">SVP</div>', unsafe_allow_html=True)
        st.header("Saint Vincent de Paul Diocesan College")
        st.write("""
        My senior high school years at Saint Vincent de Paul Diocesan
        College were part of an important stage in my education.
        This experience helped prepare me for higher education and
        the responsibilities that come with continuing my studies.
        """)

    with right:
        show_image("school.jpg", "Senior High School")

    st.markdown("---")
    st.markdown("### 02 — COLLEGE")
    left, right = st.columns([1, 1.2])

    with left:
        show_image("college.jpg", "North Eastern Mindanao State University")

    with right:
        st.markdown('<div class="big-number">NEMSU</div>', unsafe_allow_html=True)
        st.header("North Eastern Mindanao State University")
        st.write("""
        NEMSU is the next stage of my academic journey. College gives
        me the opportunity to strengthen my knowledge, develop new
        abilities, and prepare for future opportunities.
        """)

# -------------------- WORKSHOP --------------------
elif page == "Workshop":

    st.markdown('<div class="red-label">CHAPTER 03 / HANDS-ON INTEREST</div>', unsafe_allow_html=True)
    st.title("Inside the Workshop")
    st.write("A closer look at my interest in motor scooter repair.")
    st.markdown("---")

    show_image("scooter.jpg", "MOTOR SCOOTERS — MAINTENANCE AND MECHANICAL SYSTEMS")

    st.markdown("## Understanding What Makes It Move")
    st.write("""
    Motor scooters are made up of different systems that work together.
    My interest in repairing them encourages me to learn about their
    components, understand how problems happen, and appreciate the
    importance of regular maintenance.
    """)

    st.markdown("---")
    st.markdown("### THE MACHINE / COMPONENT NOTES")

    components = [
        ("01", "ENGINE", "Produces the power that allows the scooter to move."),
        ("02", "TRANSMISSION", "Transfers engine power to the rear wheel."),
        ("03", "BRAKING SYSTEM", "Helps control speed and safely stop the vehicle."),
        ("04", "ELECTRICAL SYSTEM", "Supports the ignition, lights, starter, and other electrical components."),
        ("05", "SUSPENSION", "Helps absorb road impacts and improve stability.")
    ]

    for number, name, description in components:
        st.markdown(f"""
        <div class="paper-box">
            <span class="red-label">{number} / COMPONENT</span>
            <h2>{name}</h2>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

# -------------------- ENGINEERING --------------------
elif page == "Engineering":

    st.markdown('<div class="red-label">CHAPTER 04 / TECHNICAL INTEREST</div>', unsafe_allow_html=True)
    st.title("The Engineering Perspective")
    st.markdown("---")

    left, right = st.columns([1.2, 1], gap="large")

    with left:
        st.markdown('<div class="big-number">ME.</div>', unsafe_allow_html=True)
        st.header("Mechanical Engineering")
        st.write("""
        Mechanical Engineering is a field that focuses on the design,
        development, operation, and improvement of machines and mechanical
        systems.

        It combines mathematics, science, creativity, and problem-solving
        to develop useful technologies. My interest in scooter repair
        connects with this field because both involve understanding
        mechanical components and how systems work together.
        """)

    with right:
        show_image("engineering.jpg", "MECHANICAL ENGINEERING")

    st.markdown("---")
    st.markdown("### TECHNICAL AREAS")

    st.markdown("""
    <div class="paper-box">
        <span class="red-label">FIELD 01</span>
        <h2>ENGINE DESIGN</h2>
        <p>Understanding the parts, processes, and principles behind engines and power generation.</p>
    </div>
    <div class="paper-box">
        <span class="red-label">FIELD 02</span>
        <h2>MACHINE DESIGN</h2>
        <p>Learning how mechanical parts are created and assembled to perform specific functions.</p>
    </div>
    <div class="paper-box">
        <span class="red-label">FIELD 03</span>
        <h2>THERMODYNAMICS</h2>
        <p>Studying heat, energy, and their relationship with engines and mechanical systems.</p>
    </div>
    <div class="paper-box">
        <span class="red-label">FIELD 04</span>
        <h2>MANUFACTURING</h2>
        <p>Exploring the materials, tools, and processes used to produce mechanical components.</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------- NEXT CHAPTER --------------------
elif page == "Next Chapter":

    st.markdown('<div class="red-label">CHAPTER 05 / LOOKING FORWARD</div>', unsafe_allow_html=True)
    st.title("The Next Chapter")
    st.markdown("---")

    left, right = st.columns([1.2, 1], gap="large")

    with left:
        st.header("Learning Never Stops")
        st.write("""
        My goal is to continue developing my knowledge and practical
        understanding of mechanical systems. I want to learn more about
        motor scooter maintenance, improve my technical abilities, and
        explore how engineering can be applied to everyday situations.

        Every new skill and experience is an opportunity to grow.
        """)

        st.markdown("### PERSONAL PRINCIPLES")
        st.markdown("""
        **CURIOSITY** — Understand how things work.

        **PATIENCE** — Take time to solve problems properly.

        **PRACTICE** — Develop skills through experience.

        **PROGRESS** — Keep learning and improving.
        """)

    with right:
        show_image("future.jpg", "LOOKING AHEAD")

    st.markdown("---")
    st.markdown("""
    <div class="cover">
        <small>END OF JOURNAL / BEGINNING OF SOMETHING NEW</small>
        <h1>KEEP<br>BUILDING.</h1>
        <p>Stay curious. Keep learning. Understand the machine.</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown("""
<div style="text-align:center; padding:25px 0;">
    <div class="brand">AC / GARAGE JOURNAL</div>
    <h2 style="font-size:30px;">ANDREWNIL C. CORTEZ</h2>
    <div class="caption-text">PERSONAL PORTFOLIO • NEMSU • 2026</div>
</div>
""", unsafe_allow_html=True)
