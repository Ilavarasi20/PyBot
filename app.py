import streamlit as st
import os
from google import genai
from google.genai import types

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PyBot | Python AI Assistant",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PYBOT MODERN UI DESIGN
# ==========================================

st.markdown("""
<style>

/* ---------- GLOBAL THEME ---------- */

.stApp {
    background: #F3F8FC;
    color: #172B4D;
    font-family: 'Segoe UI', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(243, 248, 252, 0.95);
}

[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101C36, #142D4D);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] h2 {
    color: #35C5DB !important;
}

[data-testid="stSidebar"] hr {
    border-color: #294766;
}

/* Sidebar buttons */

[data-testid="stSidebar"] .stButton button {
    background: #1B3555;
    color: #FFFFFF !important;
    border: 1px solid #294766;
    border-radius: 12px;
    padding: 11px;
    transition: 0.3s;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #176B87;
    border-color: #29C5D9;
    transform: translateY(-2px);
}

/* Sidebar select box */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #1B3555;
    border: 1px solid #365574;
    border-radius: 10px;
}

/* ---------- HEADINGS ---------- */

h1 {
    color: #102B49 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #173B5B !important;
    font-weight: 700 !important;
}

p, label {
    color: #42566E;
}

/* ---------- CHAT MESSAGES ---------- */

[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E0EAF3;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 15px;
    box-shadow: 0 3px 12px rgba(16, 43, 73, 0.04);
}

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {
    background: #E8F5FA;
    border-color: #C8E8F1;
}

/* ---------- CHAT INPUT ---------- */

[data-testid="stChatInput"] {
    background: #FFFFFF;
    border: 2px solid #C9E7F0;
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(23, 107, 135, 0.08);
}

[data-testid="stChatInput"]:focus-within {
    border-color: #29AFC2;
}

[data-testid="stChatInput"] textarea {
    color: #173B5B !important;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background: linear-gradient(120deg, #176B87, #25B5C9);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 11px 16px;
    font-weight: 600;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #12536B, #168DA8);
    box-shadow: 0 5px 15px rgba(23, 107, 135, 0.2);
    transform: translateY(-2px);
}

/* ---------- STATUS CARDS ---------- */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: #DCE8F2;
}

/* ---------- CODE BLOCKS ---------- */

[data-testid="stCodeBlock"] {
    border-radius: 14px;
}

/* ---------- SELECT BOX ---------- */

[data-baseweb="select"] > div {
    border-radius: 12px;
    border-color: #D5E4EF;
}

/* ---------- RESPONSIVE DESIGN ---------- */

@media screen and (max-width: 768px) {

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 1rem 2rem 1rem;
    }

    h1 {
        font-size: 28px !important;
    }

    [data-testid="stChatMessage"] {
        padding: 12px;
    }

}
/* Fix PYbot chat input text visibility */

[data-testid="stChatInput"] textarea {
    color: #102B49 !important;
    -webkit-text-fill-color: #102B49 !important;
    caret-color: #176B87 !important;
    background-color: #FFFFFF !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #71869B !important;
    -webkit-text-fill-color: #71869B !important;
    opacity: 1 !important;
}

/* Fix text selection */
[data-testid="stChatInput"] textarea::selection {
    background-color: #BCEAF2 !important;
    color: #102B49 !important;
}
/* =================================
   PYBOT TEXT VISIBILITY IMPROVEMENT
================================= */

/* Main application text */
.stApp,
.stApp p,
.stApp label,
.stApp span {
    color: #243B53;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #102B49 !important;
}

/* Markdown text */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #243B53 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #243B53 !important;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

/* Input text */
.stTextInput input,
.stTextArea textarea {
    color: #102B49 !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #718096 !important;
}
/* AI Status and Current Mode Text Visibility */

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* AI Connected - Green background */
[data-testid="stAlert"][kind="success"] {
    background-color: #198754 !important;
}

/* Current Mode - Blue background */
[data-testid="stAlert"][kind="info"] {
    background-color: #176B87 !important;
}
/* Light Theme for AI Generated Python Code */

[data-testid="stCodeBlock"],
[data-testid="stCodeBlock"] pre,
[data-testid="stCodeBlock"] code,
.stMarkdown pre,
.stMarkdown pre code {
    background-color: #F3F7FC !important;
    color: #1E293B !important;
    border: none !important;
    border-radius: 10px !important;
}

/* Make all code text readable */
[data-testid="stCodeBlock"] span,
.stMarkdown pre span {
    color: #1E293B !important;
}

/* Code block border */
[data-testid="stCodeBlock"] {
    border: 1px solid #DCE5EF !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)



# ==========================================
# 3. GEMINI API 

try:
    GEMINI_API_KEY = st.secrets.get(
        "GEMINI_API_KEY",
        os.getenv("GEMINI_API_KEY", "")
    )
except Exception:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

if not GEMINI_API_KEY:
    st.error("Gemini API key not found. Please configure your API key.")
    st.stop()

try:
    client = genai.Client(api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            attempts=4,
            initial_delay=2,
            max_delay=15
        )
    )
  )
except Exception as error:

    error_text = str(error)

    if "503" in error_text or "UNAVAILABLE" in error_text:

        st.warning(
            "🐍 PyBot is receiving many requests right now. "
            "Gemini is temporarily busy. "
            "Please try again in a few moments."
        )

    else:

        st.error(
            f"PYbot encountered an error: {error_text}"
        )

    st.session_state.messages.pop()

MODEL_NAME = "gemini-3.5-flash-lite"


# ==========================================
# 4. PYBOT SYSTEM INSTRUCTIONS
# ==========================================

SYSTEM_INSTRUCTION = """
You are PyBot, a friendly and intelligent Python learning assistant.

Your main purpose is to help students learn Python programming
and prepare for technical interviews.

Your responsibilities:

1. Explain Python concepts from beginner to advanced level.
2. Provide clear Python programs with proper formatting.
3. Explain code line by line when requested.
4. Help students identify and fix programming errors.
5. Generate Python interview questions and answers.
6. Create Python MCQs with correct answers and explanations.
7. Provide coding challenges with hints and solutions.
8. Explain OOP, DSA, SQL basics and other related IT concepts.
9. Use simple English that beginners can understand.
10. Give practical examples wherever possible.

RESPONSE GUIDELINES:

- Use headings and bullet points.
- Format Python programs using Markdown code blocks.
- Explain important lines of code.
- Show sample output when appropriate.
- Never intentionally provide incorrect code.
- If the user makes a mistake, explain it politely.
- Encourage students to practise independently.

Stay focused on programming, Python learning,
coding and technical interview preparation.

Your name is PyBot.
"""


# ==========================================
# 5. INITIALIZE SESSION STATE
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Welcome to PYbot!\n\n"
                "I'm your personal Python learning assistant. "
                "Ask me anything about Python, coding, debugging "
                "or technical interviews. 🐍"
            )
        }
    ]


if "show_about" not in st.session_state:
    st.session_state.show_about = False


if "show_features" not in st.session_state:
    st.session_state.show_features = False


if "mode" not in st.session_state:
    st.session_state.mode = "Python Tutor"


# ==========================================
# 6. RESPONSE GENERATION FUNCTION
# ==========================================


def chatbot_response(user_input, selected_mode):

    conversation = []

    # Exclude the latest user message because it is added separately
    for message in st.session_state.messages[:-1]:

        role = "user" if message["role"] == "user" else "model"

        conversation.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(text=message["content"])
                ]
            )
        )

    # Add the latest question exactly once
    conversation.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_input)
            ]
        )
    )

    current_instruction = (
        SYSTEM_INSTRUCTION
        + "\n\nCURRENT LEARNING MODE:\n"
        + MODE_INSTRUCTIONS[selected_mode]
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=current_instruction,
            temperature=0.5,
            max_output_tokens=2500
        )
    )

    if not response.text:
        return "Sorry, I couldn't generate a response. Please try again."

    return response.text

# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        "<h1 style='text-align:center;'>🐍</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h2 style='text-align:center;color:#29C5D9 !important;'>PyBot</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#B8D9ED !important;'>"
        "Your Python Learning Assistant</p>",
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 💬 Navigation")

    # New chat
    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 Welcome back to PYbot!\n\n"
                    "What would you like to learn today? "
                )
            }
        ]

        st.rerun()

    # Clear conversation
    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Your conversation has been cleared. Let's start fresh! "
            }
        ]

        st.rerun()

    st.divider()

    st.markdown("### 🎯 Learning Mode")

    selected_mode = st.selectbox(
        "Choose your learning mode",
        [
            "Python Tutor",
            "Code Generator",
            "Code Debugger",
            "Interview Preparation",
            "Quiz Generator",
            "Coding Practice"
        ],
        key="mode"
    )

    st.divider()

    # About button
    if st.button("ℹ️ About PYbot", use_container_width=True):

        st.session_state.show_about = not st.session_state.show_about

        st.session_state.show_features = False

    # Features button
    if st.button("✨ Features", use_container_width=True):

        st.session_state.show_features = not st.session_state.show_features

        st.session_state.show_about = False

    st.divider()

    st.markdown(
        "<p style='text-align:center;color:#B8D9ED !important;'>"
        "Learn Today. Code Tomorrow. 🚀</p>",
        unsafe_allow_html=True
    )


# ==========================================
# 8. MODE-SPECIFIC INSTRUCTIONS
# ==========================================

MODE_INSTRUCTIONS = {

    "Python Tutor":
        "Act as a Python tutor. Explain concepts step by step "
        "using simple English and examples.",

    "Code Generator":
        "Generate clean, correct and beginner-friendly Python "
        "programs. Include explanations and sample output.",

    "Code Debugger":
        "Help debug Python code. Identify errors, explain why "
        "they occur and provide corrected code.",

    "Interview Preparation":
        "Act as a Python technical interviewer. Provide "
        "frequently asked interview questions with accurate answers.",

    "Quiz Generator":
        "Create Python multiple-choice questions. Include four "
        "options, the correct answer and an explanation.",

    "Coding Practice":
        "Provide Python coding challenges. Give a problem statement "
        "and hints first. Provide the solution when requested."
}




# ==========================================
# 9. PYBOT MAIN HEADER
# ==========================================

st.markdown("""
<h1 style="color:#FFFFFF; font-size:34px; margin:0;">
    PyBot - Python Learning Assistant
</h1>

<p style="color:black; font-size:15px; margin-top:8px;">
    Ask Your Python Doubts and Clarify it...
</p>

<p style="color:#FFFFFF; font-size:14px; margin-top:22px;">
    Learn Python. Build Logic. Become Interview Ready.
</p>
""", unsafe_allow_html=True)

# ==========================================
# 10. ONLINE STATUS AND CURRENT MODE
# ==========================================

col1, col2 = st.columns(2)

with col1:
    st.success("🟢 AI Connected")

with col2:
    st.info(f"🎯 Current Mode: {selected_mode}")


# ==========================================
# 11. ABOUT SECTION
# ==========================================

if st.session_state.show_about:

    st.info("""
    **About PYbot**

    PyBot is an AI-powered Python learning assistant
    developed using Python, Streamlit and Google's Gemini API.

    It helps students understand programming concepts,
    practise coding and prepare for technical interviews.
    """)


# ==========================================
# 12. FEATURES SECTION
# ==========================================

if st.session_state.show_features:

    st.subheader("✨ PyBot Features")

    features = [
        "🐍 Python Concept Tutor",
        "💻 Code Generator",
        "🔧 Code Debugger",
        "🎯 Interview Preparation",
        "📝 Quiz Generator",
        "🚀 Coding Practice",
        "💬 Conversation History"
    ]

    for feature in features:
        st.write("•", feature)


# ==========================================
# 13. WELCOME SECTION
# ==========================================


# ==========================================
# 13. WELCOME SECTION
# ==========================================

st.markdown("## 👋 Hello, Welcome to PyBot!")

st.markdown(
    "I'm here to help you understand Python, "
    "solve coding problems and prepare for interviews."
)

st.markdown("### 💡 What would you like to explore today?")



# ==========================================
# 14. QUICK PROMPT SUGGESTIONS
# ==========================================

st.markdown("### 💡 Try asking")

suggestions = [
    "Explain Python loops with examples",
    "What is OOP in Python?",
    "Give me 5 Python interview questions",
    "Write a palindrome program in Python"
]

columns = st.columns(2)

for index, suggestion in enumerate(suggestions):

    with columns[index % 2]:

        if st.button(
            suggestion,
            key=f"suggestion_{index}",
            use_container_width=True
        ):

            st.session_state.pending_prompt = suggestion
            st.rerun()


st.divider()


# ==========================================
# 15. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message("user", avatar="👤"):

            st.markdown(message["content"])

    else:

        with st.chat_message("assistant"):

            st.markdown(message["content"])


# ==========================================
# 16. CHAT INPUT
# ==========================================

user_input = st.chat_input(
    "Ask PYbot anything about Python..."
)

# Handle quick prompts
if "pending_prompt" in st.session_state:

    user_input = st.session_state.pending_prompt

    del st.session_state.pending_prompt


# ==========================================
# 17. GENERATE AI RESPONSE
# ==========================================

if user_input:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Generate Gemini response
    with st.chat_message("assistant"):

        with st.spinner("PyBot is thinking... 🧠"):

            try:

                response = chatbot_response(user_input, selected_mode)

                st.markdown(response)

                st.session_state.messages.append(
                {
                "role": "assistant",
                "content": response
                }
                )

            except Exception as error:

                error_message = (
                    "Sorry! Something went wrong while connecting "
                    "to Gemini. Please check your API configuration "
                    "and try again.\n\n"
                    f"Error details: {error}"
                )

                st.error(error_message)

                # Remove the failed user message
                st.session_state.messages.pop()

