# 🧠 Gemini Vision & Chat Hub

A modern, full-featured AI application that combines **Google Gemini's vision capabilities** with **text chat** functionality. Built with Python and Streamlit for an intuitive user experience.

![Python](https://img.shields.io/badge/Python-3.13+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red?style=flat-square&logo=streamlit)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI%20API-yellow?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Architecture](#architecture)
- [File Descriptions](#file-descriptions)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

### 🖼️ **Image Analysis**
- Upload and analyze images (JPG, JPEG, PNG, GIF, WebP)
- Automatic image description with one click
- Ask custom questions about images
- Get detailed AI-powered insights from Gemini

### 💬 **Text Chat**
- Chat with Gemini AI like ChatGPT
- Full conversation history tracking
- Clear chat history option
- Real-time responses

### 🎨 **Combined Analysis**
- Analyze images with additional text context
- Perfect for medical reports, documents, screenshots
- Ask complex questions combining image and text
- Deeper AI insights with more context

### 🎯 **User-Friendly Interface**
- Intuitive tabbed navigation
- Responsive design
- Real-time loading indicators
- Helpful error handling

---

## 📁 Project Structure

```
gemini-ai-vision-chat/
│
├── README.md                 # Project documentation
├── .gitignore               # Git ignore patterns
├── requirements.txt         # Python dependencies
│
├── gemini_vision.py         # Core API client class
├── vision.py                # Streamlit UI application
│
├── app.py                   # Original Q&A app (reference)
├── chat.py                  # Original chat app (reference)
├── qachat.py                # Original Q&A chat app (reference)
│
├── .env                      # Environment variables (NOT in git)
└── .venv/                    # Virtual environment (NOT in git)
```

---

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.13+** ([Download](https://www.python.org/downloads/))
- **Git** ([Download](https://git-scm.com/))
- **Google API Key** with Gemini AI access ([Get one](https://ai.google.dev/))

---

## 📦 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/drdeveloper88/gemini-ai-vision-chat.git
cd gemini-ai-vision-chat
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your_actual_google_api_key_here
```

⚠️ **Important**: Never commit your `.env` file or API keys to Git!

---

## 🚀 Usage

### Start the Application
```bash
streamlit run vision.py
```

The application will open in your browser at `http://localhost:8501`

### Features Usage

#### 📸 Image Analysis
1. Navigate to **"🖼️ Image Analysis"** tab
2. Upload an image
3. Choose:
   - **"📝 Describe Image Automatically"** - Get instant description
   - **"🔍 Analyze with Custom Prompt"** - Ask specific questions

#### 💬 Text Chat
1. Navigate to **"💬 Text Chat"** tab
2. Type your message
3. Click **"Send"** to chat with Gemini
4. View conversation history
5. Click **"🗑️ Clear Chat History"** to reset

#### 🎨 Combined Analysis
1. Navigate to **"🎨 Combined Analysis"** tab
2. Upload an image
3. Add optional context (e.g., "This is a medical report")
4. Ask your question
5. Get AI-powered combined analysis

---

## 🏗️ Architecture

### Separation of Concerns

```
┌─────────────────────────────────────────────┐
│           Streamlit UI Layer                │
│              (vision.py)                     │
├─────────────────────────────────────────────┤
│        Business Logic Layer                  │
│       (GeminiVisionClient class)             │
├─────────────────────────────────────────────┤
│    Google Gemini AI API                      │
└─────────────────────────────────────────────┘
```

### Core Components

#### `gemini_vision.py` - API Client
- **GeminiVisionClient class** - Manages all Gemini API interactions
- Methods:
  - `analyze_image()` - Analyze image with custom prompt
  - `analyze_image_only()` - Get automatic description
  - `chat()` - Text-only chat
  - `image_and_text_analysis()` - Combined analysis

#### `vision.py` - Streamlit UI
- User interface and experience
- Session state management
- Three feature tabs
- Error handling and user feedback

---

## 📄 File Descriptions

| File | Purpose |
|------|---------|
| `gemini_vision.py` | Core Python class for Gemini API interactions |
| `vision.py` | Streamlit UI application |
| `requirements.txt` | Python package dependencies |
| `.env` | Environment variables (API keys) |
| `.gitignore` | Files/folders to exclude from Git |
| `README.md` | This file |

### Original Reference Files
- `app.py` - Basic Q&A functionality
- `chat.py` - Chat with streaming
- `qachat.py` - Q&A with chat history

---

## 🔌 API Integration

The application uses **Google Gemini 2.0 Flash** model for:
- Advanced image understanding and analysis
- Natural language processing
- Context-aware responses
- Multi-modal analysis (image + text)

**Models Used:**
- Vision: `gemini-2.0-flash`
- Text: `gemini-2.0-flash`

---

## 🛠️ Development

### Adding New Features

1. **Add methods to `GeminiVisionClient`** in `gemini_vision.py`
2. **Create UI components** in `vision.py`
3. **Test thoroughly** before committing

### Code Style
- Follow PEP 8 standards
- Add docstrings to all functions
- Use type hints where applicable
- Keep functions focused and small

---

## 📊 Dependencies

```
python-dotenv==1.0.0      # Environment variable management
streamlit==1.28.0+        # Web application framework
google-genai==0.4.0+      # Google Gemini API
pillow==10.0.0+           # Image processing
```

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 🐛 Troubleshooting

### Issue: "GOOGLE_API_KEY not found"
**Solution:** Ensure `.env` file exists and contains your API key:
```env
GOOGLE_API_KEY=your_key_here
```

### Issue: "ImportError: cannot import name 'genai' from 'google'"
**Solution:** Install the correct package:
```bash
pip install google-genai --upgrade
```

### Issue: "Port 8501 already in use"
**Solution:** Run on a different port:
```bash
streamlit run vision.py --server.port 8502
```

### Issue: Image upload fails
**Solution:** Ensure image format is supported (JPG, PNG, GIF, WebP)

---

## 📝 Commit Guidelines

### Commit Message Format
```
<type>: <subject>

<body>

<footer>
```

**Types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions

**Examples:**
```
feat: Add image analysis feature

fix: Resolve chat history display bug

docs: Update README with new features
```

---

## 🔐 Security Best Practices

1. ✅ **Never commit `.env` file** - Use `.gitignore`
2. ✅ **Rotate API keys regularly**
3. ✅ **Use environment variables** for sensitive data
4. ✅ **Validate user inputs** before processing
5. ✅ **Keep dependencies updated**

---

## 📈 Performance Optimization

- Caching Gemini client initialization with `@st.cache_resource`
- Efficient image handling
- Optimized API calls
- Session state management

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'feat: Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

---

## 🙋 Support

For issues, questions, or suggestions:
- Open an **Issue** on GitHub
- Check **Discussions** for Q&A
- Review **Documentation** in this README

---

## 🔗 Useful Links

- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Python Dotenv](https://github.com/theskumar/python-dotenv)
- [PIL/Pillow Documentation](https://pillow.readthedocs.io)

---

## 📚 Learning Resources

- [Google Gemini Getting Started](https://ai.google.dev/tutorials/python_quickstart)
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

---

## 🎉 Acknowledgments

- Built with [Google Gemini AI](https://gemini.google.com)
- Powered by [Streamlit](https://streamlit.io)
- Python community and open-source contributors

---

## 📞 Contact

**Project Maintainer:** drdeveloper88  
**Email:** dr.developer88@gmail.com  
**GitHub:** [@drdeveloper88](https://github.com/drdeveloper88)  
**Repository:** [gemini-ai-vision-chat](https://github.com/drdeveloper88/gemini-ai-vision-chat)

---

**Last Updated:** 2026-06-21  
**Version:** 1.0.0
