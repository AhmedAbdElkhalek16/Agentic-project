# 🎭 Story Teller AI

> AI-powered creative story generation with stunning illustrations

Generate imaginative stories and beautiful AI-generated images with just a topic! This project uses cutting-edge AI models to create complete storytelling experiences.

## 🌟 Features

- ✍️ **AI Story Writing** - Creative stories generated using Google Gemini 2.5 Flash
- 🎨 **AI Image Generation** - Beautiful illustrations created with Hugging Face FLUX.1
- 🔄 **Intelligent Orchestration** - LangGraph-powered workflow coordination
- 🖥️ **Modern Web Interface** - Beautiful and intuitive Streamlit UI
- 📥 **Download Stories** - Save your stories as text files
- 🆓 **100% Free** - Uses free API tiers (no credit card required!)

---

## 🎯 How It Works

```
User Input (Topic) 
    ↓
Story Writer Agent (Gemini 2.5 Flash)
    ↓
Image Generator Agent (Hugging Face FLUX.1)
    ↓
Orchestrator (LangGraph)
    ↓
Beautiful Story + Illustration
```

### Architecture

The project uses an **Agentic AI** architecture:

1. **Story Writer Agent**: Uses Google Gemini to generate creative stories
2. **Image Generator Agent**: Uses Hugging Face to create illustrations
3. **Orchestrator**: Coordinates the workflow using LangGraph
4. **State Management**: Maintains conversation state throughout the process

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key (free from [Google AI Studio](https://makersuite.google.com/app/apikey))
- Hugging Face API token (free from [Hugging Face](https://huggingface.co/settings/tokens))

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/AhmedAbdElkhalek16/Agentic-project.git
cd Agentic-project
```

2. **Create a virtual environment** (recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**


GOOGLE_API_KEY=your_gemini_api_key_here
HUGGINGFACE_API_TOKEN=your_hugging_face_token_here
```

### Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
Agentic-project/
├── agents/                      # AI Agents
│   ├── __init__.py
│   ├── story_writer.py         # Gemini-powered story writer
│   └── image_generator.py      # Hugging Face image generator
│
├── orchestrator/               # Workflow Coordination
│   ├── __init__.py
│   ├── orch.py                # Main orchestrator
│   └── graph.py               # LangGraph workflow
│
├── app.py                     # Streamlit web interface
├── state.py                   # State management
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

---

## 🛠️ Tech Stack

### AI & ML
- **Google Gemini 2.5 Flash** - Story generation (Free tier: 1500 requests/day)
- **Hugging Face FLUX.1** - Image generation (Free tier available)
- **LangGraph** - Workflow orchestration
- **LangChain** - AI framework

### Backend & Frontend 
- **Streamlit** - Web interface
- **Python 3.8+** - Programming language

### APIs & Libraries
- `google-genai` - Google Gemini SDK
- `requests` - HTTP requests
- `Pillow` - Image processing
- `python-dotenv` - Environment management

---

## 🎨 Usage Examples

### Example 1: Fantasy Story
**Input:** "A brave knight fighting a dragon"

**Output:**
- ✅ 200-300 word creative story
- 🎨 Beautiful fantasy illustration

### Example 2: Sci-Fi Story
**Input:** "A robot discovering emotions"

**Output:**
- ✅ Engaging narrative about AI consciousness
- 🎨 Futuristic digital artwork

### Example 3: Arabic Story
**Input:** "قصة عن طفل يكتشف كنز مخفي"

**Output:**
- ✅ قصة إبداعية بالعربية
- 🎨 صورة توضيحية مناسبة

---

## 🔑 Getting API Keys

### Google Gemini API Key (Free)`

**Free Tier:** 1500 requests per day

### Hugging Face API Token (Free)


---

## 🙏 Acknowledgments

- **Google Gemini** for powerful language models
- **Hugging Face** for free image generation APIs
- **Streamlit** for the amazing web framework
- **LangChain & LangGraph** for AI orchestration tools
- **Black Forest Labs** for FLUX.1 model

---

## 📧 Contact

Ahmed Abd Elkhalek - [@AhmedAbdElkhalek16](https://github.com/AhmedAbdElkhalek16)

Project Link: [https://github.com/AhmedAbdElkhalek16/Agentic-project](https://github.com/AhmedAbdElkhalek16/Agentic-project)

---

## 🎓 Learning Resources

This project demonstrates:
- Agentic AI design patterns
- LangGraph workflow orchestration
- Multi-agent coordination
- API integration (Google Gemini, Hugging Face)
- Modern Python development
- Streamlit web app development

---


Made with ❤️ by Ahmed Abd Elkhalek
