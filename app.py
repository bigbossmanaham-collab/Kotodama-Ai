"""
╔══════════════════════════════════════════════════════════════════════╗
║           KOTODAMA AI — Global Cultural Language Intelligence        ║
║  Gen-Z Slang · Idioms · Asian Languages · Cross-Cultural Decoder    ║
║     Powered by 535K+ records · Gemini AI · 20+ World Languages      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random
import json
import time as _time
import urllib.request
from datetime import datetime

# ─────────────────────────────────────────────────────────────────
# ✅ PASTE YOUR FREE GEMINI KEY HERE
#    Get it FREE from: https://aistudio.google.com/app/apikey
# ─────────────────────────────────────────────────────────────────
GEMINI_API_KEY = "AIzaSyBqa9MOIr0n506T2NVxSeVgAOqr9ipTUcM"

GEMINI_MODELS = [
    "gemini-1.5-flash-8b",
    "gemini-1.5-flash",
    "gemini-2.0-flash",
]

# ─────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Kotodama AI",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap');
:root{--bg:#07070f;--surf:#0f0f1c;--card:#141424;--card2:#1a1a2e;--border:#232340;--border2:#2e2e50;--acc:#7c5cfc;--acc2:#fc5c8a;--acc3:#5cfcca;--acc4:#fcbc5c;--txt:#e0e0f0;--muted:#7070a0;--dim:#3a3a60;--ok:#5cfca0;--err:#fc5c5c;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;background:var(--bg);color:var(--txt);}
#MainMenu,footer,header,.stDeployButton{visibility:hidden;}
.block-container{padding:0 2.5rem 4rem;max-width:1350px;}
::-webkit-scrollbar{width:5px;height:5px;}::-webkit-scrollbar-track{background:var(--bg);}::-webkit-scrollbar-thumb{background:var(--border2);border-radius:10px;}
.hero-wrap{position:relative;text-align:center;padding:3.5rem 1rem 2rem;overflow:hidden;}
.hero-glow{position:absolute;top:-60px;left:50%;transform:translateX(-50%);width:800px;height:420px;background:radial-gradient(ellipse,rgba(124,92,252,0.22) 0%,rgba(92,252,202,0.06) 50%,transparent 80%);pointer-events:none;}
.hero-pill{display:inline-flex;align-items:center;gap:6px;background:rgba(124,92,252,0.12);border:1px solid rgba(124,92,252,0.35);color:#a898fc;font-size:0.7rem;letter-spacing:0.15em;padding:5px 16px;border-radius:30px;margin-bottom:1.2rem;font-weight:500;}
.hero-title{font-family:'Syne',sans-serif;font-size:clamp(2.8rem,6vw,5rem);font-weight:800;letter-spacing:-0.03em;line-height:1;margin:0 0 0.6rem;background:linear-gradient(140deg,#e0e0f0 20%,#a898fc 55%,#5cfcca 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.hero-sub{color:var(--muted);font-size:1.05rem;max-width:580px;margin:0 auto;line-height:1.65;font-weight:300;}
.hero-divider{width:60px;height:2px;background:linear-gradient(90deg,var(--acc),var(--acc3));border-radius:2px;margin:1.5rem auto 0;}
.stTabs [data-baseweb="tab-list"]{background:var(--surf);border:1px solid var(--border);border-radius:16px;padding:5px;gap:3px;margin-bottom:1.5rem;}
.stTabs [data-baseweb="tab"]{border-radius:12px;color:var(--muted);font-family:'DM Sans',sans-serif;font-size:0.84rem;font-weight:500;padding:8px 16px;transition:all 0.2s;}
.stTabs [aria-selected="true"]{background:linear-gradient(135deg,var(--acc),#5a40cc)!important;color:#fff!important;box-shadow:0 4px 16px rgba(124,92,252,0.4)!important;}
.kcard{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:1.4rem 1.6rem;margin-bottom:1rem;transition:border-color 0.2s,transform 0.15s;}
.kcard:hover{border-color:var(--border2);transform:translateY(-1px);}
.kcard-p{border-left:3px solid var(--acc);}.kcard-s{border-left:3px solid var(--acc2);}.kcard-t{border-left:3px solid var(--acc3);}.kcard-q{border-left:3px solid var(--acc4);}
.pill-row{display:flex;gap:8px;flex-wrap:wrap;margin:0.6rem 0;}
.pill{display:inline-block;background:rgba(124,92,252,0.1);border:1px solid rgba(124,92,252,0.22);border-radius:20px;padding:3px 12px;font-size:0.76rem;color:#a898fc;white-space:nowrap;font-weight:500;}
.pill.g{background:rgba(92,252,160,0.08);border-color:rgba(92,252,160,0.22);color:#5cfca0;}
.pill.r{background:rgba(252,92,92,0.08);border-color:rgba(252,92,92,0.22);color:#fc5c5c;}
.pill.o{background:rgba(252,188,92,0.08);border-color:rgba(252,188,92,0.22);color:#fcbc5c;}
.pill.t{background:rgba(92,252,202,0.08);border-color:rgba(92,252,202,0.22);color:#5cfcca;}
.pill.p{background:rgba(252,92,138,0.08);border-color:rgba(252,92,138,0.22);color:#fc5c8a;}
.slang-badge{display:inline-block;font-family:'Syne',sans-serif;font-weight:800;font-size:2rem;color:#c8b8ff;background:linear-gradient(135deg,rgba(124,92,252,0.2),rgba(92,252,202,0.1));border:1px solid rgba(124,92,252,0.4);border-radius:14px;padding:8px 22px;margin-bottom:0.75rem;letter-spacing:-0.02em;}
.ai-out{background:linear-gradient(135deg,rgba(124,92,252,0.06),rgba(92,252,202,0.03));border:1px solid rgba(124,92,252,0.18);border-radius:16px;padding:1.3rem 1.6rem;margin-top:1rem;font-size:0.95rem;line-height:1.75;}
.ai-label{font-size:0.65rem;letter-spacing:0.15em;color:var(--acc);font-weight:700;margin-bottom:0.6rem;font-family:'DM Sans',sans-serif;}
.sec-head{font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:700;color:var(--txt);margin:2rem 0 1rem;display:flex;align-items:center;gap:10px;}
.sec-head::after{content:'';flex:1;height:1px;background:var(--border);}
.stTextInput>div>div>input,.stTextArea>div>div>textarea,.stSelectbox>div>div{background:var(--surf)!important;border:1px solid var(--border)!important;border-radius:12px!important;color:var(--txt)!important;font-family:'DM Sans',sans-serif!important;font-size:0.93rem!important;}
.stTextInput>div>div>input:focus,.stTextArea>div>div>textarea:focus{border-color:var(--acc)!important;box-shadow:0 0 0 3px rgba(124,92,252,0.15)!important;}
.stButton>button{background:var(--acc)!important;color:#fff!important;border:none!important;border-radius:12px!important;font-family:'Syne',sans-serif!important;font-weight:700!important;font-size:0.88rem!important;padding:0.55rem 1.4rem!important;letter-spacing:0.02em!important;transition:all 0.2s!important;}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 24px rgba(124,92,252,0.4)!important;background:#8a6aff!important;}
[data-testid="metric-container"]{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:1rem 1.2rem;}
[data-testid="stMetricValue"]{color:var(--acc)!important;font-family:'Syne',sans-serif!important;font-weight:700!important;}
[data-testid="stMetricLabel"]{color:var(--muted)!important;font-size:0.8rem!important;}
.wc-word{display:inline-block;color:var(--acc);font-family:'Syne',sans-serif;font-weight:700;cursor:default;transition:all 0.2s;padding:2px 4px;border-radius:4px;}
.wc-word:hover{background:rgba(124,92,252,0.15);color:#fff;}
.q-opt{background:var(--surf);border:1px solid var(--border);border-radius:12px;padding:0.85rem 1.2rem;margin:0.4rem 0;font-size:0.93rem;transition:all 0.15s;line-height:1.4;}
.q-ok{border-color:var(--ok)!important;background:rgba(92,252,160,0.07)!important;color:var(--ok);}
.q-bad{border-color:var(--err)!important;background:rgba(252,92,92,0.07)!important;color:var(--err);}
.q-dim{color:var(--dim);}
.tip-box{background:rgba(124,92,252,0.06);border:1px dashed rgba(124,92,252,0.3);border-radius:14px;padding:1rem 1.4rem;color:var(--muted);font-size:0.88rem;line-height:1.6;}
.footer{text-align:center;padding:3rem 0 1.5rem;border-top:1px solid var(--border);margin-top:4rem;}
.footer-logo{font-family:'Syne',sans-serif;font-size:1.3rem;font-weight:800;background:linear-gradient(135deg,var(--acc),var(--acc3));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.streamlit-expanderHeader{background:var(--card)!important;border:1px solid var(--border)!important;border-radius:12px!important;color:var(--txt)!important;}
details[open] .streamlit-expanderHeader{border-radius:12px 12px 0 0!important;}
.streamlit-expanderContent{background:var(--card2)!important;border:1px solid var(--border)!important;border-top:none!important;border-radius:0 0 12px 12px!important;}
.stProgress>div>div>div>div{background:linear-gradient(90deg,var(--acc),var(--acc3))!important;border-radius:4px!important;}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# WORLD LANGUAGE DATABASE (built-in — no API needed)
# ─────────────────────────────────────────────────────────────────
WORLD_LANGUAGES = {
    "Chinese": {
        "flag": "🇨🇳", "name": "Chinese (Mandarin)",
        "phrases": [
            {"phrase": "加油", "romanized": "Jiā yóu", "literal": "Add oil",
             "meaning": "Keep going! You can do it!", "category": "Encouragement",
             "usage": "Cheering on athletes, students, anyone facing a challenge"},
            {"phrase": "随缘", "romanized": "Suí yuán", "literal": "Follow fate",
             "meaning": "Go with the flow; let things happen naturally",
             "category": "Philosophy", "usage": "Accepting life's outcomes without forcing"},
            {"phrase": "面子", "romanized": "Miàn zi", "literal": "Face",
             "meaning": "Social reputation and dignity — deeply important concept",
             "category": "Social", "usage": "Explains much of Chinese social and business behavior"},
            {"phrase": "内卷", "romanized": "Nèi juǎn", "literal": "Involution",
             "meaning": "Exhausting competition with diminishing returns — Gen-Z burnout",
             "category": "Modern Slang", "usage": "Chinese Gen-Z describing the rat race"},
            {"phrase": "躺平", "romanized": "Tǎng píng", "literal": "Lie flat",
             "meaning": "Rejecting hustle culture; doing bare minimum",
             "category": "Modern Slang", "usage": "Gen-Z rebellion against overwork culture"},
            {"phrase": "佛系", "romanized": "Fó xì", "literal": "Buddhist style",
             "meaning": "Chill, unbothered — Chinese equivalent of not caring",
             "category": "Modern Slang", "usage": "Describing relaxed low-drama lifestyle"},
            {"phrase": "缘分", "romanized": "Yuán fèn", "literal": "Destiny",
             "meaning": "Invisible thread connecting people — fate bringing them together",
             "category": "Relationships", "usage": "Meeting someone special, unexpected connections"},
            {"phrase": "差不多", "romanized": "Chà bù duō", "literal": "Differ not much",
             "meaning": "Good enough — cultural acceptance of approximation",
             "category": "Attitude", "usage": "Everyday situations not requiring perfection"},
        ]
    },
    "Japanese": {
        "flag": "🇯🇵", "name": "Japanese",
        "phrases": [
            {"phrase": "木漏れ日", "romanized": "Komorebi", "literal": "Light leaking through trees",
             "meaning": "Sunlight filtering through leaves — untranslatable beauty",
             "category": "Aesthetics", "usage": "Describing dappled sunlight in nature"},
            {"phrase": "侘び寂び", "romanized": "Wabi-sabi", "literal": "Imperfect beauty",
             "meaning": "Finding beauty in imperfection and transience",
             "category": "Philosophy", "usage": "Art, design, and life philosophy"},
            {"phrase": "やばい", "romanized": "Yabai", "literal": "Dangerous",
             "meaning": "Gen-Z reuse: now means 'amazing', 'crazy good', 'insane'",
             "category": "Modern Slang", "usage": "Japanese Gen-Z for anything impressive"},
            {"phrase": "草", "romanized": "Kusa", "literal": "Grass",
             "meaning": "LOL — because 笑 (laugh) looks like grass when repeated",
             "category": "Internet Slang", "usage": "Japanese equivalent of 'lmao' in chats"},
            {"phrase": "推し", "romanized": "Oshi", "literal": "Push/support",
             "meaning": "Your favorite idol/character you passionately support",
             "category": "Fan Culture", "usage": "K-pop/anime fan communities worldwide"},
            {"phrase": "もったいない", "romanized": "Mottainai", "literal": "What a waste",
             "meaning": "Regret over waste — drives Japanese sustainability culture",
             "category": "Values", "usage": "Reducing waste, respecting resources"},
            {"phrase": "森林浴", "romanized": "Shinrin-yoku", "literal": "Forest bath",
             "meaning": "Therapeutic immersion in nature for mental health",
             "category": "Wellness", "usage": "Mindfulness practice in natural settings"},
            {"phrase": "空気読む", "romanized": "Kuuki yomu", "literal": "Read the air",
             "meaning": "Pick up on social cues and unspoken feelings",
             "category": "Social", "usage": "Essential Japanese social skill"},
        ]
    },
    "Korean": {
        "flag": "🇰🇷", "name": "Korean",
        "phrases": [
            {"phrase": "눈치", "romanized": "Nunchi", "literal": "Eye measure",
             "meaning": "Reading the room — sensing emotions without being told",
             "category": "Social Intelligence", "usage": "Social navigation, avoiding awkwardness"},
            {"phrase": "빨리빨리", "romanized": "Ppalli ppalli", "literal": "Quickly quickly",
             "meaning": "Korean culture of speed — everything done fast",
             "category": "Culture", "usage": "Explains Korea's rapid development mindset"},
            {"phrase": "정", "romanized": "Jeong", "literal": "Bond",
             "meaning": "Deep emotional bond growing over time — beyond love or friendship",
             "category": "Relationships", "usage": "Long-term deep human connections"},
            {"phrase": "갓생", "romanized": "Gat-saeng", "literal": "God life",
             "meaning": "Living your best productive life — Korean Gen-Z hustle",
             "category": "Modern Slang", "usage": "TikTok productivity content"},
            {"phrase": "노잼", "romanized": "No-jaem", "literal": "No jam",
             "meaning": "Boring, no fun",
             "category": "Internet Slang", "usage": "When something is dull or unfunny"},
            {"phrase": "소확행", "romanized": "So-hwak-haeng", "literal": "Small certain happiness",
             "meaning": "Joy in small everyday moments — Korean hygge",
             "category": "Philosophy", "usage": "Mindfulness, appreciating little things"},
            {"phrase": "존맛탱", "romanized": "Jon-mat-taeng", "literal": "Respect taste",
             "meaning": "Extremely delicious — Korean Gen-Z food compliment",
             "category": "Food Slang", "usage": "Reviewing food on social media"},
            {"phrase": "한", "romanized": "Han", "literal": "Sorrow",
             "meaning": "Collective grief and sorrow woven into Korean cultural identity",
             "category": "Cultural Identity", "usage": "Understanding Korean history and art"},
        ]
    },
    "Arabic": {
        "flag": "🇸🇦", "name": "Arabic",
        "phrases": [
            {"phrase": "إن شاء الله", "romanized": "Inshallah", "literal": "If God wills",
             "meaning": "Expression of hope — also used to politely avoid commitment",
             "category": "Faith", "usage": "Everyday speech across Muslim cultures"},
            {"phrase": "يلا", "romanized": "Yalla", "literal": "Let's go",
             "meaning": "Come on! Hurry up! Let's do it! — most versatile Arabic word",
             "category": "Everyday", "usage": "Urging someone, expressing excitement"},
            {"phrase": "الصبر مفتاح الفرج", "romanized": "Al-sabr miftah al-faraj",
             "literal": "Patience is key to relief",
             "meaning": "Patience brings solutions — core Islamic wisdom",
             "category": "Proverb", "usage": "Comforting someone in difficulty"},
            {"phrase": "ماشي", "romanized": "Mashi", "literal": "Walking/going",
             "meaning": "Okay, alright, no problem",
             "category": "Everyday", "usage": "Agreeing casually to anything"},
            {"phrase": "حبيبي", "romanized": "Habibi", "literal": "My love",
             "meaning": "Term of endearment — used for friends, family, lovers",
             "category": "Relationships", "usage": "Casual warm address between people"},
        ]
    },
    "Urdu": {
        "flag": "🇵🇰", "name": "Urdu (Pakistan)",
        "phrases": [
            {"phrase": "جگری", "romanized": "Jagri", "literal": "Liver (of my heart)",
             "meaning": "Best friend, closest person — deep affection",
             "category": "Relationships", "usage": "Calling your closest friend"},
            {"phrase": "جگاڑ", "romanized": "Jugaar", "literal": "Arrangement/hack",
             "meaning": "Creative workaround — Pakistani genius of improvisation",
             "category": "Culture", "usage": "Fixing things creatively with whatever is available"},
            {"phrase": "یار", "romanized": "Yaar", "literal": "Friend",
             "meaning": "Dude, bro, mate — used in every sentence by Pakistanis",
             "category": "Everyday", "usage": "Address literally anyone casually"},
            {"phrase": "بوال", "romanized": "Bawal", "literal": "Commotion",
             "meaning": "Gen-Z slang: something insanely amazing or attractive",
             "category": "Modern Slang", "usage": "Pakistani Gen-Z compliment"},
            {"phrase": "پکا", "romanized": "Pakka", "literal": "Ripe/solid",
             "meaning": "Definite, certain, confirmed — 'for sure'",
             "category": "Everyday", "usage": "Confirming plans or facts"},
            {"phrase": "چلتا ہے", "romanized": "Chalta hai", "literal": "It walks",
             "meaning": "It'll do — South Asian acceptance of imperfection",
             "category": "Attitude", "usage": "When something is good enough"},
        ]
    },
    "Hindi": {
        "flag": "🇮🇳", "name": "Hindi (India)",
        "phrases": [
            {"phrase": "जुगाड़", "romanized": "Jugaad", "literal": "Hack/fix",
             "meaning": "Indian frugal innovation — brilliant makeshift solution",
             "category": "Culture", "usage": "Praised globally as Indian creativity"},
            {"phrase": "अरे यार", "romanized": "Are yaar", "literal": "Oh friend",
             "meaning": "Oh man! Oh dude! — exclamation of surprise or frustration",
             "category": "Everyday", "usage": "Expressing surprise, frustration, excitement"},
            {"phrase": "धमाल", "romanized": "Dhamaal", "literal": "Uproar",
             "meaning": "Wild fun, chaos, a blast — extreme enjoyment",
             "category": "Celebration", "usage": "Describing amazing parties or experiences"},
            {"phrase": "बवाल", "romanized": "Bawal", "literal": "Commotion",
             "meaning": "Gen-Z Hindi: something insanely attractive or amazing",
             "category": "Modern Slang", "usage": "Indian Gen-Z compliment"},
            {"phrase": "टाइमपास", "romanized": "Timepass", "literal": "Pass time",
             "meaning": "Something done just to kill time with no real purpose",
             "category": "Modern Slang", "usage": "Casual, non-serious activities"},
        ]
    },
    "Portuguese": {
        "flag": "🇧🇷", "name": "Portuguese (Brazil)",
        "phrases": [
            {"phrase": "Saudade", "romanized": "Saudade", "literal": "Longing",
             "meaning": "Deep emotional longing for something absent — untranslatable",
             "category": "Emotion", "usage": "Missing homeland, lost love, past memories"},
            {"phrase": "Jeitinho", "romanized": "Jeitinho brasileiro", "literal": "Little Brazilian way",
             "meaning": "Creative Brazilian problem-solving around any obstacle",
             "category": "Culture", "usage": "National identity concept"},
            {"phrase": "Saudade do futuro", "romanized": "Saudade do futuro",
             "literal": "Longing for the future",
             "meaning": "Nostalgia for something that hasn't happened yet — anticipatory longing",
             "category": "Emotion", "usage": "Dreaming of future events with emotional longing"},
        ]
    },
    "Spanish": {
        "flag": "🇪🇸", "name": "Spanish",
        "phrases": [
            {"phrase": "Sobremesa", "romanized": "Sobremesa", "literal": "Over the table",
             "meaning": "Time spent talking after a meal — cherished social ritual",
             "category": "Culture", "usage": "Post-meal conversation"},
            {"phrase": "Vergüenza ajena", "romanized": "Vergüenza ajena", "literal": "Foreign shame",
             "meaning": "Feeling embarrassed FOR someone else — second-hand cringe",
             "category": "Emotion", "usage": "Watching someone embarrass themselves"},
            {"phrase": "Madrugada", "romanized": "Madrugada", "literal": "Early hours",
             "meaning": "Hours between midnight and dawn — a word English lacks",
             "category": "Time", "usage": "Describing late-night/early-morning hours"},
        ]
    },
    "French": {
        "flag": "🇫🇷", "name": "French",
        "phrases": [
            {"phrase": "L'esprit de l'escalier", "romanized": "L'esprit de l'escalier",
             "literal": "Staircase wit",
             "meaning": "Thinking of the perfect comeback too late — after leaving",
             "category": "Emotion", "usage": "Regretting not having the right words"},
            {"phrase": "Dépaysement", "romanized": "Dépaysement", "literal": "Decountrification",
             "meaning": "Disorienting feeling of being in a foreign place",
             "category": "Travel", "usage": "Culture shock, travel experiences"},
            {"phrase": "Flâner", "romanized": "Flâner", "literal": "To stroll",
             "meaning": "Leisurely wandering with no destination — art of aimless walking",
             "category": "Culture", "usage": "Parisian unhurried exploration"},
        ]
    },
    "German": {
        "flag": "🇩🇪", "name": "German",
        "phrases": [
            {"phrase": "Schadenfreude", "romanized": "Schadenfreude", "literal": "Damage joy",
             "meaning": "Pleasure from others' misfortune",
             "category": "Emotion", "usage": "Guilty enjoyment of others' problems"},
            {"phrase": "Weltschmerz", "romanized": "Weltschmerz", "literal": "World pain",
             "meaning": "Deep sadness about the state of the world",
             "category": "Philosophy", "usage": "Existential sadness about global suffering"},
            {"phrase": "Fernweh", "romanized": "Fernweh", "literal": "Far sickness",
             "meaning": "Aching to travel — opposite of homesickness",
             "category": "Travel", "usage": "Wanderlust, desire to explore"},
        ]
    },
}

# Built-in idioms database
BUILTIN_IDIOMS = {
    "break a leg": {"meaning": "Good luck", "origin": "Theatre superstition", "lang": "English"},
    "bite the bullet": {"meaning": "Endure painful situation bravely", "origin": "19th century surgery", "lang": "English"},
    "spill the beans": {"meaning": "Reveal secret information", "origin": "Ancient Greek voting", "lang": "English"},
    "under the weather": {"meaning": "Feeling ill or unwell", "origin": "Nautical", "lang": "English"},
    "cost an arm and a leg": {"meaning": "Very expensive", "origin": "Portrait painting prices", "lang": "English"},
    "kick the bucket": {"meaning": "To die", "origin": "Old English", "lang": "English"},
    "hit the nail on the head": {"meaning": "Exactly right and accurate", "origin": "Carpentry", "lang": "English"},
    "once in a blue moon": {"meaning": "Very rarely", "origin": "Astronomical", "lang": "English"},
    "barking up the wrong tree": {"meaning": "Pursuing a mistaken course", "origin": "Hunting", "lang": "English"},
    "beat around the bush": {"meaning": "Avoid the main topic", "origin": "Bird hunting", "lang": "English"},
    "burn bridges": {"meaning": "Permanently damage a relationship", "origin": "Military", "lang": "English"},
    "let the cat out of the bag": {"meaning": "Reveal a secret accidentally", "origin": "Market fraud", "lang": "English"},
    "piece of cake": {"meaning": "Something very easy", "origin": "19th century cakewalks", "lang": "English"},
    "raining cats and dogs": {"meaning": "Raining very heavily", "origin": "Norse mythology", "lang": "English"},
    "time flies": {"meaning": "Time passes quickly", "origin": "Latin — tempus fugit", "lang": "English"},
    "you can't judge a book by its cover": {"meaning": "Do not judge by appearances", "origin": "19th century", "lang": "English"},
    "wabi-sabi": {"meaning": "Beauty in imperfection", "origin": "Japanese aesthetics", "lang": "Japanese"},
    "schadenfreude": {"meaning": "Pleasure from others' misfortune", "origin": "German", "lang": "German"},
    "fernweh": {"meaning": "Longing to travel", "origin": "German", "lang": "German"},
    "saudade": {"meaning": "Deep longing for something absent", "origin": "Portuguese/Galician", "lang": "Portuguese"},
    "sobremesa": {"meaning": "Post-meal table conversation", "origin": "Spanish culture", "lang": "Spanish"},
    "jugaad": {"meaning": "Creative improvised solution", "origin": "Hindi/Punjabi", "lang": "Hindi"},
    "yabai": {"meaning": "Amazing/crazy (modern) or dangerous (original)", "origin": "Japanese slang", "lang": "Japanese"},
}

PAL = ['#7c5cfc','#5cfcca','#fc5c8a','#5cfca0','#fc5c5c','#fcbc5c','#a898fc','#fc9c5c']
PLY = dict(
    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='DM Sans', color='#7070a0', size=12),
    margin=dict(l=10, r=10, t=36, b=10),
    xaxis=dict(gridcolor='#232340', zerolinecolor='#232340', tickfont=dict(color='#7070a0')),
    yaxis=dict(gridcolor='#232340', zerolinecolor='#232340', tickfont=dict(color='#7070a0')),
    title_font=dict(family='Syne', color='#e0e0f0', size=14),
)

# ─────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────
SLANG_PATHS    = ["genz_slang_usage_2020_2025.csv", "1777329681990_genz_slang_usage_2020_2025.csv"]
CULTURAL_PATHS = ["cultural.csv", "1777329681983_cultural.csv"]

def _try_load(paths):
    for p in paths:
        try:
            return pd.read_csv(p)
        except FileNotFoundError:
            continue
    return pd.DataFrame()

@st.cache_data(show_spinner=False)
def load_data():
    slang = _try_load(SLANG_PATHS)
    cultural = _try_load(CULTURAL_PATHS)
    if not slang.empty:
        slang.columns = slang.columns.str.strip()
        if 'timestamp' in slang.columns:
            slang['timestamp'] = pd.to_datetime(slang['timestamp'], errors='coerce')
            slang['year'] = slang['timestamp'].dt.year
    if not cultural.empty:
        cultural.columns = cultural.columns.str.strip()
        for c in ['Language','Text','Category','Annotations']:
            if c in cultural.columns:
                cultural[c] = cultural[c].astype(str).str.strip()
        cultural = cultural[cultural['Text'].str.len() > 3]
    return slang, cultural

@st.cache_data(show_spinner=False)
def build_slang_dict(df):
    out = dict(BUILTIN_IDIOMS)
    if df.empty:
        return out
    needed = ['slang_term','term_meaning','term_category','sentiment','origin_platform','lifecycle_phase']
    if any(c not in df.columns for c in needed):
        return out
    for _, row in df.drop_duplicates('slang_term').iterrows():
        out[str(row['slang_term'])] = {
            'meaning': str(row['term_meaning']),
            'category': str(row['term_category']),
            'sentiment': str(row['sentiment']),
            'origin': str(row['origin_platform']),
            'lifecycle': str(row['lifecycle_phase']),
        }
    return out

@st.cache_data(show_spinner=False)
def get_stats(df):
    if df.empty or 'slang_term' not in df.columns:
        return pd.DataFrame()
    return df.groupby('slang_term').agg(
        count=('record_id','count'),
        avg_virality=('virality_score','mean'),
        sentiment=('sentiment', lambda x: x.mode()[0] if len(x) else 'neutral'),
    ).reset_index().sort_values('count', ascending=False)

@st.cache_data(show_spinner=False)
def build_lang_lookup():
    lookup = {}
    for lk, ld in WORLD_LANGUAGES.items():
        for p in ld['phrases']:
            lookup[p['phrase'].lower()] = {**p, 'language': ld['name'], 'flag': ld['flag']}
            if p.get('romanized'):
                lookup[p['romanized'].lower()] = {**p, 'language': ld['name'], 'flag': ld['flag']}
    return lookup

# ─────────────────────────────────────────────────────────────────
# GEMINI AI — multi-model fallback (permanent 429 fix)
# ─────────────────────────────────────────────────────────────────
def _call_model(model, body):
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{model}:generateContent?key={GEMINI_API_KEY}")
    req = urllib.request.Request(url, data=body,
                                  headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.loads(r.read().decode())["candidates"][0]["content"]["parts"][0]["text"]

def ai(prompt, system="", max_tokens=800):
    sys_msg = system or (
        "You are Kotodama AI — a world-class cultural linguist and generational translator "
        "specializing in Gen-Z slang, Chinese, Japanese, Korean, Arabic, Urdu, Hindi, and global idioms. "
        "Be specific, insightful, and engaging. Never give generic answers."
    )
    body = json.dumps({
        "contents": [{"parts": [{"text": f"{sys_msg}\n\n{prompt}"}]}],
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.8},
    }).encode()
    for model in GEMINI_MODELS:
        for attempt in range(3):
            try:
                return _call_model(model, body)
            except Exception as e:
                if "429" in str(e):
                    _time.sleep(8 + attempt * 7)
                    continue
                break
        _time.sleep(4)
    return ("🤖 AI rate-limited. Wait 60 seconds and try again.\n\n"
            "✅ Meanwhile the 📚 Dictionary, 🌏 Language Explorer & 📊 Analytics work instantly without AI.")

# ─────────────────────────────────────────────────────────────────
# LOAD ALL DATA
# ─────────────────────────────────────────────────────────────────
with st.spinner("🌐 Loading Kotodama AI..."):
    slang_df, cultural_df = load_data()
    slang_dict  = build_slang_dict(slang_df)
    slang_stats = get_stats(slang_df)
    lang_lookup = build_lang_lookup()
    DATA_OK = not slang_df.empty

total_lang_phrases = sum(len(v['phrases']) for v in WORLD_LANGUAGES.values())

# ─────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
  <div class="hero-glow"></div>
  <div class="hero-pill">✦ AI-POWERED GLOBAL LANGUAGE INTELLIGENCE</div>
  <h1 class="hero-title">Kotodama AI</h1>
  <p class="hero-sub">
    Gen-Z Slang · 🀄 Chinese · 🎌 Japanese · 🇰🇷 Korean · 🕌 Arabic · 🇵🇰 Urdu · 🇮🇳 Hindi<br>
    535K+ usage records · 10 world languages · Real-time Gemini AI
  </p>
  <div class="hero-divider"></div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div style="text-align:center;margin-bottom:1.5rem">
  <span class="pill">🗂 {len(slang_df):,} records</span>
  <span class="pill t">📖 {len(slang_dict):,} terms</span>
  <span class="pill g">🌍 {len(WORLD_LANGUAGES)} languages</span>
  <span class="pill o">📜 {total_lang_phrases + len(cultural_df)} phrases</span>
  <span class="pill p">🔤 {len(BUILTIN_IDIOMS)} idioms</span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────────────────────────
tabs = st.tabs([
    "🔍 Decode",
    "🌏 Language Explorer",
    "📊 Analytics",
    "🌍 Cultural Phrases",
    "🧠 Quiz",
    "✍️ Sentence Lab",
    "📚 Dictionary",
    "🔄 Translator",
])

# ══════════════════════════════════════════════════════════════════
# TAB 1 — DECODE
# ══════════════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown('<div class="sec-head">🔍 Decode Anything — Any Language</div>', unsafe_allow_html=True)
    left, right = st.columns([3, 2], gap="large")

    with left:
        user_input = st.text_input("phrase", label_visibility="collapsed",
            placeholder="e.g. 'no cap', '加油', 'yabai', 'jugaad', '눈치', 'break a leg'")
        mode = st.selectbox("Mode", [
            "Auto-detect (Smart)", "Gen-Z Slang Deep Dive",
            "Asian Language & Culture", "Cross-Cultural Bridge",
            "Etymology & History", "Explain to 3 Generations",
        ], label_visibility="collapsed")

        c1, c2, c3 = st.columns(3)
        with c1: decode_btn = st.button("✦ Decode", use_container_width=True)
        with c2:
            if st.button("🎲 Random", use_container_width=True):
                pool = list(slang_dict.keys()) + [p['phrase'] for ld in WORLD_LANGUAGES.values() for p in ld['phrases']]
                st.session_state['rnd'] = random.choice(pool)
        with c3:
            if st.button("🗑 Clear", use_container_width=True):
                for k in ['rnd', 'decode_result']: st.session_state.pop(k, None)

        if 'rnd' in st.session_state:
            rt = st.session_state['rnd']
            rt_l = rt.lower()
            if rt_l in lang_lookup:
                info = lang_lookup[rt_l]
                st.markdown(f"""
                <div class="kcard kcard-t">
                  <div class="slang-badge">{info['flag']} {info['phrase']}</div>
                  <p style="color:#c0d0ff;font-size:0.85rem;margin:0 0 4px"><em>{info.get('romanized','')}</em> — {info.get('literal','')}</p>
                  <p style="color:#e0e0f0;font-size:0.97rem;margin:0 0 0.5rem">{info['meaning']}</p>
                  <div class="pill-row"><span class="pill t">{info['language']}</span><span class="pill">{info.get('category','')}</span></div>
                </div>""", unsafe_allow_html=True)
            elif rt in slang_dict:
                info = slang_dict[rt]
                sc = 'g' if info.get('sentiment')=='positive' else ('r' if info.get('sentiment')=='negative' else 'o')
                st.markdown(f"""
                <div class="kcard kcard-p">
                  <div class="slang-badge">✦ {rt}</div>
                  <p style="color:#e0e0f0;margin:0 0 0.5rem">{info.get('meaning','')}</p>
                  <div class="pill-row">
                    <span class="pill">{info.get('category','')}</span>
                    <span class="pill {sc}">{info.get('sentiment','')}</span>
                    <span class="pill t">{info.get('origin','')}</span>
                  </div>
                </div>""", unsafe_allow_html=True)

        if decode_btn and user_input.strip():
            term = user_input.strip()
            term_l = term.lower()

            if term_l in lang_lookup:
                info = lang_lookup[term_l]
                st.markdown(f"""
                <div class="kcard kcard-t">
                  <div class="ai-label">✦ {info['language'].upper()} — DATASET MATCH</div>
                  <div class="slang-badge">{info['flag']} {info['phrase']}</div>
                  <p style="color:#c0d0ff;font-size:0.88rem;margin:0 0 6px"><em>Romanized:</em> {info.get('romanized','')} &nbsp;|&nbsp; <em>Literal:</em> {info.get('literal','')}</p>
                  <p style="color:#e0e0f0;font-size:1rem;margin:0 0 0.6rem">{info['meaning']}</p>
                  <div class="pill-row"><span class="pill t">{info['language']}</span><span class="pill">{info.get('category','')}</span></div>
                  <p style="color:var(--muted);font-size:0.83rem;margin:0.4rem 0 0">💡 {info.get('usage','')}</p>
                </div>""", unsafe_allow_html=True)

            if term_l in BUILTIN_IDIOMS:
                info = BUILTIN_IDIOMS[term_l]
                st.markdown(f"""
                <div class="kcard kcard-q">
                  <div class="ai-label">✦ IDIOM — {info['lang'].upper()}</div>
                  <div class="slang-badge">📖 {term}</div>
                  <p style="color:#e0e0f0;font-size:1rem;margin:0 0 0.6rem">{info['meaning']}</p>
                  <div class="pill-row"><span class="pill o">Origin: {info['origin']}</span></div>
                </div>""", unsafe_allow_html=True)

            matches = [(k,v) for k,v in slang_dict.items() if k.lower() in term_l or term_l in k.lower()]
            for key, info in matches[:2]:
                sc = 'g' if info.get('sentiment')=='positive' else ('r' if info.get('sentiment')=='negative' else 'o')
                st.markdown(f"""
                <div class="kcard kcard-p">
                  <div class="ai-label">✦ GEN-Z DATASET MATCH</div>
                  <div class="slang-badge">✦ {key}</div>
                  <p style="color:#e0e0f0;margin:0 0 0.5rem">{info.get('meaning','')}</p>
                  <div class="pill-row">
                    <span class="pill">{info.get('category','')}</span>
                    <span class="pill {sc}">{info.get('sentiment','')}</span>
                    <span class="pill t">via {info.get('origin','')}</span>
                  </div>
                </div>""", unsafe_allow_html=True)

            mode_map = {
                "Auto-detect (Smart)": "Auto-detect if this is Gen-Z slang, Asian phrase, cultural idiom, or other. Label it clearly first.",
                "Gen-Z Slang Deep Dive": "Deep dive: TikTok/social media roots, how it spread virally, generational context.",
                "Asian Language & Culture": "Analyse through Chinese, Japanese, or Korean cultural lens.",
                "Cross-Cultural Bridge": "Show how Boomers, Millennials, Gen-Z, and Gen-Alpha interpret this differently.",
                "Etymology & History": "Deep etymological dive: word origins, meaning evolution, linguistic significance.",
                "Explain to 3 Generations": "Explain this to a 65-year-old grandparent, a 35-year-old parent, and a 16-year-old separately.",
            }
            prompt = (f'Decode: "{term}"\n\n{mode_map.get(mode,"")}\n\n'
                      "Structure:\n**📌 Meaning** — 1-2 clear sentences\n"
                      "**🌍 Cultural/Generational Context** — origin, who uses it\n"
                      "**🀄 Asian Equivalent** — Chinese/Japanese/Korean equivalent with script + romanization\n"
                      "**💬 Example sentence** — natural usage\n"
                      "**⚠️ When NOT to use** — context warnings\n"
                      "**✨ Vibe** — positive/negative/neutral + 1-line reason")
            with st.spinner("Kotodama is decoding across cultures..."):
                reply = ai(prompt)
            st.session_state['decode_result'] = reply

        if 'decode_result' in st.session_state:
            st.markdown(f'<div class="ai-out"><div class="ai-label">✦ KOTODAMA AI ANALYSIS</div>{st.session_state["decode_result"].replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="sec-head" style="font-size:1rem;margin-top:0">💡 Try These</div>', unsafe_allow_html=True)
        examples = [
            ("no cap","Gen-Z · Truth"), ("加油","Chinese · Energy"),
            ("yabai","Japanese · Slang"), ("눈치","Korean · Social"),
            ("jugaad","Hindi · Innovation"), ("saudade","Portuguese"),
            ("wabi-sabi","Japanese · Art"), ("rizz","Gen-Z · Dating"),
            ("躺平","Chinese · Burnout"), ("schadenfreude","German"),
            ("bawal","Urdu/Hindi · Gen-Z"), ("草","Japanese · LOL"),
        ]
        html = "".join([f'<div style="display:inline-flex;align-items:center;gap:7px;background:var(--surf);border:1px solid var(--border);border-radius:10px;padding:6px 12px;margin:3px;font-size:0.84rem;color:#c8b8ff;white-space:nowrap">{p} <span style="color:var(--dim);font-size:0.73rem">{l}</span></div>' for p,l in examples])
        st.markdown(html, unsafe_allow_html=True)

        st.markdown('<div class="sec-head" style="font-size:1rem;margin-top:1.5rem">📊 Live Stats</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.metric("Records", f"{len(slang_df):,}")
            st.metric("Languages", str(len(WORLD_LANGUAGES)))
        with c2:
            st.metric("Total Terms", f"{len(slang_dict):,}")
            st.metric("Idioms", str(len(BUILTIN_IDIOMS)))

        if not slang_stats.empty:
            st.markdown('<div class="sec-head" style="font-size:1rem;margin-top:1.5rem">🔥 Trending</div>', unsafe_allow_html=True)
            top = slang_stats.head(14)
            mx  = top['count'].max()
            wc  = '<div style="line-height:2.4">'
            for _, row in top.iterrows():
                sz = 0.75 + (row['count']/mx)*1.3
                wc += f'<span class="wc-word" style="font-size:{sz:.2f}rem">{row["slang_term"]}</span> '
            st.markdown(wc + '</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# TAB 2 — LANGUAGE EXPLORER
# ══════════════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown('<div class="sec-head">🌏 World Language & Culture Explorer</div>', unsafe_allow_html=True)
    st.markdown("<p style='color:var(--muted);margin-top:-0.5rem'>Explore untranslatable words, Gen-Z slang, and cultural concepts from 10 world languages — all from local dataset, instant.</p>", unsafe_allow_html=True)

    lang_keys = list(WORLD_LANGUAGES.keys())
    if 'sel_lang' not in st.session_state:
        st.session_state['sel_lang'] = lang_keys[0]

    btn_cols = st.columns(5)
    for i, lk in enumerate(lang_keys):
        ld = WORLD_LANGUAGES[lk]
        with btn_cols[i % 5]:
            if st.button(f"{ld['flag']} {lk}", key=f"lb_{lk}", use_container_width=True):
                st.session_state['sel_lang'] = lk

    st.markdown("<br>", unsafe_allow_html=True)
    sel = st.session_state.get('sel_lang', lang_keys[0])
    ld  = WORLD_LANGUAGES[sel]

    st.markdown(f"""
    <div class="kcard kcard-t" style="padding:1.2rem 1.6rem;margin-bottom:1.5rem">
      <div style="display:flex;align-items:center;gap:16px">
        <div style="font-size:3rem">{ld['flag']}</div>
        <div>
          <div style="font-family:'Syne';font-size:1.4rem;font-weight:800">{ld['name']}</div>
          <div style="color:var(--muted);font-size:0.84rem">{len(ld['phrases'])} phrases · Instant from dataset · Click any for AI deep dive</div>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    cats = ["All"] + sorted(set(p['category'] for p in ld['phrases']))
    sel_cat = st.selectbox("Category", cats, label_visibility="collapsed")
    to_show = ld['phrases'] if sel_cat == "All" else [p for p in ld['phrases'] if p['category'] == sel_cat]

    card_cols = st.columns(2)
    cc_cycle = ['kcard-p','kcard-s','kcard-t','kcard-q']
    for i, phrase in enumerate(to_show):
        cc = cc_cycle[i % 4]
        with card_cols[i % 2]:
            st.markdown(f"""
            <div class="kcard {cc}">
              <div style="display:flex;justify-content:space-between;align-items:flex-start">
                <div>
                  <div style="font-family:'Syne';font-size:1.6rem;font-weight:800;color:#c8b8ff">{phrase['phrase']}</div>
                  <div style="color:#8080c0;font-size:0.84rem;font-style:italic;margin:2px 0 4px">{phrase.get('romanized','')} — "{phrase.get('literal','')}"</div>
                </div>
                <span class="pill">{phrase['category']}</span>
              </div>
              <p style="color:#e0e0f0;font-size:0.97rem;margin:0.5rem 0 0.4rem;line-height:1.5">{phrase['meaning']}</p>
              <p style="color:var(--muted);font-size:0.8rem;margin:0">💡 {phrase.get('usage','')}</p>
            </div>""", unsafe_allow_html=True)

            if st.button("✦ AI Deep Dive", key=f"ldd_{sel}_{i}", use_container_width=True):
                with st.spinner(f"Analysing {phrase['phrase']}..."):
                    reply = ai(
                        f"Rich cultural analysis of '{phrase['phrase']}' ({ld['name']}, meaning: {phrase['meaning']}).\n"
                        "Cover:\n1. Deep cultural significance\n2. How it reflects society's values\n"
                        "3. Gen-Z equivalent or internet culture connection\n"
                        "4. English/Urdu equivalent and what's lost in translation\n"
                        "5. Creative real-life example\n~200 words."
                    )
                st.markdown(f'<div class="ai-out"><div class="ai-label">✦ DEEP DIVE — {phrase["phrase"]}</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

    # Cross-language concept finder
    st.markdown('<div class="sec-head" style="margin-top:2.5rem">🔗 Cross-Language Concept Finder</div>', unsafe_allow_html=True)
    concept = st.text_input("concept", placeholder="e.g. 'feeling happy but sad', 'hard work', 'best friend'", label_visibility="collapsed")
    sel_langs = st.multiselect("Compare in languages",
        [v['name'] for v in WORLD_LANGUAGES.values()],
        default=["Chinese (Mandarin)", "Japanese", "Korean", "Urdu (Pakistan)"],
        label_visibility="collapsed")

    if st.button("🌐 Compare Across Languages") and concept.strip():
        langs_str = ", ".join(sel_langs) if sel_langs else "Chinese, Japanese, Korean, Urdu, Hindi"
        with st.spinner("Searching across languages..."):
            reply = ai(
                f"How do these languages express '{concept}'?\nLanguages: {langs_str}\n\n"
                "For each: native script + romanization + literal translation + cultural insight + modern Gen-Z usage if any.\n"
                "Format clearly. Use real phrases."
            )
        st.markdown(f'<div class="ai-out"><div class="ai-label">✦ CROSS-LANGUAGE — "{concept.upper()}"</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# TAB 3 — ANALYTICS
# ══════════════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown('<div class="sec-head">📊 Slang Analytics Dashboard</div>', unsafe_allow_html=True)

    if not DATA_OK:
        st.info("Place genz_slang_usage_2020_2025.csv next to app.py to see analytics.")
    else:
        m1,m2,m3,m4,m5 = st.columns(5)
        with m1: st.metric("Total Records", f"{len(slang_df):,}")
        with m2: st.metric("Unique Terms", f"{slang_df['slang_term'].nunique():,}")
        with m3: st.metric("Top Platform", slang_df['origin_platform'].mode()[0] if 'origin_platform' in slang_df.columns else "—")
        with m4:
            pos = round((slang_df['sentiment']=='positive').mean()*100,1) if 'sentiment' in slang_df.columns else 0
            st.metric("Positive %", f"{pos}%")
        with m5:
            avg_v = round(slang_df['virality_score'].mean(),4) if 'virality_score' in slang_df.columns else 0
            st.metric("Avg Virality", f"{avg_v}")

        col1, col2 = st.columns(2, gap="large")
        with col1:
            top12 = slang_stats.head(12).sort_values('count')
            fig = go.Figure(go.Bar(x=top12['count'], y=top12['slang_term'], orientation='h',
                marker=dict(color=top12['count'],colorscale=[[0,'#2a1d6e'],[1,'#7c5cfc']],showscale=False),
                text=top12['count'].apply(lambda x:f'{x:,}'), textposition='outside',
                textfont=dict(color='#7070a0',size=11)))
            fig.update_layout(title='Top 12 Slang by Usage', **PLY, height=420)
            st.plotly_chart(fig, use_container_width=True)

            if 'sentiment' in slang_df.columns:
                sc = slang_df['sentiment'].value_counts()
                fig2 = go.Figure(go.Pie(labels=sc.index, values=sc.values, hole=0.58,
                    marker=dict(colors=['#5cfca0','#fc5c5c','#fcbc5c']),
                    textfont=dict(color='#e0e0f0',size=12)))
                fig2.update_layout(title='Sentiment Distribution', **PLY, height=300,
                    legend=dict(font=dict(color='#7070a0')))
                st.plotly_chart(fig2, use_container_width=True)

        with col2:
            if 'year' in slang_df.columns:
                top5 = slang_stats.head(5)['slang_term'].tolist()
                yt = slang_df[slang_df['slang_term'].isin(top5)].groupby(['year','slang_term']).size().reset_index(name='count')
                fig3 = px.line(yt, x='year', y='count', color='slang_term',
                    color_discrete_sequence=PAL, title='Top 5 Trends (2020–2025)', markers=True)
                fig3.update_layout(**PLY, height=330, legend=dict(font=dict(color='#7070a0')))
                st.plotly_chart(fig3, use_container_width=True)

            if 'origin_platform' in slang_df.columns:
                pc = slang_df['origin_platform'].value_counts().head(6)
                fig4 = go.Figure(go.Bar(x=pc.index, y=pc.values, marker_color=PAL[:len(pc)],
                    text=pc.values, textposition='outside', textfont=dict(color='#7070a0',size=11)))
                fig4.update_layout(title='Origin by Platform', **PLY, height=310)
                st.plotly_chart(fig4, use_container_width=True)

        if 'region' in slang_df.columns:
            st.markdown('<div class="sec-head">🗺️ Usage by Region</div>', unsafe_allow_html=True)
            rc = slang_df['region'].value_counts().head(15)
            fig5 = go.Figure(go.Bar(x=rc.values, y=rc.index, orientation='h',
                marker=dict(color=rc.values,colorscale=[[0,'#1a1a3e'],[1,'#5cfcca']],showscale=False),
                text=rc.values, textposition='outside', textfont=dict(color='#7070a0',size=11)))
            fig5.update_layout(title='Top Regions', **PLY, height=460)
            st.plotly_chart(fig5, use_container_width=True)

        if 'user_age_group' in slang_df.columns:
            st.markdown('<div class="sec-head">👥 Usage by Age Group</div>', unsafe_allow_html=True)
            ac = slang_df['user_age_group'].value_counts()
            fig6 = go.Figure(go.Bar(x=ac.index, y=ac.values,
                marker_color=['#7c5cfc','#5cfcca','#fc5c8a','#fcbc5c','#5cfca0'],
                text=ac.values, textposition='outside', textfont=dict(color='#7070a0',size=12)))
            fig6.update_layout(title='Usage by Age Group', **PLY, height=320)
            st.plotly_chart(fig6, use_container_width=True)

        if all(c in slang_df.columns for c in ['lifecycle_phase','sentiment','virality_score']):
            st.markdown('<div class="sec-head">🔥 Virality Heatmap</div>', unsafe_allow_html=True)
            pv = slang_df.groupby(['lifecycle_phase','sentiment'])['virality_score'].mean().reset_index()\
                   .pivot(index='lifecycle_phase',columns='sentiment',values='virality_score').fillna(0)
            fig7 = go.Figure(go.Heatmap(z=pv.values, x=pv.columns.tolist(), y=pv.index.tolist(),
                colorscale=[[0,'#0f0f1c'],[0.5,'#3d2ca0'],[1,'#7c5cfc']],
                text=pv.values.round(4), texttemplate='%{text}',
                textfont=dict(color='#e0e0f0',size=11)))
            fig7.update_layout(title='Virality: Lifecycle × Sentiment', **PLY)
            st.plotly_chart(fig7, use_container_width=True)


# ══════════════════════════════════════════════════════════════════
# TAB 4 — CULTURAL PHRASES
# ══════════════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown('<div class="sec-head">🌍 Cultural Phrases Database</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([4,6], gap="large")

    with col1:
        langs_av = ["All"] + sorted(cultural_df['Language'].unique()) if not cultural_df.empty and 'Language' in cultural_df.columns else ["All"]
        cats_av  = ["All"] + sorted(cultural_df['Category'].unique()) if not cultural_df.empty and 'Category' in cultural_df.columns else ["All"]
        sl = st.selectbox("Language", langs_av)
        sc2 = st.selectbox("Category", cats_av)
        sp  = st.text_input("Search phrase", placeholder="Search...", label_visibility="collapsed")

        fil = cultural_df.copy() if not cultural_df.empty else pd.DataFrame()
        if not fil.empty:
            if sl != "All": fil = fil[fil['Language']==sl]
            if sc2 != "All": fil = fil[fil['Category']==sc2]
            if sp: fil = fil[fil['Text'].str.contains(sp, case=False, na=False)]
        st.markdown(f"<p style='color:var(--muted);font-size:0.82rem'>{len(fil)} phrases</p>", unsafe_allow_html=True)

        if not cultural_df.empty and 'Language' in cultural_df.columns:
            lc = cultural_df['Language'].value_counts().head(8)
            fig = go.Figure(go.Bar(x=lc.values, y=lc.index, orientation='h', marker_color='#7c5cfc'))
            fig.update_layout(title='Phrases by Language', **PLY, height=280)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        if cultural_df.empty:
            st.markdown('<div class="tip-box">Load cultural.csv to explore phrases.</div>', unsafe_allow_html=True)
        elif fil.empty:
            st.markdown('<div class="tip-box">No phrases match. Try different filters.</div>', unsafe_allow_html=True)
        else:
            cc_map = {'Proverb':'kcard-p','Folk Tale':'kcard-s','Poem':'kcard-t','Song':'kcard-q'}
            for _, row in fil.head(12).iterrows():
                cc = cc_map.get(str(row.get('Category','')), 'kcard-p')
                ann = str(row.get('Annotations',''))[:100]
                st.markdown(f"""
                <div class="kcard {cc}">
                  <div style="font-size:1rem;color:#e0e0f0;line-height:1.5">{row.get('Text','')}</div>
                  <div class="pill-row" style="margin-top:0.5rem">
                    <span class="pill t">{row.get('Language','')}</span>
                    <span class="pill">{row.get('Category','')}</span>
                  </div>
                  <p style="color:var(--muted);font-size:0.8rem;margin:0.3rem 0 0">{ann}</p>
                </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sec-head">✦ Global Concept Finder (AI)</div>', unsafe_allow_html=True)
    concept2 = st.text_input("gc2", placeholder="e.g. 'hospitality', 'respect', 'hard work'", label_visibility="collapsed")
    if st.button("🌐 Find Global Equivalents") and concept2.strip():
        with st.spinner("Searching cultures..."):
            reply = ai(
                f"How do these cultures express '{concept2}'?\n"
                "Cultures: Pakistan/Urdu, China, Japan, South Korea, India/Hindi, Arab World, Brazil, Germany\n\n"
                "For each: native phrase (script + romanization) + English meaning + cultural insight. Be specific."
            )
        st.markdown(f'<div class="ai-out"><div class="ai-label">✦ GLOBAL CONCEPT — {concept2.upper()}</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# TAB 5 — QUIZ
# ══════════════════════════════════════════════════════════════════
with tabs[4]:
    st.markdown('<div class="sec-head">🧠 Global Language IQ Quiz</div>', unsafe_allow_html=True)

    quiz_pool = []
    for term, data in list(slang_dict.items())[:300]:
        quiz_pool.append({'term': term, 'meaning': data.get('meaning',''), 'type': 'Gen-Z Slang'})
    for lk, ld in WORLD_LANGUAGES.items():
        for p in ld['phrases']:
            quiz_pool.append({'term': f"{ld['flag']} {p['phrase']} ({p.get('romanized','')})",
                              'meaning': p['meaning'], 'type': ld['name']})
    for t, info in BUILTIN_IDIOMS.items():
        quiz_pool.append({'term': f"📖 {t}", 'meaning': info['meaning'], 'type': 'Idiom'})

    if len(quiz_pool) < 4:
        st.info("Not enough data.")
    else:
        if 'qs' not in st.session_state:
            st.session_state.qs = dict(score=0,total=0,streak=0,best=0,
                                        answered=False,current=None,options=[],correct_idx=None,
                                        selected=None,history=[])
        qs = st.session_state.qs

        qtype = st.radio("Quiz focus", ["All","Gen-Z Slang","Asian Languages","Idioms"], horizontal=True, label_visibility="collapsed")

        def get_pool():
            if qtype == "Gen-Z Slang": return [q for q in quiz_pool if q['type']=='Gen-Z Slang']
            elif qtype == "Asian Languages": return [q for q in quiz_pool if q['type'] in ['Chinese (Mandarin)','Japanese','Korean']]
            elif qtype == "Idioms": return [q for q in quiz_pool if q['type']=='Idiom']
            return quiz_pool

        def new_q():
            pool = get_pool()
            if len(pool) < 4: pool = quiz_pool
            correct = random.choice(pool)
            wrongs  = random.sample([q for q in pool if q['meaning'] != correct['meaning']], min(3, len(pool)-1))
            opts    = [correct['meaning']] + [w['meaning'] for w in wrongs]
            random.shuffle(opts)
            qs.update(current=correct, options=opts,
                      correct_idx=opts.index(correct['meaning']),
                      answered=False, selected=None)

        if qs['current'] is None: new_q()

        sc1,sc2,sc3,sc4 = st.columns(4)
        with sc1: st.metric("Score", f"{qs['score']}/{qs['total']}")
        with sc2: st.metric("Accuracy", f"{int(qs['score']/qs['total']*100)}%" if qs['total'] else "—")
        with sc3: st.metric("Streak", f"🔥{qs['streak']}")
        with sc4: st.metric("Best", f"⭐{qs['best']}")
        if qs['total'] > 0: st.progress(qs['score']/qs['total'])

        if qs['current']:
            q = qs['current']
            st.markdown(f"""
            <div class="kcard" style="text-align:center;padding:2rem 1.5rem">
              <p style="color:var(--muted);font-size:0.8rem;letter-spacing:0.1em;margin:0 0 0.5rem">WHAT DOES THIS MEAN?</p>
              <div class="slang-badge" style="font-size:1.7rem">{q['term']}</div>
              <div class="pill-row" style="justify-content:center;margin-top:0.5rem">
                <span class="pill t">{q['type']}</span>
              </div>
            </div>""", unsafe_allow_html=True)

            for i, opt in enumerate(qs['options']):
                if not qs['answered']:
                    if st.button(opt, key=f"qo_{i}", use_container_width=True):
                        qs['answered'] = True; qs['selected'] = i; qs['total'] += 1
                        correct = (i == qs['correct_idx'])
                        if correct:
                            qs['score'] += 1; qs['streak'] += 1
                            qs['best'] = max(qs['streak'], qs['best'])
                            st.success(f"✅ Correct! {'🔥 Streak: '+str(qs['streak']) if qs['streak']>1 else ''}")
                        else:
                            qs['streak'] = 0
                            st.error(f"❌ Answer: **{qs['options'][qs['correct_idx']]}**")
                        qs['history'].append({'term':q['term'],'correct':correct,'type':q['type']})
                        st.rerun()
                else:
                    cls = 'q-ok' if i==qs['correct_idx'] else ('q-bad' if i==qs['selected'] else 'q-dim')
                    st.markdown(f'<div class="q-opt {cls}">{opt}</div>', unsafe_allow_html=True)

            if qs['answered']:
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("→ Next Question", use_container_width=True): new_q(); st.rerun()
                with c2:
                    if st.button("🔄 Reset", use_container_width=True):
                        st.session_state.qs = dict(score=0,total=0,streak=0,best=0,
                            answered=False,current=None,options=[],correct_idx=None,selected=None,history=[])
                        st.rerun()


# ══════════════════════════════════════════════════════════════════
# TAB 6 — SENTENCE LAB
# ══════════════════════════════════════════════════════════════════
with tabs[5]:
    st.markdown('<div class="sec-head">✍️ Sentence Decoder Lab</div>', unsafe_allow_html=True)
    st.markdown("<p style='color:var(--muted);margin-top:-0.5rem'>Paste any sentence — Gen-Z, multilingual, mixed Urdu-English, Japanese slang. Kotodama decodes everything.</p>", unsafe_allow_html=True)

    sentence = st.text_area("s", height=110, label_visibility="collapsed",
        placeholder="e.g. 'That was bussin no cap, giving main character energy'\nor 'Aaj ki meeting bilkul bawal thi yaar'\nor '彼女はマジやばい、完全に推しだわ 草'")

    r1, r2 = st.columns(2)
    with r1:
        style = st.radio("Style", ["Word-by-word breakdown","Natural translation",
                                    "Explain to a Boomer","Academic analysis",
                                    "Explain to a Parent/Teacher"], label_visibility="collapsed")
    with r2:
        lang_f = st.radio("Language focus", ["Auto-detect","English/Gen-Z",
                                              "Asian languages","South Asian (Urdu/Hindi)",
                                              "Mixed code-switching"], label_visibility="collapsed")

    if st.button("✦ Decode Sentence", use_container_width=False) and sentence.strip():
        found = [(k,v) for k,v in slang_dict.items() if k.lower() in sentence.lower()]
        lf    = [(k,v) for k,v in lang_lookup.items() if k in sentence.lower()]

        all_m = found[:4] + [(k, {'meaning':v['meaning'],'category':v.get('category',''),'sentiment':'neutral','origin':v.get('language',''),'lifecycle':''}) for k,v in lf[:3]]
        if all_m:
            mc = st.columns(min(len(all_m), 4))
            for i, (term, data) in enumerate(all_m):
                sc = 'g' if data.get('sentiment')=='positive' else ('r' if data.get('sentiment')=='negative' else 'o')
                with mc[i%4]:
                    st.markdown(f"""<div class="kcard kcard-p" style="padding:0.9rem">
                      <div style="font-family:'Syne';font-weight:700;color:#c8b8ff;font-size:0.93rem">✦ {term}</div>
                      <p style="color:var(--muted);font-size:0.78rem;margin:4px 0">{data.get('meaning','')[:55]}</p>
                      <span class="pill {sc}" style="margin-top:4px;display:inline-block">{data.get('origin','')}</span>
                    </div>""", unsafe_allow_html=True)

        style_map = {
            "Word-by-word breakdown": "Annotate each term: [TERM] → meaning → language → connotation.",
            "Natural translation": "Rewrite in clear English preserving tone, then explain nuances.",
            "Explain to a Boomer": "Explain to a Baby Boomer using their era analogies. Be warm.",
            "Academic analysis": "Sociolinguistic analysis: code-switching, semantic drift, register.",
            "Explain to a Parent/Teacher": "Help a parent/teacher understand what their child/student is saying.",
        }
        lang_map = {
            "Auto-detect": "Detect and handle all languages present.",
            "English/Gen-Z": "Focus on English Gen-Z slang and internet culture.",
            "Asian languages": "Focus on Chinese, Japanese, Korean elements and cultural significance.",
            "South Asian (Urdu/Hindi)": "Focus on Urdu, Hindi, and South Asian cultural elements.",
            "Mixed code-switching": "Analyse the code-switching as a sociolinguistic phenomenon.",
        }

        with st.spinner("Decoding across languages and generations..."):
            reply = ai(
                f'Decode: "{sentence}"\n\nStyle: {style_map.get(style,"")}\nFocus: {lang_map.get(lang_f,"")}\n\n'
                "Also provide:\n- **Cultural Complexity Score**: 1-10\n"
                "- **Languages Detected**: list them\n- **Generation**: who likely said this\n"
                "- **Safe at work/school?**: Yes/No/Caution", max_tokens=900
            )
        st.markdown(f'<div class="ai-out"><div class="ai-label">✦ SENTENCE ANALYSIS</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-head" style="margin-top:2rem">🎨 Multi-Language Transformer</div>', unsafe_allow_html=True)
    plain = st.text_input("plain", placeholder="Enter a plain sentence to transform...", label_visibility="collapsed")
    gc1, gc2 = st.columns(2)
    with gc1:
        gen_style = st.selectbox("Transform into", [
            "Gen-Z English", "Gen-Z + Japanese slang (草/やばい)",
            "Pakistani Gen-Z (Urdu + English)", "Korean Gen-Z (갓생/존맛탱)",
            "Chinese Gen-Z (内卷/躺平)", "Full multilingual chaos 🌐"
        ])
    with gc2:
        intensity = st.select_slider("Intensity", ["Mild","Medium","Full send"], value="Medium")

    if st.button("🔥 Transform") and plain.strip():
        style_p = {
            "Gen-Z English": "Rewrite in Gen-Z English slang (no cap, bussin, slay, rizz, delulu etc.)",
            "Gen-Z + Japanese slang (草/やばい)": "Mix Gen-Z English with Japanese internet slang (草=lol, やばい=insane, 推し=fave). Add romaji in brackets.",
            "Pakistani Gen-Z (Urdu + English)": "Rewrite as Pakistani Gen-Z — mixing Urdu/English naturally (yaar, bawal, jugaad, pakka etc.)",
            "Korean Gen-Z (갓생/존맛탱)": "Mix English with Korean Gen-Z slang. Include hangul and romanization in brackets.",
            "Chinese Gen-Z (内卷/躺平)": "Mix English with Chinese Gen-Z terms (内卷, 躺平, 佛系). Add pinyin in brackets.",
            "Full multilingual chaos 🌐": "Mix slang from AT LEAST 4 languages naturally. Include a translation footnote.",
        }
        intensity_p = {"Mild":"Use 1-2 terms subtly.","Medium":"Use 3-4 terms naturally.","Full send":"Go absolutely all out — maximum slang."}
        with st.spinner("Cooking up multilingual magic..."):
            reply = ai(f'Transform: "{plain}"\nStyle: {style_p.get(gen_style,"")}\nIntensity: {intensity_p[intensity]}\n\n'
                       "Output:\n**Transformed**: [rewrite]\n**Terms used**: [term → meaning]\n**Vibe**: [1-line energy]")
        st.markdown(f'<div class="ai-out"><div class="ai-label">✦ TRANSFORMED — {gen_style.upper()}</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# TAB 7 — DICTIONARY
# ══════════════════════════════════════════════════════════════════
with tabs[6]:
    st.markdown('<div class="sec-head">📚 Complete Global Slang & Idiom Dictionary</div>', unsafe_allow_html=True)

    dc1,dc2,dc3,dc4 = st.columns(4)
    with dc1: search_d = st.text_input("🔍 Search", placeholder="Search...", label_visibility="collapsed")
    with dc2: src_f = st.selectbox("Source", ["All","Gen-Z Dataset","Built-in Idioms","Asian Languages"], label_visibility="collapsed")
    with dc3:
        cats_d = ["All"]+sorted(slang_df['term_category'].unique().tolist()) if not slang_df.empty and 'term_category' in slang_df.columns else ["All"]
        cat_d  = st.selectbox("Category", cats_d, label_visibility="collapsed")
    with dc4: sort_d = st.selectbox("Sort by", ["Most Used","Alphabetical","Highest Virality"], label_visibility="collapsed")

    combined = []
    if src_f in ["All","Gen-Z Dataset"] and not slang_stats.empty:
        for _, row in slang_stats.iterrows():
            t = row['slang_term']
            info = slang_dict.get(t,{})
            if search_d and search_d.lower() not in t.lower(): continue
            if cat_d != "All" and info.get('category','') != cat_d: continue
            combined.append({'term':t,'meaning':info.get('meaning',''),'source':'Gen-Z','sentiment':row['sentiment'],'count':row['count'],'virality':row['avg_virality'],'extra':info})

    if src_f in ["All","Built-in Idioms"]:
        for t, info in BUILTIN_IDIOMS.items():
            if search_d and search_d.lower() not in t.lower(): continue
            combined.append({'term':t,'meaning':info['meaning'],'source':'Idiom','sentiment':'neutral','count':0,'virality':0,'extra':info})

    if src_f in ["All","Asian Languages"]:
        for lk, ld in WORLD_LANGUAGES.items():
            for p in ld['phrases']:
                t = f"{ld['flag']} {p['phrase']}"
                if search_d and search_d.lower() not in p['phrase'].lower() and search_d.lower() not in p.get('romanized','').lower(): continue
                combined.append({'term':t,'meaning':p['meaning'],'source':ld['name'],'sentiment':'neutral','count':0,'virality':0,'extra':p})

    if sort_d == "Alphabetical": combined.sort(key=lambda x: x['term'].lower())
    elif sort_d == "Highest Virality": combined.sort(key=lambda x: x['virality'], reverse=True)
    else: combined.sort(key=lambda x: x['count'], reverse=True)

    st.markdown(f"<p style='color:var(--muted);font-size:0.82rem'>{len(combined)} entries</p>", unsafe_allow_html=True)

    for entry in combined[:30]:
        sc = 'g' if entry['sentiment']=='positive' else ('r' if entry['sentiment']=='negative' else 'o')
        with st.expander(f"{entry['term']}  —  {entry['meaning'][:55]}{'…' if len(entry['meaning'])>55 else ''}"):
            ec1, ec2 = st.columns([4,1])
            with ec1:
                st.markdown(f"""
                <div style="color:#e0e0f0;font-size:0.97rem;margin-bottom:0.7rem;line-height:1.6">{entry['meaning']}</div>
                <div class="pill-row">
                  <span class="pill t">{entry['source']}</span>
                  <span class="pill {sc}">{entry['sentiment']}</span>
                  {f'<span class="pill">{entry["extra"].get("category","")}</span>' if entry["extra"].get("category") else ""}
                  {f'<span class="pill o">{entry["extra"].get("origin","")}</span>' if entry["extra"].get("origin") else ""}
                </div>
                {f'<p style="color:#8080c0;font-size:0.84rem;margin:0.4rem 0 0"><em>Romanized:</em> {entry["extra"].get("romanized","")} | <em>Literal:</em> {entry["extra"].get("literal","")}</p>' if entry["extra"].get("romanized") else ""}
                """, unsafe_allow_html=True)
            with ec2:
                if entry['count'] > 0:
                    st.metric("Uses", f"{entry['count']:,}")
                    st.metric("Virality", f"{entry['virality']:.4f}")

            if st.button(f"✦ AI Deep Dive", key=f"dd_{entry['term'][:10]}_{id(entry)}"):
                with st.spinner("Researching..."):
                    reply = ai(f"Rich analysis of '{entry['term']}' (meaning: '{entry['meaning']}', source: {entry['source']}).\n"
                               "Cover: origin story, cultural significance, Gen-Z or Asian language connection, "
                               "correct usage, misuse warnings, creative example. ~150 words. Be specific.")
                st.markdown(f'<div class="ai-out"><div class="ai-label">✦ DEEP DIVE</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# TAB 8 — TRANSLATOR
# ══════════════════════════════════════════════════════════════════
with tabs[7]:
    st.markdown('<div class="sec-head">🔄 Generational & Cultural Translator</div>', unsafe_allow_html=True)

    tr = st.text_area("t", placeholder="Enter text to translate or explain...", height=100, label_visibility="collapsed")

    tc1, tc2 = st.columns(2, gap="large")
    with tc1:
        st.markdown("**Generational Translator**")
        from_g = st.selectbox("From", ["Gen-Z","Millennial","Gen-X","Boomer","Pakistani Gen-Z","Chinese Gen-Z","Japanese Gen-Z","Korean Gen-Z"])
        to_g   = st.selectbox("To",   ["Boomer","Millennial","Gen-Z","Gen-X","Pakistani Gen-Z","Chinese Gen-Z","Japanese Gen-Z","Korean Gen-Z"])
        if st.button("🔄 Translate Generationally") and tr.strip():
            with st.spinner("Bridging generations..."):
                reply = ai(f'Translate from {from_g} to {to_g}: "{tr}"\n\n'
                           "Rewrite naturally for that generation. Explain 3 key choices. "
                           "If translating to/from Asian generations, include appropriate slang with romanization.")
            st.markdown(f'<div class="ai-out"><div class="ai-label">✦ {from_g.upper()} → {to_g.upper()}</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

    with tc2:
        st.markdown("**Cultural Explainer**")
        target_c = st.selectbox("Explain for", [
            "Pakistani / Urdu speaker","Indian / Hindi speaker",
            "Chinese / Mandarin speaker","Japanese speaker","Korean speaker",
            "Arab / Arabic speaker","Brazilian / Portuguese speaker","German speaker","French speaker",
        ])
        formality = st.select_slider("Formality", ["Very casual","Casual","Neutral","Formal"], value="Casual")
        if st.button("🌍 Explain Cross-Culturally") and tr.strip():
            with st.spinner("Bridging cultures..."):
                reply = ai(
                    f'Explain to someone from a {target_c} background: "{tr}"\n\nFormality: {formality}\n\n'
                    "Include:\n1. Clear meaning\n2. Cultural context needed\n"
                    "3. Closest equivalent in their language (native script + romanization)\n"
                    "4. Cultural sensitivities\n5. Respectful/neutral/offensive in their culture?"
                )
            st.markdown(f'<div class="ai-out"><div class="ai-label">✦ FOR {target_c.upper()}</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

    # Phrase of the Day
    st.markdown('<div class="sec-head" style="margin-top:2.5rem">✨ Phrase of the Day</div>', unsafe_allow_html=True)
    today = datetime.now().strftime("%Y-%m-%d")
    if 'potd' not in st.session_state or st.session_state.get('potd_date') != today:
        random.seed(today)
        if random.random() > 0.5 and slang_dict:
            pt = random.choice(list(slang_dict.keys()))
            pi = slang_dict[pt]
            st.session_state['potd'] = ('slang', pt, pi)
        else:
            lk = random.choice(list(WORLD_LANGUAGES.values()))
            ph = random.choice(lk['phrases'])
            st.session_state['potd'] = ('lang', f"{lk['flag']} {ph['phrase']}", ph)
        st.session_state['potd_date'] = today

    ptype, pt, pi = st.session_state['potd']
    pc1, pc2 = st.columns([3,2])
    with pc1:
        if ptype == 'slang':
            sc = 'g' if pi.get('sentiment')=='positive' else ('r' if pi.get('sentiment')=='negative' else 'o')
            st.markdown(f"""<div class="kcard kcard-t" style="padding:1.5rem">
              <p style="color:var(--muted);font-size:0.72rem;letter-spacing:0.1em;margin:0 0 0.5rem">PHRASE OF THE DAY — {today}</p>
              <div class="slang-badge">{pt}</div>
              <p style="color:#e0e0f0;margin:0.5rem 0">{pi.get('meaning','')}</p>
              <div class="pill-row"><span class="pill">{pi.get('category','')}</span><span class="pill {sc}">{pi.get('sentiment','')}</span><span class="pill t">{pi.get('origin','')}</span></div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""<div class="kcard kcard-t" style="padding:1.5rem">
              <p style="color:var(--muted);font-size:0.72rem;letter-spacing:0.1em;margin:0 0 0.5rem">PHRASE OF THE DAY — {today}</p>
              <div class="slang-badge">{pt}</div>
              <p style="color:#8080c0;font-size:0.84rem;margin:4px 0">{pi.get('romanized','')} — "{pi.get('literal','')}"</p>
              <p style="color:#e0e0f0;margin:0.4rem 0">{pi.get('meaning','')}</p>
              <p style="color:var(--muted);font-size:0.81rem">💡 {pi.get('usage','')}</p>
            </div>""", unsafe_allow_html=True)
    with pc2:
        if st.button("✦ Tell me a story"):
            with st.spinner("Writing..."):
                reply = ai(f"Write 2 short micro-stories (3 sentences each) using '{pt}' (meaning: {pi.get('meaning','')}).\n"
                           "Story 1: Modern Gen-Z/social media. Story 2: Traditional cultural context. Be vivid and specific.")
            st.markdown(f'<div class="ai-out"><div class="ai-label">✦ STORY TIME</div>{reply.replace(chr(10),"<br>")}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer">
  <div class="footer-logo">✦ Kotodama AI</div>
  <p style="color:var(--dim);font-size:0.78rem;margin:6px 0 0;line-height:1.7">
    Gen-Z Slang 2020–2025 (535K records) · Cultural Multilingual Dataset ·
    {len(WORLD_LANGUAGES)} World Languages · {len(BUILTIN_IDIOMS)} Idioms · Google Gemini AI · Streamlit
  </p>
  <p style="color:var(--dim);font-size:0.72rem;margin:4px 0 0">
    言霊 — <em>Kotodama</em>: the spirit of language &nbsp;·&nbsp;
    🀄 Chinese &nbsp; 🎌 Japanese &nbsp; 🇰🇷 Korean &nbsp; 🕌 Arabic &nbsp; 🇵🇰 Urdu &nbsp; 🇮🇳 Hindi &nbsp; 🇧🇷 Portuguese &nbsp; 🇩🇪 German
  </p>
</div>
""", unsafe_allow_html=True)
