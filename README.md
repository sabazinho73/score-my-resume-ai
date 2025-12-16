# Score My Resume

This is an AI-powered resume reviewer that scores resumes (0–100) and provides feedback.

## Disclaimer
I built this project without help of AI tools. Everything in this project is hardcoded by me.

## Purpose

Purpose of this project is to practice building Python projects with multiple modules and connect them together.

## Tools Used

- 📄 **PDFplumber**: Using PDFplumber Python library to extract the content of the resume
- 🧠 **OpenAI Responses API**: Make LLM call to analyze and score resume
- 🤖 **LLM Model**: GPT-5-nano (you can choose whatever GPT model you want)
- 🎨 **Gradio**: Lightweight UI created in Python

## Installation

1. **Clone or download this repository**

2. **Install required dependencies**:

```bash
pip install -r requirements.txt
```

## API key Setup

2. **Create a `.env` file** in the project root directory:
   ```env
   OPENAI_API_KEY=your_api_key
   ```

   Replace `your_api_key` with your actual OpenAI API key.

## Usage

1. **Run the application**:
   ```bash
   python main.py
   ```

2. **Open your browser**:
   - The application will launch and display a local URL (typically `http://127.0.0.1:7860`)

3. **Upload your resume**:
   - Upload your resume PDF file
   - Wait for the AI analysis to complete

4. **Review your results**:
   - View your resume score
   - Read the summary and feedback

# Project Demo

![Project Demo](Demo.gif)