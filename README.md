# 🎙️ EchoNotes – AI Voice Note Assistant

EchoNotes is a modern desktop app powered by **Google Gemini** and **CustomTkinter (CTk)** that lets you **record voice, transcribe it to text, summarize it with AI, and save or export notes** — all in one simple interface.

---

## 🚀 Features

* 🎤 **Voice Recording** – Record audio directly from your microphone.
* 📝 **Transcription** – Convert speech to text using Google Speech-to-Text.
* 💡 **AI Summarization** – Summarize or organize transcribed text using Google Gemini.
* 💾 **Save Notes** – Store notes in a local database or export them as `.txt` or `.pdf`.
* 🖥️ **Beautiful GUI** – Built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for a clean, dark-mode-friendly interface.

---

## 🧩 Tech Stack

| Layer              | Technology                    |
| ------------------ | ----------------------------- |
| GUI                | CustomTkinter                 |
| Backend            | Python                        |
| AI                 | Google Gemini (Generative AI) |
| Speech Recognition | SpeechRecognition / PyAudio   |
| Database           | SQLite or PostgreSQL          |
| Export             | ReportLab (for PDF)           |

---

## 🏗️ Project Structure

```
echo-notes/
│
├── main.py              # CTk GUI entry point
├── voice_recorder.py    # Handles voice capture (.wav)
├── transcriber.py       # Speech-to-text logic
├── summarizer.py        # Gemini AI summarization
├── database.py          # Save/load notes
├── test.py              # Test Gemini setup
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/echo-notes.git
cd echo-notes
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add Your Google API Key

Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey),
then set it in your environment:

```bash
setx GOOGLE_API_KEY "your_api_key_here"
```

Or directly in your Python file:

```python
import google.generativeai as genai
genai.configure(api_key="your_api_key_here")
```

---

## 🧠 Usage

1. Run the app:

   ```bash
   python main.py
   ```

2. Click **🎙️ Record** to start recording your voice.

3. Click **🛑 Stop** when done — your audio will be transcribed.

4. Press **💡 Summarize** to let Gemini structure or summarize your notes.

5. Save or export your results as text or PDF.

---

## 🧪 Testing Gemini Connection

Run this test file to ensure your setup is correct:

```bash
python test.py
```

Expected output includes:

```
models/gemini-2.5-flash
models/gemini-2.5-pro
...
```

---

## 🔒 API Model Reference

Use any of the following model names with Gemini:

* `gemini-2.5-flash` → Fast, efficient summarization.
* `gemini-2.5-pro` → Higher reasoning, slower.
* `gemini-flash-latest` → Always points to the latest flash model.

Example:

```python
model = genai.GenerativeModel("gemini-2.5-flash")
```

---

## 🧰 Requirements

```
google-generativeai>=0.7.0
speechrecognition
pyaudio
customtkinter
reportlab
python-dotenv
```

---

## 🧑‍💻 Author

**Uzoechi Chikamdabere David**
Backend & Python Developer
[GitHub: @onchainkaiser](https://github.com/onchainkaiser)

---

## 🪄 Future Plans

* Add **voice playback** for saved notes.
* Introduce **AI tagging** for auto-categorization.
* Sync with **Embervest account** for secure backups.
* Add **multi-language support** for transcription.

---

> 💬 “Speak your thoughts. Let AI organize them.” – EchoNotes
"# EchoNotesApp" 
