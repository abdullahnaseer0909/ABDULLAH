import streamlit as st
import time

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="💖 My Love – Kanwal 💖",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Global CSS (Black & Red theme + animations + hover effects) ────────────────
st.markdown("""
<style>
/* ── Import fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Dancing+Script:wght@500;700&display=swap');

/* ── Root variables ── */
:root {
    --red:        #C0002A;
    --deep-red:   #7A0019;
    --bright-red: #FF1744;
    --black:      #0A0A0A;
    --dark:       #111111;
    --card-bg:    #1A0008;
    --gold:       #D4AF37;
    --white:      #F5E6E8;
}

/* ── Base ── */
html, body, [class*="css"] {
    background-color: var(--black) !important;
    color: var(--white) !important;
    font-family: 'Playfair Display', serif;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1A0008 0%, #0A0A0A 100%) !important;
    border-right: 2px solid var(--red);
}
[data-testid="stSidebar"] * { color: var(--white) !important; }
[data-testid="stSidebar"] .stRadio label {
    font-family: 'Dancing Script', cursive;
    font-size: 1.2rem;
    padding: 6px 10px;
    border-radius: 8px;
    transition: background 0.3s, color 0.3s;
    cursor: pointer;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: var(--red);
    color: #fff !important;
}

/* ── Hide default streamlit elements ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Heartbeat animation ── */
@keyframes heartbeat {
    0%,100% { transform: scale(1); }
    14%      { transform: scale(1.3); }
    28%      { transform: scale(1); }
    42%      { transform: scale(1.2); }
    70%      { transform: scale(1); }
}
@keyframes float {
    0%,100% { transform: translateY(0px); }
    50%      { transform: translateY(-18px); }
}
@keyframes fadeInUp {
    from { opacity:0; transform:translateY(40px); }
    to   { opacity:1; transform:translateY(0); }
}
@keyframes shimmer {
    0%   { background-position: -400px 0; }
    100% { background-position:  400px 0; }
}
@keyframes pulse-border {
    0%,100% { box-shadow: 0 0 0 0 rgba(192,0,42,0.7); }
    50%      { box-shadow: 0 0 0 15px rgba(192,0,42,0); }
}
@keyframes sparkle {
    0%,100% { opacity:1; transform: scale(1) rotate(0deg); }
    50%      { opacity:0.5; transform: scale(1.5) rotate(180deg); }
}
@keyframes rain-heart {
    0%   { top:-10%; opacity:1; }
    100% { top:110%; opacity:0; }
}
@keyframes glow {
    0%,100% { text-shadow: 0 0 10px #C0002A, 0 0 20px #C0002A; }
    50%      { text-shadow: 0 0 30px #FF1744, 0 0 60px #FF1744, 0 0 80px #D4AF37; }
}

/* ── Hero section ── */
.hero {
    text-align: center;
    padding: 60px 20px 40px;
    animation: fadeInUp 1.2s ease;
    position: relative;
}
.hero-title {
    font-family: 'Cinzel Decorative', cursive;
    font-size: clamp(2.2rem, 6vw, 4.5rem);
    color: var(--red);
    animation: glow 3s ease-in-out infinite;
    line-height: 1.2;
    margin-bottom: 10px;
}
.hero-subtitle {
    font-family: 'Dancing Script', cursive;
    font-size: clamp(1.4rem, 3vw, 2.2rem);
    color: var(--gold);
    animation: float 4s ease-in-out infinite;
    display: inline-block;
}
.big-heart {
    font-size: 5rem;
    animation: heartbeat 1.5s ease-in-out infinite;
    display: inline-block;
    filter: drop-shadow(0 0 20px #FF1744);
}

/* ── Cards ── */
.love-card {
    background: linear-gradient(135deg, var(--card-bg) 0%, #200010 100%);
    border: 1px solid var(--red);
    border-radius: 18px;
    padding: 32px 28px;
    margin: 18px 0;
    transition: transform 0.3s, box-shadow 0.3s, border-color 0.3s;
    animation: fadeInUp 0.9s ease;
    animation: pulse-border 2.5s infinite;
}
.love-card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 20px 50px rgba(192,0,42,0.5);
    border-color: var(--bright-red);
}
.love-card h3 {
    font-family: 'Cinzel Decorative', cursive;
    color: var(--red);
    font-size: 1.4rem;
    margin-bottom: 14px;
}
.love-card p {
    font-size: 1.05rem;
    line-height: 1.85;
    color: #E8C5C8;
}

/* ── Quote box ── */
.quote-box {
    background: linear-gradient(135deg, #1A0008, #2A000F);
    border-left: 5px solid var(--red);
    border-radius: 0 14px 14px 0;
    padding: 24px 28px;
    margin: 20px 0;
    font-family: 'Dancing Script', cursive;
    font-size: 1.5rem;
    color: var(--gold);
    animation: fadeInUp 1s ease;
    transition: box-shadow 0.3s;
}
.quote-box:hover {
    box-shadow: -6px 0 30px rgba(212,175,55,0.4);
}

/* ── Shimmer button ── */
.shimmer-btn {
    display: inline-block;
    background: linear-gradient(90deg, var(--deep-red), var(--red), #FF4D6D, var(--red), var(--deep-red));
    background-size: 400px 100%;
    animation: shimmer 2.5s linear infinite;
    border: none;
    color: #fff;
    font-family: 'Dancing Script', cursive;
    font-size: 1.3rem;
    padding: 14px 38px;
    border-radius: 50px;
    cursor: pointer;
    margin: 10px;
    text-decoration: none;
    transition: transform 0.2s;
}
.shimmer-btn:hover { transform: scale(1.08); }

/* ── Floating hearts background ── */
.heart-rain { position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0; overflow:hidden; }
.heart-rain span {
    position:absolute;
    top:-10%;
    font-size:1.4rem;
    opacity:0.12;
    animation: rain-heart linear infinite;
}

/* ── Reason badge ── */
.reason-badge {
    background: linear-gradient(135deg, var(--deep-red), var(--card-bg));
    border: 1px solid var(--red);
    border-radius: 50px;
    padding: 10px 22px;
    display: inline-block;
    margin: 8px 6px;
    font-family: 'Dancing Script', cursive;
    font-size: 1.1rem;
    color: var(--white);
    transition: background 0.3s, transform 0.25s, box-shadow 0.3s;
}
.reason-badge:hover {
    background: linear-gradient(135deg, var(--red), var(--bright-red));
    transform: scale(1.1) rotate(-2deg);
    box-shadow: 0 6px 20px rgba(255,23,68,0.45);
}

/* ── Timeline ── */
.timeline-item {
    display: flex;
    gap: 20px;
    padding: 20px 0;
    border-left: 3px solid var(--red);
    margin-left: 20px;
    padding-left: 28px;
    position: relative;
    animation: fadeInUp 0.8s ease;
}
.timeline-item::before {
    content: '❤️';
    position: absolute;
    left: -14px;
    top: 22px;
    background: var(--black);
    animation: heartbeat 1.8s ease-in-out infinite;
}
.timeline-item .tl-text { color: #E8C5C8; line-height:1.8; }
.timeline-item .tl-date {
    font-family:'Cinzel Decorative', cursive;
    color: var(--gold);
    font-size:0.85rem;
    white-space:nowrap;
    min-width:90px;
}

/* ── Stars / sparkle ── */
.sparkle {
    display:inline-block;
    animation: sparkle 2s ease-in-out infinite;
}
.sparkle:nth-child(2) { animation-delay:0.4s; }
.sparkle:nth-child(3) { animation-delay:0.8s; }

/* ── Poem section ── */
.poem-line {
    font-family:'Dancing Script', cursive;
    font-size:1.35rem;
    color:#E8C5C8;
    line-height:2.2;
    transition: color 0.3s, transform 0.3s;
    cursor: default;
}
.poem-line:hover { color: var(--bright-red); transform: translateX(12px); }

/* ── Divider ── */
.love-divider {
    text-align:center;
    padding:14px 0;
    color: var(--red);
    font-size:1.6rem;
    letter-spacing:8px;
    animation: glow 3s ease-in-out infinite;
}

/* ── Scroll progress bar ── */
.stProgress > div > div { background: linear-gradient(90deg, var(--deep-red), var(--bright-red)) !important; }

/* ── Section header ── */
.section-header {
    font-family:'Cinzel Decorative', cursive;
    color: var(--red);
    font-size:2rem;
    text-align:center;
    animation: glow 3s ease-in-out infinite;
    margin-bottom:10px;
}

/* ── Promise card ── */
.promise-card {
    background: linear-gradient(135deg, #150005, #200010);
    border: 1px solid var(--gold);
    border-radius:14px;
    padding:22px 26px;
    margin:12px 0;
    transition: box-shadow 0.3s, transform 0.3s;
}
.promise-card:hover {
    box-shadow: 0 0 30px rgba(212,175,55,0.35);
    transform: translateY(-5px);
}
.promise-card p { color:#E8C5C8; line-height:1.85; }
.promise-num {
    font-family:'Cinzel Decorative',cursive;
    color:var(--gold);
    font-size:1.1rem;
}
</style>

<!-- Floating hearts in background -->
<div class="heart-rain">
  <span style="left:5%;  animation-duration:8s;  animation-delay:0s;">💕</span>
  <span style="left:15%; animation-duration:10s; animation-delay:1s;">❤️</span>
  <span style="left:25%; animation-duration:7s;  animation-delay:2s;">💖</span>
  <span style="left:35%; animation-duration:9s;  animation-delay:0.5s;">💗</span>
  <span style="left:45%; animation-duration:11s; animation-delay:3s;">💓</span>
  <span style="left:55%; animation-duration:8s;  animation-delay:1.5s;">💘</span>
  <span style="left:65%; animation-duration:10s; animation-delay:2.5s;">💝</span>
  <span style="left:75%; animation-duration:7s;  animation-delay:0.8s;">❤️</span>
  <span style="left:85%; animation-duration:9s;  animation-delay:4s;">💕</span>
  <span style="left:92%; animation-duration:8s;  animation-delay:1.2s;">💖</span>
</div>
""", unsafe_allow_html=True)


