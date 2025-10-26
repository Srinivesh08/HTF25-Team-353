import streamlit as st
import requests
import json
from datetime import datetime
import pandas as pd
import mysql.connector
from mysql.connector import Error
import base64
import os
import re

st.set_page_config(page_title="Fact-Check Platform", page_icon="🔍", layout="wide")

# Futuristic Munify-style CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* Hide Streamlit elements */
.reportview-container .main footer {visibility: hidden;}
.stDeployButton {display:none;}
footer {visibility: hidden;}
#stDecoration {display:none;}

/* Global styles */
.stApp {
    background: linear-gradient(rgba(10, 10, 10, 0.7), rgba(26, 26, 46, 0.8)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
    font-family: 'Inter', sans-serif;
}

/* Login page background */
.login-page {
    background: linear-gradient(rgba(10, 10, 10, 0.7), rgba(26, 26, 46, 0.8)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
}

/* Dashboard background */
.dashboard-page {
    background: linear-gradient(rgba(10, 10, 10, 0.7), rgba(26, 26, 46, 0.8)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
}

/* Main container */
.main .block-container {
    padding: 2rem 3rem;
    background: rgba(255, 255, 255, 0.02);
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

/* Headers */
h1, h2, h3 {
    color: #ffffff !important;
    font-weight: 600 !important;
    text-shadow: 0 0 20px rgba(64, 224, 208, 0.3);
}

h1 {
    background: linear-gradient(45deg, #40e0d0, #48cae4, #0077b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* Sidebar - will be overridden by dynamic CSS */
.css-1d391kg {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%) !important;
    border-right: 1px solid rgba(64, 224, 208, 0.2);
}

.css-1d391kg .css-1v0mbdj {
    color: #40e0d0 !important;
    font-weight: 500;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(45deg, #40e0d0, #48cae4) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(64, 224, 208, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(64, 224, 208, 0.5) !important;
}

/* Form elements */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > select {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(64, 224, 208, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    backdrop-filter: blur(10px) !important;
    height: 50px !important;
    padding: 12px 16px !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #40e0d0 !important;
    box-shadow: 0 0 0 2px rgba(64, 224, 208, 0.2) !important;
}

/* Cards */
.stContainer {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(64, 224, 208, 0.2) !important;
    border-radius: 15px !important;
    padding: 1.5rem !important;
    backdrop-filter: blur(15px) !important;
    margin: 1rem 0 !important;
}

/* Dashboard Cards */
.card {
    background-color: rgba(255, 255, 255, 0.05);
    border-radius: 20px;
    padding: 30px;
    margin: 15px 0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    border: 1px solid rgba(64, 224, 208, 0.2);
}

.card:hover {
    transform: scale(1.02);
    box-shadow: 0 6px 20px rgba(64, 224, 208, 0.3);
}

.card-title {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 10px;
    color: #40e0d0;
}

.card-subtitle {
    font-size: 16px;
    color: #aaa;
    margin-bottom: 20px;
}

/* Profile menu */
.profile-menu {
    position: fixed;
    top: 1rem;
    right: 1rem;
    z-index: 1000;
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    border-radius: 50px;
    padding: 0.5rem 1rem;
    border: 1px solid rgba(64, 224, 208, 0.3);
}

/* Profile dropdown menu buttons */
.profile-dropdown-btn button {
    background: rgba(255, 255, 255, 0.1) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    width: 100% !important;
    text-align: left !important;
    margin: 2px 0 !important;
    padding: 0.3rem 0.8rem !important;
    font-size: 0.9rem !important;
}

.profile-dropdown-btn button:hover {
    background: rgba(255, 255, 255, 0.2) !important;
    transform: none !important;
    box-shadow: none !important;
}

/* Clickable links styling */
a {
    color: #40e0d0 !important;
    text-decoration: underline !important;
}

a:hover {
    color: #48cae4 !important;
}

/* Text */
p, div, span {
    color: #e0e0e0 !important;
}

.stMarkdown {
    color: #e0e0e0 !important;
}
</style>
""", unsafe_allow_html=True)

# Database connection
@st.cache_resource
def init_db():
    try:
        conn = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            database=st.secrets["mysql"]["database"]
        )
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL
            )
        """)
        
        # Add new columns if they don't exist
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN user_icon VARCHAR(255) DEFAULT '👤'")
        except:
            pass
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN wallpaper VARCHAR(255) DEFAULT 'default'")
        except:
            pass
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN theme_color VARCHAR(20) DEFAULT 'cyan'")
        except:
            pass
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN points INT DEFAULT 0")
        except:
            pass
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN premium BOOLEAN DEFAULT FALSE")
        except:
            pass
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS claims (
                id INT AUTO_INCREMENT PRIMARY KEY,
                text TEXT NOT NULL,
                evidence TEXT,
                category VARCHAR(50),
                timestamp DATETIME,
                upvotes INT DEFAULT 0,
                downvotes INT DEFAULT 0,
                author VARCHAR(50)
            )
        """)
        
        # Add author column if it doesn't exist
        try:
            cursor.execute("ALTER TABLE claims ADD COLUMN author VARCHAR(50)")
        except:
            pass
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS votes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50),
                claim_id INT,
                vote_type VARCHAR(10),
                UNIQUE(username, claim_id)
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS discussions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                claim_id INT,
                text TEXT,
                username VARCHAR(50),
                timestamp DATETIME
            )
        """)
        
        # Add username column if it doesn't exist
        try:
            cursor.execute("ALTER TABLE discussions ADD COLUMN username VARCHAR(50)")
        except:
            pass
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS badges (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                badge_name VARCHAR(50),
                earned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        conn.commit()
        return conn
    except Error as e:
        st.warning(f"⚠️ Database connection failed: {e}. Using session storage instead.")
        return None

# Initialize session state
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'page' not in st.session_state:
    st.session_state.page = "Home"
if 'claims' not in st.session_state:
    st.session_state.claims = []
if 'users' not in st.session_state:
    st.session_state.users = {}
if 'user_votes' not in st.session_state:
    st.session_state.user_votes = {}
if 'discussions' not in st.session_state:
    st.session_state.discussions = {}
if 'user_settings' not in st.session_state:
    st.session_state.user_settings = {'icon': '👤', 'wallpaper': 'default', 'theme': 'cyan'}

conn = init_db()

def save_uploaded_file(uploaded_file, username, file_type):
    if uploaded_file:
        user_dir = f"user_uploads/{username}"
        os.makedirs(user_dir, exist_ok=True)
        file_path = f"{user_dir}/{file_type}_{uploaded_file.name}"
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return file_path
    return None

def get_file_as_base64(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

def get_claims():
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM claims ORDER BY timestamp DESC")
        return cursor.fetchall()
    return st.session_state.claims

def add_claim(text, evidence, category, author):
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO claims (text, evidence, category, timestamp, author) VALUES (%s, %s, %s, %s, %s)",
            (text, evidence, category, datetime.now(), author)
        )
        conn.commit()
        # Award points for claim submission
        add_points(author, 10)
        # Check for badge upgrades
        points = get_user_points(author)
        new_badge = get_badge_level(points)
        award_badge(author, new_badge)
        return cursor.lastrowid
    else:
        new_claim = {
            'id': len(st.session_state.claims) + 1,
            'text': text,
            'evidence': evidence,
            'category': category,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'upvotes': 0,
            'downvotes': 0,
            'author': author
        }
        st.session_state.claims.append(new_claim)
        # Award points for claim submission
        add_points(author, 10)
        return new_claim['id']

def delete_claim(claim_id, username):
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM claims WHERE id = %s AND author = %s", (claim_id, username))
        cursor.execute("DELETE FROM votes WHERE claim_id = %s", (claim_id,))
        cursor.execute("DELETE FROM discussions WHERE claim_id = %s", (claim_id,))
        conn.commit()
        return cursor.rowcount > 0
    else:
        for i, claim in enumerate(st.session_state.claims):
            if claim['id'] == claim_id and claim.get('author') == username:
                st.session_state.claims.pop(i)
                # Remove related votes and discussions
                for user in st.session_state.user_votes:
                    if f"{claim_id}_vote" in st.session_state.user_votes[user]:
                        del st.session_state.user_votes[user][f"{claim_id}_vote"]
                if claim_id in st.session_state.discussions:
                    del st.session_state.discussions[claim_id]
                return True
        return False

def check_user_vote(username, claim_id):
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT vote_type FROM votes WHERE username = %s AND claim_id = %s", (username, claim_id))
        result = cursor.fetchone()
        return result[0] if result else None
    else:
        user_votes = st.session_state.user_votes.get(username, {})
        return user_votes.get(f"{claim_id}_vote")

def add_vote(username, claim_id, vote_type):
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO votes (username, claim_id, vote_type) VALUES (%s, %s, %s)",
            (username, claim_id, vote_type)
        )
        if vote_type == 'up':
            cursor.execute("UPDATE claims SET upvotes = upvotes + 1 WHERE id = %s", (claim_id,))
        else:
            cursor.execute("UPDATE claims SET downvotes = downvotes + 1 WHERE id = %s", (claim_id,))
        conn.commit()
        # Award points for voting
        add_points(username, 5)
        # Check for badge upgrades
        points = get_user_points(username)
        new_badge = get_badge_level(points)
        award_badge(username, new_badge)
    else:
        if username not in st.session_state.user_votes:
            st.session_state.user_votes[username] = {}
        st.session_state.user_votes[username][f"{claim_id}_vote"] = vote_type
        
        for claim in st.session_state.claims:
            if claim['id'] == claim_id:
                if vote_type == 'up':
                    claim['upvotes'] += 1
                else:
                    claim['downvotes'] += 1
                break
        # Award points for voting
        add_points(username, 5)

def verify_user(username, password):
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM users WHERE username = %s AND password = %s", (username, password))
        return cursor.fetchone() is not None
    else:
        return username in st.session_state.users and st.session_state.users[username] == password

def create_user(username, password):
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            conn.commit()
            return True
        except mysql.connector.IntegrityError:
            return False
    else:
        if username not in st.session_state.users:
            st.session_state.users[username] = password
            st.session_state.user_votes[username] = {}
            return True
        return False

def get_user_settings(username):
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT user_icon, wallpaper, theme_color FROM users WHERE username = %s", (username,))
            result = cursor.fetchone()
            return result if result else {'user_icon': '👤', 'wallpaper': 'default', 'theme_color': 'cyan'}
        except:
            return {'user_icon': '👤', 'wallpaper': 'default', 'theme_color': 'cyan'}
    return st.session_state.user_settings

def update_user_settings(username, icon, wallpaper, theme):
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE users SET user_icon = %s, wallpaper = %s, theme_color = %s WHERE username = %s",
                (icon, wallpaper, theme, username)
            )
            conn.commit()
        except:
            pass
    else:
        st.session_state.user_settings = {'icon': icon, 'wallpaper': wallpaper, 'theme': theme}

def get_dynamic_css(settings):
    wallpapers = {
        'default': 'linear-gradient(rgba(10, 10, 10, 0.7), rgba(26, 26, 46, 0.8)), url(\'https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80\')',
        'space': 'linear-gradient(135deg, #000428 0%, #004e92 100%)',
        'sunset': 'linear-gradient(135deg, #667db6 0%, #0082c8 50%, #667db6 100%)',
        'forest': 'linear-gradient(135deg, #134e5e 0%, #71b280 100%)',
        'purple': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'ocean': 'linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%)'
    }
    
    themes = {
        'cyan': '#40e0d0',
        'purple': '#9b59b6',
        'green': '#2ecc71',
        'orange': '#f39c12',
        'red': '#e74c3c',
        'blue': '#3498db'
    }
    
    # Check for custom wallpaper
    wallpaper_setting = settings.get('wallpaper', 'default')
    if wallpaper_setting.startswith('user_uploads/'):
        bg_base64 = get_file_as_base64(wallpaper_setting)
        bg = f"url(data:image/jpeg;base64,{bg_base64})" if bg_base64 else wallpapers['default']
    else:
        bg = wallpapers.get(wallpaper_setting, wallpapers['default'])
    
    theme = themes.get(settings.get('theme_color', 'cyan'), themes['cyan'])
    
    return f"""
    <style>
    .stApp {{
        background: {bg} !important;
        background-size: cover !important;
        background-attachment: fixed !important;
        background-position: center center !important;
        background-repeat: no-repeat !important;
        image-rendering: -webkit-optimize-contrast !important;
        image-rendering: crisp-edges !important;
    }}
    .stButton > button {{
        background: linear-gradient(45deg, {theme}, {theme}aa) !important;
    }}
    h1 {{
        background: linear-gradient(45deg, {theme}, {theme}aa) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
    }}
    .card {{
        border: 1px solid {theme}33 !important;
    }}
    .card-title {{
        color: {theme} !important;
    }}
    /* Enhanced Sidebar */
    .css-1d391kg {{
        background: linear-gradient(180deg, rgba(26, 26, 46, 0.9) 0%, rgba(22, 33, 62, 0.9) 100%) !important;
        border-right: 2px solid {theme}66 !important;
        backdrop-filter: blur(20px) !important;
    }}
    .css-1d391kg .css-1v0mbdj {{
        color: {theme} !important;
        font-weight: 600 !important;
        text-shadow: 0 0 10px {theme}66 !important;
    }}
    .sidebar .stButton > button {{
        background: linear-gradient(45deg, {theme}22, {theme}44) !important;
        border: 1px solid {theme}66 !important;
        color: {theme} !important;
        width: 100% !important;
        margin: 0.5rem 0 !important;
    }}
    .sidebar .stButton > button:hover {{
        background: linear-gradient(45deg, {theme}44, {theme}66) !important;
        box-shadow: 0 0 20px {theme}44 !important;
    }}
    </style>
    """

def get_discussions(claim_id):
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM discussions WHERE claim_id = %s ORDER BY timestamp", (claim_id,))
        return cursor.fetchall()
    else:
        return st.session_state.discussions.get(claim_id, [])

def add_discussion(claim_id, text, username):
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO discussions (claim_id, text, username, timestamp) VALUES (%s, %s, %s, %s)",
            (claim_id, text, username, datetime.now())
        )
        conn.commit()
    else:
        if claim_id not in st.session_state.discussions:
            st.session_state.discussions[claim_id] = []
        new_comment = {
            'text': text,
            'username': username,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        st.session_state.discussions[claim_id].append(new_comment)

def clear_all_claims():
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM discussions")
        cursor.execute("DELETE FROM votes")
        cursor.execute("DELETE FROM claims")
        conn.commit()
    else:
        st.session_state.claims = []
        st.session_state.user_votes = {}
        st.session_state.discussions = {}

def check_claim_with_api(claim_text):
    try:
        api_key = st.secrets.get("newsapi_key", "demo_key")
        url = f"https://newsapi.org/v2/everything?q={claim_text}&sortBy=relevancy&apiKey={api_key}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data.get('articles', [])[:3]
    except:
        pass
    return []

def get_sentiment_score(text):
    positive_words = ['true', 'verified', 'confirmed', 'accurate', 'reliable']
    negative_words = ['false', 'fake', 'misleading', 'incorrect', 'unverified']
    
    text_lower = text.lower()
    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)
    
    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    return "Neutral"

def make_links_clickable(text):
    # Match URLs with http/https
    text = re.sub(r'(https?://[^\s]+)', r'<a href="\1" target="_blank" style="color: #40e0d0; text-decoration: underline;">\1</a>', text)
    # Match URLs without protocol (like google.com)
    text = re.sub(r'(?<!href=")(?<!>)\b([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(?![^<]*</a>)', r'<a href="http://\1" target="_blank" style="color: #40e0d0; text-decoration: underline;">\1</a>', text)
    return text

def get_ai_response(user_message):
    # Platform-specific responses
    platform_responses = {
        "submit claim": "To submit a claim: Go to Dashboard → Submit Claim → Enter your claim text → Add evidence → Choose category → Submit! You'll earn 10 points.",
        "browse claims": "Browse claims by going to Dashboard → Browse Claims. You can filter by category, sort by newest/most upvoted, and vote on claims to earn 5 points each.",
        "points": "Earn points by: Submitting claims (+10), Voting (+5), Providing evidence (+50), Professional cross-checks (+25). Points unlock badges and premium features!",
        "badges": "Badge levels: 🌱 Newcomer (0-49), 🔍 Investigator (50-99), 🏅 Truth Seeker (100-499), 🔍 Evidence Expert (500-999), 🏆 Fact Master (1000+)",
        "leaderboard": "Check the leaderboard to see top contributors! Earn 100+ points to unlock premium features with ad-free experience.",
        "professional": "Professional fact-checking uses Google Fact Check API. Click 'Cross-Check with Pros' on any claim to get authoritative verdicts from real fact-checkers.",
        "share": "Share verified claims by clicking the 🔗 Share button. Others can view the claim and professional verifications without logging in.",
        "evidence": "Add evidence by including URLs, research papers, or uploading images. Strong evidence with sources earns you 50 bonus points!"
    }
    
    # Check for platform keywords
    message_lower = user_message.lower()
    for keyword, response in platform_responses.items():
        if keyword in message_lower:
            return response
    
    # General AI responses for other questions
    general_responses = {
        "hello": "Hello! I'm your fact-checking assistant. I can help with platform features or answer general questions!",
        "help": "I can help you with platform features like submitting claims, earning points, or answer general questions. What would you like to know?",
        "weather": "I can't check current weather, but I can help you fact-check weather-related claims on our platform!",
        "time": "I don't have access to current time, but I can help you navigate our fact-checking platform anytime!",
        "joke": "Why don't fact-checkers ever get lost? Because they always verify their sources! 😄 Need help with the platform?",
        "thanks": "You're welcome! Feel free to ask about any platform features or general questions."
    }
    
    for keyword, response in general_responses.items():
        if keyword in message_lower:
            return response
    
    # Default response for unrecognized queries
    return "I can help with platform features or general questions. Try asking about submitting claims, earning points, or anything else!"

# Gamification Functions
def get_user_points(username):
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT points FROM users WHERE username = %s", (username,))
        result = cursor.fetchone()
        return result[0] if result else 0
    return st.session_state.get('user_points', {}).get(username, 0)

def add_points(username, points):
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET points = points + %s WHERE username = %s", (points, username))
        conn.commit()
    else:
        if 'user_points' not in st.session_state:
            st.session_state.user_points = {}
        st.session_state.user_points[username] = st.session_state.user_points.get(username, 0) + points

def get_badge_level(points):
    if points >= 1000:
        return "🏆 Fact Master"
    elif points >= 500:
        return "🔍 Evidence Expert"
    elif points >= 100:
        return "🏅 Truth Seeker"
    elif points >= 50:
        return "🔍 Investigator"
    else:
        return "🌱 Newcomer"

def award_badge(username, badge_name):
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        user_result = cursor.fetchone()
        if user_result:
            user_id = user_result[0]
            cursor.execute("SELECT * FROM badges WHERE user_id = %s AND badge_name = %s", (user_id, badge_name))
            if not cursor.fetchone():
                cursor.execute("INSERT INTO badges (user_id, badge_name) VALUES (%s, %s)", (user_id, badge_name))
                conn.commit()
                return True
    return False

def get_user_badges(username):
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.badge_name FROM badges b 
            JOIN users u ON b.user_id = u.id 
            WHERE u.username = %s
        """, (username,))
        return [row[0] for row in cursor.fetchall()]
    return []

def get_leaderboard():
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT username, points FROM users ORDER BY points DESC LIMIT 10")
        return cursor.fetchall()
    else:
        user_points = st.session_state.get('user_points', {})
        return sorted([(k, v) for k, v in user_points.items()], key=lambda x: x[1], reverse=True)[:10]

def is_premium_user(username):
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT premium FROM users WHERE username = %s", (username,))
        result = cursor.fetchone()
        return result[0] if result else False
    return st.session_state.get('premium_users', {}).get(username, False)

def unlock_premium(username):
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET premium = TRUE WHERE username = %s", (username,))
        conn.commit()
    else:
        if 'premium_users' not in st.session_state:
            st.session_state.premium_users = {}
        st.session_state.premium_users[username] = True

# Apply user settings if logged in
if st.session_state.current_user:
    user_settings = get_user_settings(st.session_state.current_user)
    st.markdown(get_dynamic_css(user_settings), unsafe_allow_html=True)
    
    # Top right profile menu
    user_icon = user_settings.get('user_icon', '👤')
    if user_settings.get('user_icon', '').startswith('user_uploads/'):
        icon_base64 = get_file_as_base64(user_settings['user_icon'])
        if icon_base64:
            user_icon = f'<img src="data:image/jpeg;base64,{icon_base64}" width="30" height="30" style="border-radius: 50%;">'
    
    col1, col2, col3 = st.columns([8, 1, 1])
    
    # AI Chatbot
    with col2:
        if 'show_chatbot' not in st.session_state:
            st.session_state.show_chatbot = False
        if 'chat_messages' not in st.session_state:
            st.session_state.chat_messages = []
            
        if st.button("🤖", key="chatbot_btn"):
            st.session_state.show_chatbot = not st.session_state.show_chatbot
    
    # Profile Menu
    with col3:
        if 'show_profile_menu' not in st.session_state:
            st.session_state.show_profile_menu = False
        
        if st.button(f"{user_icon}", key="profile_btn"):
            st.session_state.show_profile_menu = not st.session_state.show_profile_menu
        
        # Profile Menu
        if st.session_state.show_profile_menu:
            st.markdown('<div class="profile-dropdown-btn">', unsafe_allow_html=True)
            # Display points and badge
            user_points = get_user_points(st.session_state.current_user)
            user_badge = get_badge_level(user_points)
            st.markdown(f"**Points:** {user_points} | **Badge:** {user_badge}")
            st.markdown("---")
            if st.button("🏆 Leaderboard", key="leaderboard_btn"):
                st.session_state.page = "Leaderboard"
                st.session_state.show_profile_menu = False
                st.rerun()
            if st.button("⚙️ Edit Profile", key="edit_profile_btn"):
                st.session_state.page = "Profile"
                st.session_state.show_profile_menu = False
                st.rerun()
            if st.button("🚪 Logout", key="logout_btn"):
                st.session_state.current_user = None
                st.session_state.page = "Home"
                st.session_state.show_profile_menu = False
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Chatbot Interface - Now in full width when opened
    if st.session_state.show_chatbot:
        st.markdown("---")
        with st.container():
            col_header, col_close = st.columns([6, 1])
            with col_header:
                st.markdown("### 🤖 AI Assistant")
            with col_close:
                if st.button("❌ Close", key="close_chatbot"):
                    st.session_state.show_chatbot = False
                    st.rerun()
            
            # Feature menu buttons
            st.markdown("**Quick Help:**")
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("📝 Submit Claims", key="help_submit"):
                    response = get_ai_response("submit claim")
                    st.session_state.chat_messages.append({"type": "user", "text": "How to submit claims?"})
                    st.session_state.chat_messages.append({"type": "ai", "text": response})
                    st.rerun()
            with col2:
                if st.button("🏆 Points & Badges", key="help_points"):
                    response = get_ai_response("points")
                    st.session_state.chat_messages.append({"type": "user", "text": "How do points work?"})
                    st.session_state.chat_messages.append({"type": "ai", "text": response})
                    st.rerun()
            with col3:
                if st.button("🧭 Browse Claims", key="help_browse"):
                    response = get_ai_response("browse claims")
                    st.session_state.chat_messages.append({"type": "user", "text": "How to browse claims?"})
                    st.session_state.chat_messages.append({"type": "ai", "text": response})
                    st.rerun()
            
            st.markdown("---")
            
            # Chat messages with improved UI
            if st.session_state.chat_messages:
                for i, msg in enumerate(st.session_state.chat_messages[-8:]):
                    if msg['type'] == 'user':
                        st.markdown(f'<div style="text-align: right; margin: 0.5rem 0; padding: 0.8rem; background: linear-gradient(45deg, rgba(64, 224, 208, 0.2), rgba(72, 202, 228, 0.2)); border-radius: 15px 15px 5px 15px; color: #40e0d0; max-width: 75%; margin-left: auto; border-left: 3px solid #40e0d0;">💬 {msg["text"]}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div style="text-align: left; margin: 0.5rem 0; padding: 0.8rem; background: rgba(255, 255, 255, 0.08); border-radius: 15px 15px 15px 5px; color: #e0e0e0; max-width: 75%; border-left: 3px solid #48cae4;">🤖 {msg["text"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div style="text-align: center; padding: 1rem; background: rgba(64, 224, 208, 0.1); border-radius: 10px; color: #40e0d0;">🤖 Hi! I\'m here to help with fact-checking! Ask me about submitting claims, finding evidence, or how our platform works.</div>', unsafe_allow_html=True)
            
            # Chat input form with better styling
            with st.form("chat_form", clear_on_submit=True):
                user_input = st.text_input("💭 Ask me anything...", placeholder="Platform features, general questions, or anything else!")
                col_send, col_clear = st.columns([3, 1])
                with col_send:
                    send_btn = st.form_submit_button("Send 💬", use_container_width=True)
                with col_clear:
                    if st.form_submit_button("Clear", use_container_width=True):
                        st.session_state.chat_messages = []
                        st.rerun()
                
                if send_btn and user_input.strip():
                    st.session_state.chat_messages.append({"type": "user", "text": user_input})
                    ai_response = get_ai_response(user_input)
                    st.session_state.chat_messages.append({"type": "ai", "text": ai_response})
                    st.rerun()

# Home/Login System
if st.session_state.current_user is None:
    if st.session_state.page == "Login":
        # Login Page Background
        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(10, 10, 10, 0.5), rgba(26, 26, 46, 0.6)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
        """, unsafe_allow_html=True)
        st.markdown('<div style="text-align: center; font-size: 3rem; font-weight: 700; background: linear-gradient(45deg, #40e0d0, #48cae4, #0077b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 2rem;">🔐 Login / Register</div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1.5, 1.5, 1.5])
        with col2:
            tab1, tab2 = st.tabs(["🔐 Login", "✨ Register"])
            
            with tab1:
                st.markdown("### Welcome Back!")
                with st.form("login_form"):
                    username = st.text_input("👤 Username", placeholder="Enter your username")
                    password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
                    
                    col_a, col_b, col_c = st.columns([1, 2, 1])
                    with col_b:
                        login_btn = st.form_submit_button("🚀 Login", use_container_width=True)
                    
                    if login_btn and username and password:
                        if verify_user(username, password):
                            st.session_state.current_user = username
                            st.session_state.page = "Dashboard"
                            st.success(f"🎉 Welcome back, {username}!")
                            st.balloons()
                            st.rerun()
                        else:
                            st.error("❌ Invalid credentials. Please try again.")
            
            with tab2:
                st.markdown("### Join the Community!")
                with st.form("register_form"):
                    new_username = st.text_input("👤 Choose Username", placeholder="Pick a unique username")
                    new_password = st.text_input("🔒 Create Password", type="password", placeholder="Create a secure password")
                    
                    col_a, col_b, col_c = st.columns([1, 2, 1])
                    with col_b:
                        register_btn = st.form_submit_button("🌟 Create Account", use_container_width=True)
                    
                    if register_btn and new_username and new_password:
                        if create_user(new_username, new_password):
                            st.session_state.current_user = new_username
                            st.session_state.page = "Setup"
                            st.success("🎊 Account created successfully!")
                            st.balloons()
                            st.rerun()
                        else:
                            st.error("⚠️ Username already exists. Please choose another.")
        
        if st.button("← Back to Home"):
            st.session_state.page = "Home"
            st.rerun()
    
    else:
        # Home Page - Force background
        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(10, 10, 10, 0.7), rgba(26, 26, 46, 0.8)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([9, 1.5])
        with col2:
            if st.button("🔐 Login/Signup", use_container_width=True):
                st.session_state.page = "Login"
                st.rerun()
        
        # Hero section
        st.markdown('<div style="text-align: center; font-size: 3rem; font-weight: 700; background: linear-gradient(45deg, #40e0d0, #48cae4, #0077b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1rem; animation: float 3s ease-in-out infinite;">🔍 FactCheck AI</div>', unsafe_allow_html=True)
        st.markdown('<div style="text-align: center; color: #aaa; font-size: 1.2rem; margin-bottom: 2rem;">Crowd-Powered Truth Verification Platform</div>', unsafe_allow_html=True)
        
        # Platform stats
        claims = get_claims()
        total_votes = sum(c.get('upvotes', 0) + c.get('downvotes', 0) for c in claims)
        
        st.markdown(f"""
        <div style="display: flex; justify-content: space-around; margin: 2rem 0; padding: 1rem; background: rgba(255, 255, 255, 0.03); border-radius: 15px; border: 1px solid rgba(64, 224, 208, 0.2);">
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: 700; color: #40e0d0;">{len(claims)}</div>
                <div style="color: #aaa; font-size: 0.9rem;">Claims Verified</div>
            </div>
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: 700; color: #40e0d0;">{total_votes}</div>
                <div style="color: #aaa; font-size: 0.9rem;">Community Votes</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Animated Features Cards
        st.markdown("""
        <style>
        .feature-card {
            text-align: center;
            padding: 2rem;
            background: rgba(64, 224, 208, 0.1);
            border-radius: 20px;
            border: 1px solid rgba(64, 224, 208, 0.2);
            margin: 2rem 0;
            opacity: 0;
            transform: translateY(50px);
            animation: slideUp 0.8s ease forwards;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        .feature-card:nth-child(1) { animation-delay: 0.2s; }
        .feature-card:nth-child(2) { animation-delay: 0.4s; }
        .feature-card:nth-child(3) { animation-delay: 0.6s; }
        .feature-card:nth-child(4) { animation-delay: 0.8s; }
        
        @keyframes slideUp {
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        .feature-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
            display: block;
        }
        .feature-title {
            font-size: 1.5rem;
            font-weight: 600;
            color: #40e0d0;
            margin-bottom: 0.5rem;
        }
        .feature-desc {
            color: #aaa;
            font-size: 1rem;
        }
        </style>
        
        <div class="feature-card">
            <div class="feature-icon">🗳️</div>
            <div class="feature-title">Community Voting</div>
            <div class="feature-desc">Harness the power of collective intelligence to verify claims</div>
        </div>
        
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">Research Papers</div>
            <div class="feature-desc">Access academic sources and scientific literature for fact-checking</div>
        </div>
        
        <div class="feature-card">
            <div class="feature-icon">💬</div>
            <div class="feature-title">Expert Discussions</div>
            <div class="feature-desc">Engage with experts and community members in meaningful debates</div>
        </div>
        
        <div class="feature-card">
            <div class="feature-icon">🔬</div>
            <div class="feature-title">Evidence Tracking</div>
            <div class="feature-desc">Track and verify evidence with comprehensive documentation</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Footer info
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; color: #666; margin-top: 2rem;">
            <p>🔒 Your data is secure • 🌍 Join thousands of fact-checkers worldwide</p>
            <p style="font-size: 0.8rem;">Powered by community intelligence and AI research</p>
        </div>
        """, unsafe_allow_html=True)

# Main App
else:
    # Setup page for new users
    if st.session_state.page == "Setup":
        st.markdown('<div style="text-align: center; font-size: 2.5rem; font-weight: 700; background: linear-gradient(45deg, #40e0d0, #48cae4, #0077b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 2rem;">🎆 Welcome! Let\'s set up your profile</div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("### Choose your theme color:")
            themes = {'Cyan': 'cyan', 'Purple': 'purple', 'Green': 'green', 'Orange': 'orange', 'Red': 'red', 'Blue': 'blue'}
            selected_theme = st.selectbox("Theme Color:", list(themes.keys()))
            
            st.markdown("### Choose your profile icon:")
            icons = ['👤', '🧑‍💻', '👨‍🔬', '👩‍🔬', '🕵️', '🤖', '👑', '🦸', '🧙', '🎭', '🎨', '🚀']
            selected_icon = st.selectbox("Profile Icon:", icons)
            
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("🎉 Complete Setup", type="primary", use_container_width=True):
                    update_user_settings(st.session_state.current_user, selected_icon, 'default', themes[selected_theme])
                    st.session_state.page = "Dashboard"
                    st.success("Profile setup complete!")
                    st.rerun()
            with col_b:
                if st.button("🚪 Logout", use_container_width=True):
                    st.session_state.current_user = None
                    st.session_state.page = "Home"
                    st.rerun()
    
    # Dashboard
    elif st.session_state.page == "Dashboard":
        # Dashboard Background
        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(10, 10, 10, 0.4), rgba(26, 26, 46, 0.5)), url('https://images.unsplash.com/photo-1518709268805-4e9042af2176?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80') !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
        """, unsafe_allow_html=True)
        user_settings = get_user_settings(st.session_state.current_user)
        user_icon = user_settings.get('user_icon', '👤')
        if user_settings.get('user_icon', '').startswith('user_uploads/'):
            icon_base64 = get_file_as_base64(user_settings['user_icon'])
            if icon_base64:
                user_icon = f'<img src="data:image/jpeg;base64,{icon_base64}" width="40" height="40" style="border-radius: 50%;">'
        st.markdown(f"<h2 style='text-align:center;'>{user_icon} Welcome, {st.session_state.current_user}</h2>", unsafe_allow_html=True)
        st.markdown("<h4 style='text-align:center;'>Crowd-Powered Fact-Checking Dashboard</h4>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        # First row
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(
                "<div class='card' style='border-left:6px solid #ff6b81;'>"
                "<div class='card-title'>🗣️ Submit Claim</div>"
                "<div class='card-subtitle'>Contribute a new claim for verification.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="submit_claim_btn"):
                st.session_state.page = "Submit Claim"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(
                "<div class='card' style='border-left:6px solid #ffa500;'>"
                "<div class='card-title'>🧭 Browse Claims</div>"
                "<div class='card-subtitle'>Explore and vote on user-submitted claims.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="browse_claims_btn"):
                st.session_state.page = "Browse Claims"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col3:
            st.markdown(
                "<div class='card' style='border-left:6px solid #00d1b2;'>"
                "<div class='card-title'>🤖 Research Papers</div>"
                "<div class='card-subtitle'>Search trusted academic papers for facts.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="research_btn"):
                st.session_state.page = "Research Papers"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Second row
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(
                "<div class='card' style='border-left:6px solid #9b59b6;'>"
                "<div class='card-title'>💬 Discussions</div>"
                "<div class='card-subtitle'>Join community conversations about claims.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="discussions_btn"):
                st.session_state.page = "Discussions"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col2:
            st.markdown(
                "<div class='card' style='border-left:6px solid #e67e22;'>"
                "<div class='card-title'>📝 My Claims</div>"
                "<div class='card-subtitle'>View and manage your submitted claims.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="my_claims_btn"):
                st.session_state.page = "My Claims"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col3:
            st.markdown(
                "<div class='card' style='border-left:6px solid #f39c12;'>"
                "<div class='card-title'>🏆 Leaderboard</div>"
                "<div class='card-subtitle'>See top contributors and earn rewards.</div>",
                unsafe_allow_html=True)
            if st.button("Use", key="leaderboard_dashboard_btn"):
                st.session_state.page = "Leaderboard"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        # Display user stats
        user_points = get_user_points(st.session_state.current_user)
        user_badge = get_badge_level(user_points)
        is_premium = is_premium_user(st.session_state.current_user)
        
        st.markdown(f"""
        <div style="display: flex; justify-content: space-around; margin: 2rem 0; padding: 1rem; background: rgba(255, 255, 255, 0.03); border-radius: 15px; border: 1px solid rgba(64, 224, 208, 0.2);">
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: 700; color: #40e0d0;">{user_points}</div>
                <div style="color: #aaa; font-size: 0.9rem;">Your Points</div>
            </div>
            <div style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: #40e0d0;">{user_badge}</div>
                <div style="color: #aaa; font-size: 0.9rem;">Your Badge</div>
            </div>
            <div style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: {'#f39c12' if is_premium else '#aaa'};">{'✨ Premium' if is_premium else '🔒 Basic'}</div>
                <div style="color: #aaa; font-size: 0.9rem;">Account Type</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br><br>", unsafe_allow_html=True)

    # Submit Claim
    elif st.session_state.page == "Submit Claim":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🧭 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 📊 Quick Stats")
            claims = get_claims()
            st.metric("Total Claims", len(claims))
            total_votes = sum(c.get('upvotes', 0) + c.get('downvotes', 0) for c in claims)
            st.metric("Total Votes", total_votes)
        st.header("🗣️ Submit a New Claim")

        with st.form("claim_form"):
            claim_text = st.text_area("Enter the claim to fact-check:", height=100)
            evidence = st.text_area("Provide supporting evidence (URLs, sources):", height=80)
            evidence_images = st.file_uploader("Upload evidence images (optional):", type=['png', 'jpg', 'jpeg'], accept_multiple_files=True)
            category = st.selectbox("Category", ["Politics", "Health", "Technology", "Science", "Other"])
            
            custom_category = None
            if category == "Other":
                custom_category = st.text_input("Enter custom category:")
            
            submitted = st.form_submit_button("Submit Claim")
            
            if submitted and claim_text:
                final_category = custom_category if category == "Other" and custom_category else category
                
                # Handle image uploads
                image_paths = []
                if evidence_images:
                    for img in evidence_images:
                        img_path = save_uploaded_file(img, st.session_state.current_user, "evidence")
                        if img_path:
                            image_paths.append(img_path)
                
                # Combine text evidence with image paths
                full_evidence = evidence
                if image_paths:
                    full_evidence += "\n\nEvidence Images: " + ", ".join(image_paths)
                
                related_articles = check_claim_with_api(claim_text)
                claim_id = add_claim(claim_text, full_evidence, final_category, st.session_state.current_user)
                st.success("Claim submitted successfully!")
                
                # Display uploaded images
                if image_paths:
                    st.subheader("Uploaded Evidence Images:")
                    cols = st.columns(min(len(image_paths), 3))
                    for i, img_path in enumerate(image_paths):
                        with cols[i % 3]:
                            st.image(img_path, width=200)
                
                if related_articles:
                    st.subheader("Related News Articles Found:")
                    for article in related_articles:
                        with st.expander(f"📰 {article.get('title', 'No title')[:100]}..."):
                            st.write(f"**Source:** {article.get('source', {}).get('name', 'Unknown')}")
                            st.write(f"**Description:** {article.get('description', 'No description')}")
                            if article.get('url'):
                                st.write(f"**Link:** {article['url']}")

    # Browse Claims
    elif st.session_state.page == "Browse Claims":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 🎯 Filter Options")
            claims = get_claims()
            categories = list(set(c.get('category', 'Other') for c in claims))
            if categories:
                st.selectbox("Quick Filter", ["All"] + categories, key="sidebar_filter")
        st.header("🧭 Browse and Vote on Claims")
        
        claims = get_claims()
        if not claims:
            st.info("No claims submitted yet. Be the first to submit one!")
        else:
            col1, col2 = st.columns(2)
            with col1:
                category_filter = st.selectbox("Filter by category", ["All"] + ["Politics", "Health", "Technology", "Science", "Other"])
            with col2:
                sort_by = st.selectbox("Sort by", ["Newest", "Most Upvoted", "Most Controversial"])
            
            filtered_claims = claims
            if category_filter != "All":
                filtered_claims = [c for c in filtered_claims if c['category'] == category_filter]
            
            if sort_by == "Most Upvoted":
                filtered_claims = sorted(filtered_claims, key=lambda x: x['upvotes'], reverse=True)
            elif sort_by == "Most Controversial":
                filtered_claims = sorted(filtered_claims, key=lambda x: abs(x['upvotes'] - x['downvotes']), reverse=True)
            else:
                filtered_claims = sorted(filtered_claims, key=lambda x: x['timestamp'], reverse=True)
            
            for claim in filtered_claims:
                border_color = get_random_border_color(claim['id'])
                with st.container():
                    st.markdown(f'<div style="border-left: 4px solid {border_color}; padding: 1rem; margin: 1rem 0; background: rgba(255,255,255,0.02); border-radius: 8px;">', unsafe_allow_html=True)
                    
                    col1, col2, col3 = st.columns([3, 1, 1])
                    
                    with col1:
                        st.subheader(f"Claim #{claim['id']}")
                        st.write(claim['text'])
                        author_info = claim.get('author', 'Unknown')
                        st.caption(f"Category: {claim['category']} | Submitted by: **{author_info}** | {claim['timestamp']}")
                        

                        
                        if claim['evidence']:
                            with st.expander("View Evidence"):
                                evidence_text = claim['evidence']
                                # Check for image paths in evidence
                                if "Evidence Images:" in evidence_text:
                                    text_part, image_part = evidence_text.split("Evidence Images:", 1)
                                    st.markdown(make_links_clickable(text_part.strip()), unsafe_allow_html=True)
                                    
                                    # Display images
                                    image_paths = [path.strip() for path in image_part.split(",")]
                                    if image_paths and image_paths[0]:
                                        st.write("**Evidence Images:**")
                                        cols = st.columns(min(len(image_paths), 3))
                                        for i, img_path in enumerate(image_paths):
                                            if os.path.exists(img_path):
                                                with cols[i % 3]:
                                                    st.image(img_path, width=150)
                                else:
                                    st.markdown(make_links_clickable(evidence_text), unsafe_allow_html=True)
                    
                    with col2:
                        user_vote = check_user_vote(st.session_state.current_user, claim['id'])
                        
                        if user_vote is None:
                            col_up, col_down = st.columns(2)
                            with col_up:
                                if st.button(f"👍 {claim['upvotes']}", key=f"up_{claim['id']}"):
                                    add_vote(st.session_state.current_user, claim['id'], 'up')
                                    st.rerun()
                            with col_down:
                                if st.button(f"👎 {claim['downvotes']}", key=f"down_{claim['id']}"):
                                    add_vote(st.session_state.current_user, claim['id'], 'down')
                                    st.rerun()
                        else:
                            st.write(f"👍 {claim['upvotes']}")
                            st.write(f"👎 {claim['downvotes']}")
                            st.caption(f"You voted: {'👍' if user_vote == 'up' else '👎'}")
                    
                    with col3:
                        credibility_score = claim['upvotes'] - claim['downvotes']
                        if credibility_score > 5:
                            st.success("✅ Likely True")
                        elif credibility_score < -5:
                            st.error("❌ Likely False")
                        else:
                            st.warning("⚠️ Under Review")
                        
                        st.metric("Credibility", credibility_score)
                        
                        # Quick comment section
                        with st.expander("💬 Quick Comment"):
                            with st.form(f"quick_comment_{claim['id']}"):
                                quick_msg = st.text_input("Add comment:", placeholder="Your thoughts...")
                                if st.form_submit_button("💬 Post"):
                                    if quick_msg:
                                        add_discussion(claim['id'], quick_msg, st.session_state.current_user)
                                        st.success("Comment added!")
                                        st.rerun()
                            
                            recent_comments = get_discussions(claim['id'])[-2:]
                            if recent_comments:
                                for comment in recent_comments:
                                    username = comment.get('username', 'Unknown')
                                    st.markdown(f"**{username}:** {comment['text'][:40]}...")
                    
                    st.markdown('</div>', unsafe_allow_html=True)

    # Discussions
    elif st.session_state.page == "Discussions":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("🧭 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 💬 Chat Stats")
            claims = get_claims()
            total_discussions = sum(len(get_discussions(c['id'])) for c in claims)
            st.metric("Total Messages", total_discussions)
            st.metric("Active Chats", len([c for c in claims if get_discussions(c['id'])]))
        
        st.header("💬 Live Discussion Rooms")
        
        claims = get_claims()
        if not claims:
            st.info("No claims to discuss yet.")
        else:
            claim_options = {f"Claim #{c['id']}: {c['text'][:50]}...": c['id'] for c in claims}
            selected_claim_text = st.selectbox("Select a discussion room:", list(claim_options.keys()))
            selected_claim_id = claim_options[selected_claim_text]
            
            selected_claim = next(c for c in claims if c['id'] == selected_claim_id)
            
            st.markdown(f"### 💬 Chat Room: Claim #{selected_claim_id}")
            st.markdown(f"**Topic:** {selected_claim['text']}")
            
            # Chat container
            with st.container():
                st.markdown('<div style="background: rgba(255,255,255,0.05); border-radius: 10px; padding: 1rem; height: 400px; overflow-y: auto; border: 1px solid rgba(64,224,208,0.3);">',
                           unsafe_allow_html=True)
                
                discussions = get_discussions(selected_claim_id)
                
                if discussions:
                    for msg in discussions[-20:]:
                        username = msg.get('username', 'Unknown')
                        timestamp = str(msg['timestamp'])[:16] if isinstance(msg['timestamp'], str) else msg['timestamp'].strftime('%H:%M')
                        
                        if username == st.session_state.current_user:
                            st.markdown(f'<div style="text-align: right; margin: 0.5rem 0;"><div style="background: linear-gradient(45deg, rgba(64,224,208,0.2), rgba(72,202,228,0.2)); padding: 0.5rem; border-radius: 10px 10px 5px 10px; display: inline-block; max-width: 70%; color: #40e0d0;"><strong>You</strong> <small>({timestamp})</small><br>{msg["text"]}</div></div>',
                                       unsafe_allow_html=True)
                        else:
                            st.markdown(f'<div style="text-align: left; margin: 0.5rem 0;"><div style="background: rgba(255,255,255,0.08); padding: 0.5rem; border-radius: 10px 10px 10px 5px; display: inline-block; max-width: 70%; color: #e0e0e0;"><strong>{username}</strong> <small>({timestamp})</small><br>{msg["text"]}</div></div>',
                                       unsafe_allow_html=True)
                else:
                    st.markdown('<div style="text-align: center; color: #aaa; padding: 2rem;">No messages yet. Start the conversation!</div>',
                               unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Message input
            with st.form(f"chat_form_{selected_claim_id}", clear_on_submit=True):
                col1, col2 = st.columns([4, 1])
                with col1:
                    message_text = st.text_input("💬 Type your message...", placeholder="Share your thoughts, evidence, or analysis...")
                with col2:
                    send_msg = st.form_submit_button("💬 Send", use_container_width=True)
                
                if send_msg and message_text:
                    add_discussion(selected_claim_id, message_text, st.session_state.current_user)
                    if any(word in message_text.lower() for word in ['http', 'www', 'source', 'study', 'research']):
                        add_points(st.session_state.current_user, 50)
                    st.rerun()

    # Research Papers
    elif st.session_state.page == "Research Papers":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("🧭 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 📚 Research Tips")
            st.info("💡 Use specific keywords for better results")
            st.info("🔍 Try terms like 'misinformation', 'fact-check', 'verification'")
        st.header("📚 Research Paper Finder")
        st.markdown("Search academic papers using [arXiv](https://arxiv.org/)")
        
        query = st.text_input("Enter keywords:", placeholder="e.g. vaccine misinformation")
        search_btn = st.button("Search Papers")
        
        if 'paper_page' not in st.session_state:
            st.session_state.paper_page = 1
        if 'current_query' not in st.session_state:
            st.session_state.current_query = ""
            
        if search_btn and query:
            st.session_state.paper_page = 1
            st.session_state.current_query = query
            
        if st.session_state.current_query:
            papers_per_page = 10
            start_index = (st.session_state.paper_page - 1) * papers_per_page
            
            with st.spinner("Searching arXiv..."):
                try:
                    import urllib.parse
                    encoded_query = urllib.parse.quote(st.session_state.current_query)
                    API_URL = f"http://export.arxiv.org/api/query?search_query=all:{encoded_query}&start={start_index}&max_results={papers_per_page}"
                    
                    response = requests.get(API_URL, timeout=10)
                    
                    if response.status_code == 200:
                        import xml.etree.ElementTree as ET
                        root = ET.fromstring(response.content)
                        
                        entries = root.findall('{http://www.w3.org/2005/Atom}entry')
                        
                        if not entries:
                            st.info("No results found. Try different keywords.")
                        else:
                            col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                            with col1:
                                st.markdown("**Title**")
                            with col2:
                                st.markdown("**Authors**")
                            with col3:
                                st.markdown("**Year**")
                            with col4:
                                st.markdown("**Link**")
                            st.markdown("---")
                            
                            for entry in entries:
                                title = entry.find('{http://www.w3.org/2005/Atom}title').text.strip()
                                title = re.sub(r'<[^>]+>', '', title)  # Remove HTML tags
                                authors = [author.find('{http://www.w3.org/2005/Atom}name').text for author in entry.findall('{http://www.w3.org/2005/Atom}author')]
                                published = entry.find('{http://www.w3.org/2005/Atom}published').text[:4]
                                link = entry.find('{http://www.w3.org/2005/Atom}id').text
                                summary = entry.find('{http://www.w3.org/2005/Atom}summary').text.strip() if entry.find('{http://www.w3.org/2005/Atom}summary') is not None else "No abstract available"
                                summary = re.sub(r'<[^>]+>', '', summary).replace('\n', ' ')  # Remove HTML tags and newlines
                                
                                col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                                with col1:
                                    st.markdown(f'<span title="{summary}" style="cursor: help;">{title}</span>', unsafe_allow_html=True)
                                with col2:
                                    st.write(", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""))
                                with col3:
                                    st.write(published)
                                with col4:
                                    st.markdown(f"[View Paper]({link})")
                                st.markdown("---")
                            
                            col1, col2, col3, col4, col5 = st.columns([1, 1, 2, 1, 1])
                            with col1:
                                if st.button("◀ Previous", disabled=st.session_state.paper_page <= 1):
                                    st.session_state.paper_page -= 1
                                    st.rerun()
                            with col3:
                                st.write(f"Page {st.session_state.paper_page}")
                            with col5:
                                if st.button("Next ▶", disabled=len(entries) < papers_per_page):
                                    st.session_state.paper_page += 1
                                    st.rerun()
                    else:
                        st.error(f"Failed to fetch papers. Status code: {response.status_code}")
                        
                except Exception as e:
                    st.error(f"Error searching papers: {str(e)}")

    # Profile Settings
    elif st.session_state.page == "Profile":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("🧭 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()
            
            st.markdown("---")
            user_settings = get_user_settings(st.session_state.current_user)
            st.markdown("### 🎨 Current Theme")
            st.write(f"**Color:** {user_settings.get('theme_color', 'cyan').title()}")
            st.write(f"**Wallpaper:** {user_settings.get('wallpaper', 'default').title()}")
        st.header("⚙️ Profile Settings")
        
        user_settings = get_user_settings(st.session_state.current_user)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("👤 Profile Icon")
            icon_option = st.radio("Icon type:", ["Emoji", "Upload Image"])
            
            if icon_option == "Emoji":
                icons = ['👤', '🧑💻', '👨🔬', '👩🔬', '🕵️', '🤖', '👑', '🦸', '🧙', '🎭', '🎨', '🚀']
                current_icon = user_settings.get('user_icon', '👤')
                if current_icon in icons:
                    selected_icon = st.selectbox("Choose your icon:", icons, index=icons.index(current_icon))
                else:
                    selected_icon = st.selectbox("Choose your icon:", icons)
            else:
                uploaded_icon = st.file_uploader("Upload profile picture", type=['png', 'jpg', 'jpeg'])
                if uploaded_icon:
                    selected_icon = save_uploaded_file(uploaded_icon, st.session_state.current_user, "icon")
                else:
                    selected_icon = user_settings.get('user_icon', '👤')
            
            st.subheader("🎨 Theme Color")
            themes = {'Cyan': 'cyan', 'Purple': 'purple', 'Green': 'green', 'Orange': 'orange', 'Red': 'red', 'Blue': 'blue'}
            selected_theme = st.selectbox("Choose theme color:", list(themes.keys()), 
                                        index=list(themes.values()).index(user_settings.get('theme_color', 'cyan')))
        
        with col2:
            st.subheader("🌌 Wallpaper")
            wallpaper_option = st.radio("Wallpaper type:", ["Preset", "Upload Image"])
            
            if wallpaper_option == "Preset":
                wallpapers = {
                    'Default': 'default',
                    'Space': 'space', 
                    'Sunset': 'sunset',
                    'Forest': 'forest',
                    'Purple Dream': 'purple',
                    'Ocean': 'ocean'
                }
                current_wallpaper = user_settings.get('wallpaper', 'default')
                if current_wallpaper in wallpapers.values():
                    selected_wallpaper = st.selectbox("Choose wallpaper:", list(wallpapers.keys()),
                                                    index=list(wallpapers.values()).index(current_wallpaper))
                else:
                    selected_wallpaper = st.selectbox("Choose wallpaper:", list(wallpapers.keys()))
                selected_wallpaper = wallpapers[selected_wallpaper]
            else:
                uploaded_wallpaper = st.file_uploader("Upload wallpaper", type=['png', 'jpg', 'jpeg'])
                if uploaded_wallpaper:
                    selected_wallpaper = save_uploaded_file(uploaded_wallpaper, st.session_state.current_user, "wallpaper")
                else:
                    selected_wallpaper = user_settings.get('wallpaper', 'default')
            
            st.subheader("📊 Profile Stats")
            claims = get_claims()
            user_claims = [c for c in claims if 'author' in c and c['author'] == st.session_state.current_user]
            user_points = get_user_points(st.session_state.current_user)
            user_badge = get_badge_level(user_points)
            user_badges = get_user_badges(st.session_state.current_user)
            
            st.metric("Total Points", user_points)
            st.markdown(f"**Current Badge:** {user_badge}")
            st.metric("Claims Submitted", len(user_claims))
            
            total_votes = sum(c.get('upvotes', 0) + c.get('downvotes', 0) for c in user_claims)
            st.metric("Total Votes Received", total_votes)
            
            if user_badges:
                st.markdown("**Earned Badges:**")
                for badge in user_badges:
                    st.markdown(f"- {badge}")
        
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Save Settings", type="primary", use_container_width=True):
                update_user_settings(
                    st.session_state.current_user,
                    selected_icon,
                    selected_wallpaper,
                    themes[selected_theme]
                )
                st.success("Settings saved! Changes will apply on next page load.")
                st.rerun()
        with col2:
            if st.button("🏆 View Leaderboard", use_container_width=True):
                st.session_state.page = "Leaderboard"
                st.rerun()

    # My Claims
    elif st.session_state.page == "My Claims":
        with st.sidebar:
            st.markdown("### 🧭 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("🧭 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
        
        st.header("📝 My Claims")
        
        claims = get_claims()
        user_claims = [c for c in claims if c.get('author') == st.session_state.current_user]
        
        if not user_claims:
            st.info("You haven't submitted any claims yet.")
        else:
            st.write(f"You have submitted {len(user_claims)} claim(s).")
            
            for claim in user_claims:
                with st.container():
                    st.markdown("---")
                    
                    col1, col2 = st.columns([4, 1])
                    
                    with col1:
                        st.subheader(f"Claim #{claim['id']}")
                        st.write(claim['text'])
                        st.caption(f"Category: {claim['category']} | Submitted: {claim['timestamp']}")
                        
                        if claim['evidence']:
                            with st.expander("View Evidence"):
                                evidence_text = claim['evidence']
                                if "Evidence Images:" in evidence_text:
                                    text_part, image_part = evidence_text.split("Evidence Images:", 1)
                                    st.markdown(make_links_clickable(text_part.strip()), unsafe_allow_html=True)
                                    
                                    image_paths = [path.strip() for path in image_part.split(",")]
                                    if image_paths and image_paths[0]:
                                        st.write("**Evidence Images:**")
                                        cols = st.columns(min(len(image_paths), 3))
                                        for i, img_path in enumerate(image_paths):
                                            if os.path.exists(img_path):
                                                with cols[i % 3]:
                                                    st.image(img_path, width=150)
                                else:
                                    st.markdown(make_links_clickable(evidence_text), unsafe_allow_html=True)
                    
                    with col2:
                        st.metric("Upvotes", claim['upvotes'])
                        st.metric("Downvotes", claim['downvotes'])
                        
                        if st.button(f"🗑️ Delete", key=f"my_delete_{claim['id']}"):
                            if delete_claim(claim['id'], st.session_state.current_user):
                                st.success("Claim deleted successfully!")
                                st.rerun()
                            else:
                                st.error("Failed to delete claim.")

    # Leaderboard
    elif st.session_state.page == "Leaderboard":
        with st.sidebar:
            st.markdown("### 🧗 Navigation")
            if st.button("🏠 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"
                st.rerun()
            if st.button("🗣️ Submit Claim", use_container_width=True):
                st.session_state.page = "Submit Claim"
                st.rerun()
            if st.button("🧗 Browse Claims", use_container_width=True):
                st.session_state.page = "Browse Claims"
                st.rerun()
            if st.button("💬 Discussions", use_container_width=True):
                st.session_state.page = "Discussions"
                st.rerun()
            if st.button("📚 Research Papers", use_container_width=True):
                st.session_state.page = "Research Papers"
                st.rerun()
            if st.button("📝 My Claims", use_container_width=True):
                st.session_state.page = "My Claims"
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 🎆 Badge System")
            st.info("🌱 Newcomer (0-49 pts)")
            st.info("🔍 Investigator (50-99 pts)")
            st.info("🏅 Truth Seeker (100-499 pts)")
            st.info("🔍 Evidence Expert (500-999 pts)")
            st.info("🏆 Fact Master (1000+ pts)")
        
        st.header("🏆 Community Leaderboard")
        
        # User's current stats
        user_points = get_user_points(st.session_state.current_user)
        user_badge = get_badge_level(user_points)
        is_premium = is_premium_user(st.session_state.current_user)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Your Points", user_points)
        with col2:
            st.markdown(f"**Your Badge:** {user_badge}")
        with col3:
            if is_premium:
                st.success("✨ Premium Member")
            else:
                st.info("🔒 Basic Member")
        
        # Premium unlock section
        if not is_premium and user_points >= 100:
            st.markdown("---")
            st.markdown("### ✨ Unlock Premium Features")
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown("""
                **Premium Benefits:**
                - 🚫 Ad-free experience
                - 🎆 Exclusive badges
                - 📊 Advanced analytics
                - ⚡ Priority support
                """)
            with col2:
                if st.button("✨ Unlock Premium (100+ points)", type="primary"):
                    unlock_premium(st.session_state.current_user)
                    st.success("Premium unlocked! 🎉")
                    st.balloons()
                    st.rerun()
        
        st.markdown("---")
        
        # Leaderboard
        leaderboard = get_leaderboard()
        if leaderboard:
            st.subheader("🏅 Top Contributors")
            
            # Create DataFrame for better display
            if conn:
                df_data = []
                for i, user in enumerate(leaderboard, 1):
                    badge = get_badge_level(user['points'])
                    df_data.append({
                        'Rank': f"#{i}",
                        'Username': user['username'],
                        'Points': user['points'],
                        'Badge': badge
                    })
            else:
                df_data = []
                for i, (username, points) in enumerate(leaderboard, 1):
                    badge = get_badge_level(points)
                    df_data.append({
                        'Rank': f"#{i}",
                        'Username': username,
                        'Points': points,
                        'Badge': badge
                    })
            
            df = pd.DataFrame(df_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            # Highlight current user
            current_user_rank = None
            for i, row in enumerate(df_data):
                if row['Username'] == st.session_state.current_user:
                    current_user_rank = i + 1
                    break
            
            if current_user_rank:
                if current_user_rank <= 3:
                    st.success(f"🎆 Congratulations! You're ranked #{current_user_rank}!")
                else:
                    st.info(f"💪 You're ranked #{current_user_rank}. Keep contributing to climb higher!")
        else:
            st.info("No leaderboard data available yet.")
        
        # Points earning guide
        st.markdown("---")
        st.subheader("💰 How to Earn Points")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **Point System:**
            - 🗣️ Submit claim: **+10 points**
            - 🗳️ Vote on claim: **+5 points**
            - 📝 Verified evidence: **+50 points**
            """)
        with col2:
            st.markdown("""
            **Badge Rewards:**
            - 🌱 Newcomer: 0-49 points
            - 🔍 Investigator: 50-99 points
            - 🏅 Truth Seeker: 100-499 points
            - 🔍 Evidence Expert: 500-999 points
            - 🏆 Fact Master: 1000+ points
            """)

    # Footer
    st.markdown("---")
    # Premium users get ad-free experience
    if not is_premium_user(st.session_state.current_user) if st.session_state.current_user else True:
        st.markdown("*Built with Streamlit | Powered by community collaboration | ✨ Upgrade to Premium for ad-free experience*")
    else:
        st.markdown("*Built with Streamlit | Powered by community collaboration | ✨ Premium Member*")
