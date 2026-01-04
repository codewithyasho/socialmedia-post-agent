# 🚀 Social Media Post Writer AI Agent

A powerful AI-powered social media content generator built with CrewAI that creates platform-specific content for multiple social media platforms simultaneously.

## ⚠️ Python Version Requirement

**STRICTLY REQUIRES: Python 3.11.9**

This project is built and tested specifically with **Python 3.11.9**. Please ensure you have this exact version installed.

## 📋 Overview

This project leverages CrewAI to orchestrate multiple specialized AI agents, each responsible for creating content tailored to different social media platforms. Using local LLM (DeepSeek v3.1) via Ollama, it generates high-quality, platform-specific content from a single topic input.

## ✨ Features

- **5 Specialized AI Agents** for different platforms:
  - 📝 Blog Writer (800 words)
  - 💼 LinkedIn Post Writer (150-200 words + hashtags)
  - 🐦 Twitter Post Writer (280 characters + hashtags)
  - 📰 Medium Article Writer (1200-1500 words)
  - 🎥 YouTube Script Writer (20-minute video script + 3 catchy titles)

- **Sequential Workflow** - Tasks execute in order for predictable results
- **Local LLM Integration** - Uses DeepSeek v3.1 via Ollama (cost-effective)
- **Streamlit Web Interface** - User-friendly GUI for content generation
- **Automated Output** - All content saved to individual markdown files
- **Download Options** - Export content for each platform separately

## 🏗️ Project Structure

```
socialmedia-post-crew/
├── app.py                      # Streamlit web interface
├── main.py                     # CLI script to run the crew
├── README.md                   # Project documentation
├── src/
│   ├── __init__.py
│   ├── crew.py                 # Main crew configuration
│   └── config/
│       ├── agents.yaml         # Agent configurations
│       └── tasks.yaml          # Task configurations
└── outputs/                    # Generated content files
    ├── blog_post.md
    ├── linkedin_post.md
    ├── twitter_post.md
    ├── medium_article.md
    └── youtube_script.md
```

## 🛠️ Technologies Used

- **Python 3.11.9** (Required)
- **CrewAI** - Multi-agent orchestration framework
- **Ollama** - Local LLM runtime
- **DeepSeek v3.1** - Language model (671B cloud version)
- **Streamlit** - Web interface
- **python-dotenv** - Environment variable management

## 📦 Installation

### Prerequisites

1. **Python 3.11.9** - [Download here](https://www.python.org/downloads/release/python-3119/)
2. **Ollama** - [Install from ollama.ai](https://ollama.ai/)
3. **DeepSeek v3.1 Model** - Pull the model using Ollama:
   ```bash
   ollama pull deepseek-v3.1:671b-cloud
   ```

### Setup Steps

1. **Clone or download the project**

2. **Create a virtual environment (Python 3.11.9)**
   ```bash
   py -3.11 -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install crewai crewai-tools litellm streamlit python-dotenv fastapi
   ```

5. **Create a `.env` file** (if needed for API keys)
   ```env
   # Add any environment variables here if required
   ```

6. **Ensure Ollama is running**
   ```bash
   ollama serve
   ```

## 🚀 Usage

### Option 1: Streamlit Web Interface (Recommended)

1. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

2. Open your browser (usually opens automatically at `http://localhost:8501`)

3. Enter your topic in the input field

4. Click "Generate Content" and wait for the agents to create content

5. View and download generated content from the tabs

### Option 2: CLI Script

1. Edit the topic in `main.py`:
   ```python
   inputs = {
       "topic": "Your Topic Here",
   }
   ```

2. Run the script:
   ```bash
   python main.py
   ```

3. Check the `outputs/` directory for generated files

## 📝 Configuration

### Agents Configuration (`src/config/agents.yaml`)

Each agent is configured with:
- **Role** - Specific responsibility
- **Goal** - What the agent aims to achieve
- **Backstory** - Context and expertise
- **LLM** - Model to use (DeepSeek v3.1)
- **Base URL** - Ollama server URL

### Tasks Configuration (`src/config/tasks.yaml`)

Each task defines:
- **Description** - What needs to be done
- **Expected Output** - Format and length requirements
- **Agent** - Which agent handles the task

## 📤 Outputs

All generated content is saved in the `outputs/` directory:

- `blog_post.md` - ~800 word blog post
- `linkedin_post.md` - 150-200 words + hashtags
- `twitter_post.md` - 280 characters + hashtags
- `medium_article.md` - 1200-1500 words comprehensive article
- `youtube_script.md` - 20-minute video script with 3 titles

## 🎯 Use Cases

- Content creators needing multi-platform content
- Marketing teams creating campaign materials
- Bloggers expanding to multiple platforms
- Social media managers generating consistent content
- Anyone needing quick, platform-optimized content

## ⚙️ Customization

### Change the LLM Model

Edit `src/config/agents.yaml`:
```yaml
llm: ollama/your-model-name
base_url: "http://localhost:11434"
```

### Modify Content Requirements

Edit `src/config/tasks.yaml` to adjust:
- Word counts
- Content structure
- Output format
- Special requirements

### Add New Platforms

1. Add agent in `src/crew.py`
2. Configure agent in `src/config/agents.yaml`
3. Configure task in `src/config/tasks.yaml`
4. Update `app.py` to display the new content

## 🔧 Troubleshooting

### Ollama Connection Issues
- Ensure Ollama is running: `ollama serve`
- Check if model is available: `ollama list`
- Verify base URL in agents.yaml

### Python Version Issues
- Confirm Python version: `python --version`
- Must be exactly **Python 3.11.9**
- Create virtual environment with correct version

### Module Not Found Errors
- Activate virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

## 📄 License

This project is open source and available for personal and commercial use.

## 🙏 Acknowledgments

- Built with [CrewAI](https://www.crewai.com/)
- Powered by [Ollama](https://ollama.ai/)
- Uses [DeepSeek v3.1](https://www.deepseek.com/) model
- Interface built with [Streamlit](https://streamlit.io/)

---

**Built with Python 3.11.9 | CrewAI | Ollama | DeepSeek v3.1**