# ─── Sidebar Navigation ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:20px 0 10px;'>
        <div style='font-size:3rem; animation: heartbeat 1.5s ease-in-out infinite; display:inline-block;
                    filter:drop-shadow(0 0 10px #FF1744);'>❤️</div>
        <div style='font-family:"Cinzel Decorative",cursive; color:#C0002A; font-size:1.1rem; margin-top:8px;'>
            My Love
        </div>
        <div style='font-family:"Dancing Script",cursive; color:#D4AF37; font-size:1.5rem;'>
            Kanwal
        </div>
    </div>
    <hr style='border-color:#C0002A; margin:10px 0 20px;'/>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["🏠 Home — Our Love",
         "💌 Love Letters",
         "📖 Our Story",
         "🌹 Promises & Vows",
         "💫 Why I Love You"],
        label_visibility="collapsed",
    )

    st.markdown("""
    <hr style='border-color:#C0002A; margin:20px 0 10px;'/>
    <div style='text-align:center; font-family:"Dancing Script",cursive; color:#E8C5C8;
                font-size:0.95rem; line-height:1.8; padding-bottom:10px;'>
        Made with ❤️<br>only for<br>
        <span style='color:#D4AF37; font-size:1.2rem;'>Kanwal</span>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 1 — HOME
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home — Our Love":

    st.markdown("""
    <div class='hero'>
        <div class='big-heart'>❤️</div>
        <div class='hero-title'>My Dearest Kanwal</div>
        <div class='hero-subtitle'>The Queen of My Heart &amp; The Melody of My Soul</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class='love-card'>
            <h3>💖 You Are My Everything</h3>
            <p>
            My darling Kanwal, in this vast and beautiful universe, you are the most 
            precious star that ever shined upon my life. Every single morning I wake up, 
            my first thought is <em>you</em> — your smile, your laughter, your voice 
            that feels like a love song written just for me. You are not just my love, 
            you are my <strong style='color:#FF1744;'>home</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='love-card'>
            <h3>🌹 My Heart Belongs to You</h3>
            <p>
            O Kanwal, you walked into my world and painted it in shades of red and gold 
            that I never knew existed. Before you, my days were ordinary — but you, my 
            love, made every ordinary moment extraordinary. Your love is the greatest 
            treasure I have ever been gifted, and I will <strong style='color:#FF1744;'>
            guard it with every heartbeat</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box'>
        "You are my today and all of my tomorrows, my Kanwal — 
         the reason my heart knows how to beat." 💘
    </div>
    """, unsafe_allow_html=True)

    col3, col4, col5 = st.columns(3)
    with col3:
        st.markdown("""
        <div class='love-card' style='text-align:center;'>
            <div style='font-size:3rem;'>💫</div>
            <h3>My Star</h3>
            <p>You shine brighter than a thousand stars combined. My beautiful Kanwal.</p>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class='love-card' style='text-align:center;'>
            <div style='font-size:3rem;'>🌹</div>
            <h3>My Rose</h3>
            <p>Delicate, breathtaking, and impossible to look away from — just like you.</p>
        </div>
        """, unsafe_allow_html=True)
    with col5:
        st.markdown("""
        <div class='love-card' style='text-align:center;'>
            <div style='font-size:3rem;'>🔥</div>
            <h3>My Fire</h3>
            <p>Your love warms the coldest corners of my heart and keeps me alive.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <br><div style='text-align:center;'>
        <span class='sparkle'>✨</span>
        <span style='font-family:"Dancing Script",cursive; color:#D4AF37; font-size:1.6rem; 
                     margin:0 16px;'>
            Kanwal, You Are My Reason To Smile Every Day
        </span>
        <span class='sparkle'>✨</span>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 2 — LOVE LETTERS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "💌 Love Letters":

    st.markdown("<div class='section-header'>💌 Letters From My Heart</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-family:\"Dancing Script\",cursive; "
                "color:#D4AF37; font-size:1.3rem;'>Words written in the ink of my love for you, Kanwal</p>",
                unsafe_allow_html=True)
    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    # Letter 1
    st.markdown("""
    <div class='love-card'>
        <h3>💌 Letter One — The Day I Realized</h3>
        <p>
        My sweetest Kanwal,<br><br>
        There was a moment — a single, breathtaking moment — when I looked at you 
        and my entire world went quiet. It was as if the universe paused just to 
        whisper to my soul: <em>"She is the one."</em> And from that moment forward, 
        every path I walked led me back to thoughts of you. You are not just someone 
        I love, Kanwal — you are someone I <strong style='color:#FF1744;'>need</strong>, 
        someone who makes life feel like the most beautiful poem ever written.<br><br>
        You have this magical way of making even silence feel like a warm embrace. 
        When I am with you, I am home. When I am away from you, I am counting every 
        second until I see your face again. My love for you, my darling, is not just 
        a feeling — it is a <strong style='color:#D4AF37;'>force of nature</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Letter 2
    st.markdown("""
    <div class='love-card'>
        <h3>💌 Letter Two — On Your Smile</h3>
        <p>
        Dearest Kanwal, my love, my life,<br><br>
        If I could collect all the beautiful things in this world — the sunrise over 
        mountains, the first rains of spring, the softness of moonlight — none of them 
        would come close to the beauty of your smile. When you smile, Kanwal, I see 
        entire galaxies being born. Your smile is my favorite place in the universe, 
        and I would cross every ocean, climb every mountain, and walk through every 
        storm just to see it.<br><br>
        You make my heart brave, my love. You make me believe that I am capable of 
        anything — because I have <strong style='color:#FF1744;'>you</strong> by my side. 
        Thank you for smiling at me, my jaan, my Kanwal. That smile is my greatest 
        treasure in this world.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box'>
        "If I had a flower for every time I thought of you, Kanwal — 
         I could walk in my garden forever." 🌹💖
    </div>
    """, unsafe_allow_html=True)

    # Poem
    st.markdown("<div class='section-header' style='font-size:1.5rem; margin-top:30px;'>🖊️ A Poem for Kanwal</div>",
                unsafe_allow_html=True)

    poem_lines = [
        "In the dark of night, you are my only light, 🌙",
        "My heart calls your name from morning till night, 🌅",
        "Kanwal, my love, you are my everything true, 💫",
        "Every beat of my heart beats only for you, ❤️",
        "Your eyes are the stars that guide me through, ✨",
        "My world is complete when I am close to you, 🌹",
        "I love you today, tomorrow, and every day new, 💖",
        "My darling Kanwal — forever, I love only you. 🔥",
    ]
    for line in poem_lines:
        st.markdown(f"<div class='poem-line'>{line}</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 3 — OUR STORY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📖 Our Story":

    st.markdown("<div class='section-header'>📖 Our Beautiful Love Story</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-family:\"Dancing Script\",cursive; "
                "color:#D4AF37; font-size:1.3rem;'>A story written by fate, sealed with love</p>",
                unsafe_allow_html=True)
    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    timeline_items = [
        ("Chapter One", "The Beginning", 
         "The universe conspired to bring two souls together — yours and mine. "
         "I still remember the first time I felt your presence, Kanwal, like a warm "
         "glow that lit up everything around it. From that very first moment, "
         "something deep inside me whispered: <em>she is extraordinary.</em>"),
        ("Chapter Two", "Falling Deeper",
         "Every conversation with you, my love, felt like discovering a new world. "
         "Your words were poetry, your laughter was music, and your kindness was "
         "the most beautiful thing I had ever witnessed. I did not just fall in love "
         "with you, Kanwal — I fell in love with <strong style='color:#FF1744;'>every single thing about you.</strong>"),
        ("Chapter Three", "Knowing It Was You",
         "There came a day when I realized without any doubt — you are the one. "
         "Not just someone I like, not just someone I admire — but the person my "
         "heart had been searching for across every lifetime. You, Kanwal, are my "
         "destiny. My soul recognized yours before my mind even understood why."),
        ("Chapter Four", "Today & Always",
         "Today I stand here with a heart so full of love for you that words feel "
         "insufficient. You are my present and my future, my dream and my reality. "
         "Every day with you is a gift, and I cherish you more than you will ever "
         "know, my dearest Kanwal. This story — <em>our story</em> — is my favorite "
         "one ever told."),
    ]

    for chapter, title, text in timeline_items:
        st.markdown(f"""
        <div class='timeline-item'>
            <div>
                <div class='tl-date'>{chapter}</div>
                <div style='font-family:"Cinzel Decorative",cursive; color:#C0002A; 
                            font-size:1.1rem; margin-bottom:8px;'>{title}</div>
                <div class='tl-text'>{text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box' style='margin-top:30px;'>
        "Our love story is my absolute favorite — 
         because it stars you, my Kanwal." 💘📖
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='love-card' style='text-align:center; margin-top:20px;'>
        <h3>💑 Us, Forever</h3>
        <p>
        Kanwal, my love, I want to write a thousand more chapters of this story — 
        all of them with you. I want to grow old beside you, laugh with you, dream 
        with you, and love you more fiercely with every passing day. Our story is 
        not just beautiful — it is the most <strong style='color:#FF1744;'>precious 
        thing in my life</strong>. And I will protect it, nurture it, and treasure 
        it for as long as I live.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 4 — PROMISES & VOWS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🌹 Promises & Vows":

    st.markdown("<div class='section-header'>🌹 My Promises to You, Kanwal</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-family:\"Dancing Script\",cursive; "
                "color:#D4AF37; font-size:1.3rem;'>Sworn from my heart, sealed with eternal love</p>",
                unsafe_allow_html=True)
    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    promises = [
        ("01", "I Promise to Love You Unconditionally",
         "My dearest Kanwal, I promise to love you on your best days when everything "
         "is bright and beautiful — and even more on your hard days when the world "
         "feels heavy. My love for you is not seasonal; it is eternal, unwavering, "
         "and completely unconditional. You will never have to earn my love — you "
         "already have all of it, forever."),
        ("02", "I Promise to Be Your Safe Place",
         "I promise that in my arms, in my heart, and in my life — you will always "
         "find safety and warmth, my love. Whenever the world feels too loud, too "
         "cold, or too cruel, come to me, Kanwal. I will be your shelter, your peace, "
         "and your softest landing every single time."),
        ("03", "I Promise to Choose You Every Day",
         "Love is not just a feeling — it is a choice. And I promise you, my darling "
         "Kanwal, that I will choose you every morning when I wake up, every evening "
         "when the stars come out, and every moment in between. You will never "
         "question whether I am here — because I will show you, every single day."),
        ("04", "I Promise to Never Stop Cherishing You",
         "The world may change, seasons may turn, years may fly — but I promise you "
         "this, Kanwal: I will never stop marveling at how extraordinary you are. "
         "I will never take your presence for granted. You are a miracle, and I will "
         "treat you like one, for every remaining day of my life."),
        ("05", "I Promise You a Love That Lasts Forever",
         "My love for you, Kanwal, is not for today or tomorrow — it is for every "
         "lifetime that follows this one. I promise you a love so deep that the oceans "
         "would be jealous, so strong that mountains would bow, and so pure that the "
         "stars themselves would smile at it. You are my forever, and forever starts "
         "right now."),
    ]

    for num, title, text in promises:
        st.markdown(f"""
        <div class='promise-card'>
            <div class='promise-num'>Promise {num}</div>
            <div style='font-family:"Cinzel Decorative",cursive; color:#C0002A; 
                        font-size:1.05rem; margin:8px 0 12px;'>{title}</div>
            <p>{text}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box' style='margin-top:24px; text-align:center;'>
        "These are not just words, my Kanwal — they are the vows of my soul. 
         Signed with love, sealed with my heart. ❤️🔒"
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 5 — WHY I LOVE YOU
# ══════════════════════════════════════════════════════════════════════════════
elif page == "💫 Why I Love You":

    st.markdown("<div class='section-header'>💫 A Million Reasons Why I Love You</div>",
                unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-family:\"Dancing Script\",cursive; "
                "color:#D4AF37; font-size:1.3rem;'>But let me start with just a few, my Kanwal 💖</p>",
                unsafe_allow_html=True)
    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    reasons = [
        "Your beautiful smile that lights up every room 😊",
        "The warmth in your eyes when you look at me 👀",
        "Your kindness that flows so naturally 💞",
        "The way your laughter sounds like music 🎶",
        "How you make everything feel better just by being there 🌟",
        "Your strength — you are stronger than you know 💪",
        "Your gentle heart that loves so deeply 💗",
        "The way you care for everyone around you 🤗",
        "How you make ordinary moments feel magical ✨",
        "Your beautiful soul that shines from within 🌹",
        "The way my heart leaps every time I see you 💘",
        "How you are my calm in every storm 🌊",
        "Your love — the greatest gift I ever received 🎁",
        "Because you are simply, perfectly, wonderfully YOU 💖",
    ]

    # Display as hover badges
    badge_html = "".join([f"<span class='reason-badge'>{'💕' if i%3==0 else '❤️' if i%3==1 else '🌹'} {r}</span>"
                          for i, r in enumerate(reasons)])
    st.markdown(f"<div style='text-align:center; padding:20px 0;'>{badge_html}</div>",
                unsafe_allow_html=True)

    st.markdown("<div class='love-divider'>✦ ❤️ ✦ ❤️ ✦</div>", unsafe_allow_html=True)

    # Final big love declaration
    st.markdown("""
    <div class='love-card' style='text-align:center; padding:40px;'>
        <div style='font-size:4rem; animation: heartbeat 1.5s ease-in-out infinite; 
                    display:inline-block; filter:drop-shadow(0 0 15px #FF1744);'>❤️</div>
        <h3 style='font-size:1.8rem; margin:20px 0;'>My Final Declaration, Kanwal</h3>
        <p style='font-size:1.15rem; max-width:700px; margin:0 auto; line-height:2;'>
        I love you beyond what words can ever capture. I love you in languages that 
        have not been invented yet. I love you in the silences between heartbeats 
        and in the spaces between stars. You are my <strong style='color:#FF1744;'>
        greatest love</strong>, my most cherished soul, and the most beautiful chapter 
        of my life.<br><br>
        <strong style='color:#D4AF37; font-family:"Cinzel Decorative",cursive;'>
        Kanwal — you are, and will always be, the love of my life. ❤️
        </strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box' style='text-align:center; font-size:1.7rem;'>
        "Tum meri dhadkan ho, Kanwal — mere dil ki rooh ho tum. 
         Hamesha, sirf tum. ❤️🔥"
    </div>
    """, unsafe_allow_html=True)

    # Animated final hearts
    st.markdown("""
    <div style='text-align:center; padding:30px 0 10px; font-size:2.5rem;
                letter-spacing:15px; animation: glow 2s ease-in-out infinite;'>
        ❤️ 💕 ❤️ 💕 ❤️ 💕 ❤️
    </div>
    """, unsafe_allow_html=True)
