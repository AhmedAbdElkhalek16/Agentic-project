# 🎭 Story Teller AI

AI-powered story generation with beautiful illustrations!

## 🌟 Features

- ✍️ Creative story writing using **Google Gemini Flash 2.5**
- 🎨 AI-generated illustrations using **Stable Diffusion XL**
- 🔄 Workflow orchestration with **LangGraph**
- 🖥️ Beautiful web interface with **Streamlit**

## 🚀 Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd Story-Teller-Project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file:
```bash
cp .env.example .env
```

Add your API keys:
- **GOOGLE_API_KEY**: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **REPLICATE_API_TOKEN**: Get from [Replicate](https://replicate.com/account/api-tokens)

### 4. Run the app
```bash
streamlit run app.py
```

## 📁 Project Structure
```
Story-Teller-Project/
├── agents/
│   ├── __init__.py
│   ├── story_writer.py
│   └── image_generator.py
├── orchestrator/
│   ├── __init__.py
│   ├── orch.py
│   └── graph.py
├── app.py
├── state.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🎯 How It Works

1. **User Input**: Enter a story topic
2. **Story Writer Agent**: Generates creative story using Gemini
3. **Image Generator Agent**: Creates illustration using Stable Diffusion
4. **Orchestrator**: Coordinates the workflow using LangGraph
5. **Display**: Shows results in beautiful Streamlit UI

## 🛠️ Tech Stack

- **Google Gemini Flash 2.5**: Story generation (Free!)
- **Stable Diffusion XL**: Image generation
- **LangGraph**: Workflow orchestration
- **Streamlit**: Web interface
- **Python 3.8+**



## 👨‍💻 Author

Ahmed_AbdelKhalek