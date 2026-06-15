import streamlit as st
import os
import sys

# ─── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="YouTube to Blog Agent",
    page_icon="📝",
    layout="centered"
)

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Header gradient */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 2rem 1.8rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.25);
    }
    .main-header h1 {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .main-header p {
        color: rgba(255,255,255,0.85);
        font-size: 1rem;
        margin: 0.5rem 0 0;
    }

    /* Channel badge */
    .channel-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: linear-gradient(135deg, #ff0000 0%, #cc0000 100%);
        color: #fff;
        padding: 10px 20px;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.95rem;
        text-decoration: none;
        box-shadow: 0 4px 15px rgba(255, 0, 0, 0.25);
        transition: all 0.3s ease;
        margin-bottom: 1.2rem;
    }
    .channel-badge:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 0, 0, 0.35);
        color: #fff;
    }

    /* Sidebar note */
    .api-note {
        background: rgba(255, 193, 7, 0.12);
        border: 1px solid rgba(255, 193, 7, 0.35);
        border-left: 4px solid #ffc107;
        padding: 12px 16px;
        border-radius: 8px;
        margin-bottom: 1.2rem;
        font-size: 0.85rem;
        color: #ffc107;
        line-height: 1.5;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }

    /* Button */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.7rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.45);
    }

    /* Result card */
    .result-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        margin-top: 1.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    }

    .footer {
        text-align: center;
        padding: 2rem 0 1rem;
        color: rgba(255,255,255,0.35);
        font-size: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar: API Key ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔑 API Configuration")

    st.markdown(
        '<div class="api-note">'
        '🔒 <strong>Privacy Notice</strong><br>'
        'Your API key is <strong>never stored</strong>. '
        'It only lives in your current browser session. '
        'Simply <strong>refresh the page</strong> to clear it.'
        '</div>',
        unsafe_allow_html=True
    )

    openai_api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        help="Get your API key from https://platform.openai.com/api-keys"
    )

    if openai_api_key:
        st.success("✅ API key provided", icon="🔓")
    else:
        st.info("Enter your OpenAI API key to get started", icon="🔑")

    st.markdown("### 🤖 Model Selection")
    selected_model = st.selectbox(
        "Choose OpenAI Model",
        options=["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"],
        index=0
    )

    st.markdown("---")
    st.markdown(
        "**Powered by**\n\n"
        "🤖 [CrewAI](https://crewai.com)  \n"
        "⚡ [OpenAI](https://openai.com)  \n"
        "🎬 [YouTube](https://youtube.com)"
    )


# ─── Main Content ────────────────────────────────────────────────────────────

# Header
st.markdown(
    '<div class="main-header">'
    '<h1>📝 YouTube to Blog Agent</h1>'
    '<p>Transform YouTube videos into well-structured blog posts using AI agents</p>'
    '</div>',
    unsafe_allow_html=True
)

# Channel badge
st.markdown("##### 🎬 Current YouTube Channel")
st.markdown(
    '<a class="channel-badge" href="https://www.youtube.com/@ThinkSchool" target="_blank">'
    '▶️ Think School'
    '</a>',
    unsafe_allow_html=True
)

# Topic input
st.markdown("##### 🎯 Enter Video Topic")
topic = st.text_input(
    "Video Topic",
    placeholder="e.g. India's semiconductor strategy, Global warming effects...",
    label_visibility="collapsed"
)

# Generate button
generate_clicked = st.button("🚀 Generate Blog Post", use_container_width=True)

# ─── Live Logger (captures CrewAI stdout for UI) ─────────────────────────────
class LiveLogger:
    """Captures stdout and mirrors it into a Streamlit container in real-time."""
    def __init__(self, container):
        self._original = sys.stdout
        self._container = container
        self._lines = []

    def write(self, text):
        self._original.write(text)
        if text.strip():
            self._lines.append(text.strip())
            # Show the last 15 lines so user can follow along
            recent = "\n".join(self._lines[-15:])
            self._container.code(recent, language=None)

    def flush(self):
        self._original.flush()

    def get_full_log(self):
        return "\n".join(self._lines)


# ─── Execution (reuses existing crew.py) ──────────────────────────────────────
if generate_clicked:
    if not openai_api_key:
        st.error("⚠️ Please enter your OpenAI API key in the sidebar first!", icon="🔑")
    elif not topic.strip():
        st.error("⚠️ Please enter a video topic!", icon="📝")
    else:
        # Set the API key and model for the session
        os.environ["OPENAI_API_KEY"] = openai_api_key
        os.environ["OPENAI_MODEL_NAME"] = selected_model

        with st.status("🤖 AI Agents are working...", expanded=True) as status:
            # Live log area inside the status widget
            st.write("🔧 Loading tools, agents, and tasks...")
            log_area = st.empty()
            logger = LiveLogger(log_area)

            try:
                # Redirect stdout so CrewAI's verbose output shows in the UI
                sys.stdout = logger

                # Import the crew from your existing crew.py
                from crew import crew

                result = crew.kickoff(inputs={'topic': topic})

                # Restore stdout
                sys.stdout = logger._original
                status.update(label="✅ Blog generated successfully!", state="complete", expanded=False)

            except Exception as e:
                sys.stdout = logger._original
                status.update(label="❌ Error occurred", state="error")
                st.error(f"Something went wrong: {str(e)}")
                result = None

        # Display result
        if result:
            st.markdown("---")
            st.markdown("### 📄 Generated Blog Post")
            st.markdown(str(result))

            # Download button
            st.download_button(
                label="📥 Download Blog Post",
                data=str(result),
                file_name=f"blog-{topic.replace(' ', '-').lower()}.md",
                mime="text/markdown"
            )

            # Full agent log in a collapsible section
            with st.expander("📋 View Full Agent Log"):
                st.code(logger.get_full_log(), language=None)

# Footer
st.markdown(
    '<div class="footer">Built with ❤️ using CrewAI + Streamlit + OpenAI</div>',
    unsafe_allow_html=True
)
