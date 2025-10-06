import customtkinter as ctk
import speech_recognition as sr
from threading import Thread
import google.generativeai as genai
from dotenv import load_dotenv
import os
from database import init_db, save_note, get_all_notes

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class EchoNotesApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EchoNotes - Voice AI Assistant")
        self.geometry("750x600")

        # Initialize database
        init_db()

        # Title
        self.label = ctk.CTkLabel(self, text="🎙️ EchoNotes", font=("Arial", 24, "bold"))
        self.label.pack(pady=10)

        # Transcribed Text
        self.text_box = ctk.CTkTextbox(self, width=650, height=150)
        self.text_box.pack(pady=10)

        # Summarized Text
        self.summary_box = ctk.CTkTextbox(self, width=650, height=150)
        self.summary_box.pack(pady=10)

        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(pady=10)

        # Buttons
        self.record_btn = ctk.CTkButton(self.btn_frame, text="🎤 Start Recording", command=self.start_recording)
        self.record_btn.grid(row=0, column=0, padx=5)

        self.stop_btn = ctk.CTkButton(self.btn_frame, text="⏹ Stop", state="disabled", command=self.stop_recording)
        self.stop_btn.grid(row=0, column=1, padx=5)

        self.summarize_btn = ctk.CTkButton(self.btn_frame, text="💡 AI Summarize", command=self.summarize_text)
        self.summarize_btn.grid(row=0, column=2, padx=5)

        self.save_btn = ctk.CTkButton(self.btn_frame, text="💾 Save Note", command=self.save_current_note)
        self.save_btn.grid(row=0, column=3, padx=5)

        self.view_btn = ctk.CTkButton(self.btn_frame, text="📜 View Notes", command=self.open_notes_window)
        self.view_btn.grid(row=0, column=4, padx=5)

        # Initialize recognizer & model
        self.is_recording = False
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    # 🎙️ Voice Recording
    def start_recording(self):
        self.is_recording = True
        self.text_box.insert("end", "Listening...\n")
        self.record_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")

        Thread(target=self.record_and_transcribe).start()

    def stop_recording(self):
        self.is_recording = False
        self.text_box.insert("end", "\nStopped listening.\n")
        self.record_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")

    def record_and_transcribe(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
            self.text_box.insert("end", "Say something...\n")
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)
            self.text_box.insert("end", f"Transcription: {text}\n")
        except sr.UnknownValueError:
            self.text_box.insert("end", "Could not understand the audio.\n")
        except sr.RequestError:
            self.text_box.insert("end", "Could not connect to recognition service.\n")

    # 🧠 AI Summarization
    def summarize_text(self):
        text = self.text_box.get("1.0", "end").strip()
        if not text:
            self.summary_box.insert("end", "No text to summarize.\n")
            return

        self.summary_box.delete("1.0", "end")
        self.summary_box.insert("end", "Generating summary...\n")

        Thread(target=self._generate_summary, args=(text,)).start()

    def _generate_summary(self, text):
        try:
            prompt = f"Summarize this voice note clearly:\n\n{text}"
            response = self.model.generate_content(prompt)
            summary = response.text
            self.summary_box.delete("1.0", "end")
            self.summary_box.insert("end", summary)
        except Exception as e:
            self.summary_box.delete("1.0", "end")
            self.summary_box.insert("end", f"Error: {e}")

    # 💾 Save Note
    def save_current_note(self):
        transcription = self.text_box.get("1.0", "end").strip()
        summary = self.summary_box.get("1.0", "end").strip()

        if not transcription or not summary:
            self.summary_box.insert("end", "\n⚠️ Nothing to save.\n")
            return

        save_note(transcription, summary)
        self.summary_box.insert("end", "\n✅ Note saved successfully!\n")

    # 📜 View Notes Window
    def open_notes_window(self):
        notes = get_all_notes()

        window = ctk.CTkToplevel(self)
        window.title("📜 Saved Notes")
        window.geometry("700x400")

        # Scrollable frame
        frame = ctk.CTkScrollableFrame(window, width=680, height=350)
        frame.pack(pady=10)

        if not notes:
            no_notes = ctk.CTkLabel(frame, text="No notes saved yet.", font=("Arial", 16))
            no_notes.pack(pady=20)
            return

        for note in notes:
            note_id, transcription, summary, created_at = note

            note_frame = ctk.CTkFrame(frame)
            note_frame.pack(fill="x", padx=10, pady=5)

            label = ctk.CTkLabel(
                note_frame,
                text=f"📝 Note #{note_id} | {created_at}\n{transcription[:80]}...",
                justify="left",
                anchor="w"
            )
            label.pack(side="left", padx=10, pady=5)

            open_btn = ctk.CTkButton(
                note_frame,
                text="Open",
                width=70,
                command=lambda t=transcription, s=summary: self.load_note_into_main(t, s)
            )
            open_btn.pack(side="right", padx=10, pady=5)

    # ⬆️ Load selected note into main window
    def load_note_into_main(self, transcription, summary):
        self.text_box.delete("1.0", "end")
        self.text_box.insert("end", transcription)

        self.summary_box.delete("1.0", "end")
        self.summary_box.insert("end", summary)


if __name__ == "__main__":
    app = EchoNotesApp()
    app.mainloop()
