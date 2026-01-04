'''
Streamlit App for CrewAI Social Media Post Writer
USING PYTHON 3.11.9
'''

import streamlit as st
import os
from pathlib import Path
from src.crew import ResearchAndBlogCrew
import time

# Page configuration
st.set_page_config(
    page_title="Social Media Content Generator",
    page_icon="🚀",
    layout="wide",
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1E88E5;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
    .stButton>button:hover {
        background-color: #1565C0;
    }
    .output-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #1E88E5;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'crew_running' not in st.session_state:
    st.session_state.crew_running = False
if 'blog_post' not in st.session_state:
    st.session_state.blog_post = None
if 'linkedin_post' not in st.session_state:
    st.session_state.linkedin_post = None
if 'twitter_post' not in st.session_state:
    st.session_state.twitter_post = None
if 'medium_article' not in st.session_state:
    st.session_state.medium_article = None
if 'youtube_script' not in st.session_state:
    st.session_state.youtube_script = None

# Header
st.markdown('<div class="main-header">🚀 Social Media Content Generator</div>',
            unsafe_allow_html=True)
st.markdown('<div class="sub-header">Powered by Ollama & CrewAI - Generate content for Blog, LinkedIn, Twitter, Medium & YouTube</div>', unsafe_allow_html=True)


# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🎯 Enter Your Topic")
    topic = st.text_input(
        "What would you like to research and write about?",
        placeholder="e.g., Electric Vehicles, Artificial Intelligence, Climate Change...",
        help="Enter any topic you want the AI agents to research and create content about"
    )

with col2:
    st.header("🚀 Action")
    st.write("")  # Spacing
    run_button = st.button("Generate Content", type="primary",
                           disabled=st.session_state.crew_running)

# Run the crew
if run_button and topic:
    st.session_state.crew_running = True
    st.session_state.blog_post = None
    st.session_state.linkedin_post = None
    st.session_state.twitter_post = None
    st.session_state.medium_article = None
    st.session_state.youtube_script = None

    with st.spinner("🤖 AI Agents are working on your request..."):
        try:
            # Create progress indicators
            progress_container = st.container()
            with progress_container:
                st.subheader("📊 Progress")
                progress_bar = st.progress(0)
                status_text = st.empty()

                # Update progress - Blog phase
                status_text.text(
                    "📝 Blog Writer Agent: Crafting engaging blog post...")
                progress_bar.progress(10)

                # Run the crew
                inputs = {"topic": topic}
                crew_instance = ResearchAndBlogCrew()

                # Update progress - LinkedIn phase
                status_text.text(
                    "💼 LinkedIn Agent: Creating professional post...")
                progress_bar.progress(30)

                # Update progress - Twitter phase
                status_text.text(
                    "🐦 Twitter Agent: Composing engaging tweet...")
                progress_bar.progress(50)

                # Update progress - Medium phase
                status_text.text(
                    "📰 Medium Agent: Writing comprehensive article...")
                progress_bar.progress(70)

                # Update progress - YouTube phase
                status_text.text(
                    "🎥 YouTube Agent: Creating video script...")
                progress_bar.progress(85)

                # Execute the crew
                result = crew_instance.crew().kickoff(inputs=inputs)

                # Update progress - Reading files
                status_text.text("📂 Reading generated content...")
                progress_bar.progress(90)

                # Read the generated files
                blog_post_path = Path("outputs/blog_post.md")
                linkedin_post_path = Path("outputs/linkedin_post.md")
                twitter_post_path = Path("outputs/twitter_post.md")
                medium_article_path = Path("outputs/medium_article.md")
                youtube_script_path = Path("outputs/youtube_script.md")

                if blog_post_path.exists():
                    with open(blog_post_path, 'r', encoding='utf-8') as f:
                        st.session_state.blog_post = f.read()

                if linkedin_post_path.exists():
                    with open(linkedin_post_path, 'r', encoding='utf-8') as f:
                        st.session_state.linkedin_post = f.read()

                if twitter_post_path.exists():
                    with open(twitter_post_path, 'r', encoding='utf-8') as f:
                        st.session_state.twitter_post = f.read()

                if medium_article_path.exists():
                    with open(medium_article_path, 'r', encoding='utf-8') as f:
                        st.session_state.medium_article = f.read()

                if youtube_script_path.exists():
                    with open(youtube_script_path, 'r', encoding='utf-8') as f:
                        st.session_state.youtube_script = f.read()

                progress_bar.progress(100)
                status_text.text("✅ Content generation complete!")
                time.sleep(1)

            st.success(
                "🎉 Successfully generated content for all platforms!")

        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            st.exception(e)

        finally:
            st.session_state.crew_running = False

elif run_button and not topic:
    st.warning("⚠️ Please enter a topic before generating content.")

# Display results
if any([st.session_state.blog_post, st.session_state.linkedin_post, st.session_state.twitter_post,
        st.session_state.medium_article, st.session_state.youtube_script]):
    st.markdown("---")
    st.header("📄 Generated Content")

    # Create tabs for the outputs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Blog Post",
        "💼 LinkedIn Post",
        "🐦 Twitter Post",
        "📰 Medium Article",
        "🎥 YouTube Script"
    ])

    with tab1:
        if st.session_state.blog_post:
            st.markdown(st.session_state.blog_post)
            st.download_button(
                label="⬇️ Download Blog Post",
                data=st.session_state.blog_post,
                file_name="blog_post.md",
                mime="text/markdown"
            )
        else:
            st.info("Blog post will appear here after generation.")

    with tab2:
        if st.session_state.linkedin_post:
            st.markdown(st.session_state.linkedin_post)
            st.download_button(
                label="⬇️ Download LinkedIn Post",
                data=st.session_state.linkedin_post,
                file_name="linkedin_post.md",
                mime="text/markdown"
            )
        else:
            st.info("LinkedIn post will appear here after generation.")

    with tab3:
        if st.session_state.twitter_post:
            st.markdown(st.session_state.twitter_post)
            st.download_button(
                label="⬇️ Download Twitter Post",
                data=st.session_state.twitter_post,
                file_name="twitter_post.md",
                mime="text/markdown"
            )
        else:
            st.info("Twitter post will appear here after generation.")

    with tab4:
        if st.session_state.medium_article:
            st.markdown(st.session_state.medium_article)
            st.download_button(
                label="⬇️ Download Medium Article",
                data=st.session_state.medium_article,
                file_name="medium_article.md",
                mime="text/markdown"
            )
        else:
            st.info("Medium article will appear here after generation.")

    with tab5:
        if st.session_state.youtube_script:
            st.markdown(st.session_state.youtube_script)
            st.download_button(
                label="⬇️ Download YouTube Script",
                data=st.session_state.youtube_script,
                file_name="youtube_script.md",
                mime="text/markdown"
            )
        else:
            st.info("YouTube script will appear here after generation.")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>Built with Ollama & CrewAI | Powered by Streamlit</p>
    </div>
""", unsafe_allow_html=True)
