import customtkinter as ctk
import json
import random
import threading
import urllib.request
import urllib.error
import traceback
import webbrowser
from pathlib import Path
from datetime import datetime
from tkinter import messagebox

def render_chatbot_page(content, font_header, font_sub, font_text, app_width, base_dir):
    """Phobia Assistant Chat"""
    for widget in content.winfo_children():
        widget.destroy()

    # Files
    history_file = base_dir / "chat_history.json"
    settings_file = base_dir / "settings.json"

    # Load API Key
    api_key = ""
    if settings_file.exists():
        try:
            with open(settings_file, "r", encoding="utf-8") as f:
                api_key = json.load(f).get("api_key", "").strip()
        except:
            pass

    # Load Chat History
    chat_history = []
    if history_file.exists():
        try:
            with open(history_file, "r", encoding="utf-8") as f:
                chat_history = json.load(f)
        except:
            chat_history = []

    # ====================== HEADER ======================
    header_frame = ctk.CTkFrame(content, fg_color="transparent")
    header_frame.pack(fill="x", padx=16, pady=(12, 8))

    header = ctk.CTkLabel(header_frame, text="🤖 Phobia Assistant", 
                         font=font_header, text_color="#1e2937")
    header.pack(side="left")

    subtitle = ctk.CTkLabel(content, text="Ask about your phobia, symptoms, coping strategies, or anxiety management.", 
                            font=font_text, text_color="#475569")
    subtitle.pack(fill="x", padx=16, pady=(0, 10))

    # Action Buttons
    btn_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
    btn_frame.pack(side="right")

    def clear_chat():
        if messagebox.askyesno("Clear Chat", "Delete entire conversation history?"):
            chat_history.clear()
            save_history()
            render_chatbot_page(content, font_header, font_sub, font_text, app_width, base_dir)

    def export_chat():
        if not chat_history:
            messagebox.showinfo("Empty", "No chat to export.")
            return
        export_path = base_dir / f"phobia_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.txt"
        try:
            with open(export_path, "w", encoding="utf-8") as f:
                f.write("Phobia Tracker - Chat Export\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
                f.write("="*50 + "\n\n")
                for msg in chat_history:
                    role = "You" if msg["is_user"] else "Assistant"
                    f.write(f"{role}: {msg['text']}\n\n")
            messagebox.showinfo("Exported", f"Chat saved to:\n{export_path}")
            webbrowser.open(str(export_path.parent))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ctk.CTkButton(btn_frame, text="Clear Chat", width=90, height=32, 
                 fg_color="#ef4444", hover_color="#dc2626", 
                 command=clear_chat).pack(side="right", padx=(8, 0))
    
    ctk.CTkButton(btn_frame, text="Export", width=90, height=32, 
                 fg_color="#64748b", hover_color="#475569", 
                 command=export_chat).pack(side="right", padx=8)

    # ====================== CHAT AREA ======================
    chat_frame = ctk.CTkScrollableFrame(content, corner_radius=12, 
                                       fg_color="#f8fafc", border_width=1, 
                                       border_color="#e2e8f0")
    chat_frame.pack(expand=True, fill="both", padx=16, pady=(8, 12))

    def save_history():
        try:
            with open(history_file, "w", encoding="utf-8") as f:
                json.dump(chat_history, f, indent=2, ensure_ascii=False)
        except:
            pass

    def add_message(text: str, is_user: bool = False):
        container = ctk.CTkFrame(chat_frame, fg_color="transparent")
        container.pack(fill="x", pady=6, padx=10)

        if is_user:
            bubble = ctk.CTkFrame(container, fg_color="#6366f1", corner_radius=18)
            bubble.pack(side="right", padx=(60, 10))
            color = "white"
        else:
            bubble = ctk.CTkFrame(container, fg_color="#e2e8f0", corner_radius=18)
            bubble.pack(side="left", padx=(10, 60))
            color = "#1e2937"

        lbl = ctk.CTkLabel(bubble, text=text, text_color=color, 
                          font=font_text, wraplength=int(app_width * 0.52), 
                          justify="left")
        lbl.pack(padx=16, pady=12)

        chat_frame._parent_canvas.yview_moveto(1.0)

    # Load previous messages
    for msg in chat_history[-30:]:
        add_message(msg["text"], msg["is_user"])

    # ====================== INPUT ======================
    input_frame = ctk.CTkFrame(content, fg_color="transparent")
    input_frame.pack(fill="x", padx=16, pady=(0, 16))

    user_input = ctk.CTkEntry(
        input_frame,
        placeholder_text="Ask a question or describe your fear...",
        height=52,
        corner_radius=20,
        font=font_text
    )
    user_input.pack(side="left", fill="x", expand=True, padx=(0, 12))

    # ... (fallback_response and get_ai_response same as previous step) ...

    def fallback_response(text: str) -> str:
        t = text.lower()
        if any(w in t for w in ["spider", "bug", "arachno"]):
            return "Arachnophobia is very common. Gradual exposure is one of the most effective ways to reduce fear over time. Try looking at a picture of a spider, then a video, then a real spider when you feel ready."
        elif any(w in t for w in ["height", "acrophobia", "high", "tall"]):
            return "For fear of heights, try grounding yourself with 5-4-3-2-1 exercises and focus on slow breathing. Taking small steps, like looking out of a low window first, can help build confidence."
        elif any(w in t for w in ["crowd", "social", "agoraphobia", "party", "people"]):
            return "Social anxiety often improves with small supportive steps, such as talking to one person at a time in a safe place. Remember that your feelings are valid and that it is okay to pause and breathe when you need it."
        elif any(w in t for w in ["water", "drown", "swim", "ocean", "sea"]):
            return "Water phobia can feel overwhelming. Start by imagining being near water, then practice touching a small amount of water while breathing calmly. Build tolerance slowly and celebrate each step."
        elif any(w in t for w in ["heart", "heartbeat", "chest", "palpitations", "panic"]):
            return "Rapid heartbeat during anxiety is a normal stress response. Try slow breathing, counting to four while inhaling and four while exhaling. If symptoms continue, seek medical advice for your peace of mind."
        elif any(w in t for w in ["what", "how", "why", "should", "can i", "help"]):
            return "If you can describe what you are feeling right now, I can give you a more specific strategy for managing the fear or anxiety."
        else:
            return random.choice([
                "I'm here with you. What can I help you understand about your fear?",
                "Tell me more about what you are worried about, and I can help you explore it.",
                "Try to describe one situation that makes you anxious, and I will share a calm response."
            ])

    def build_conversation_prompt(user_text: str) -> list:
        messages = [
            {"role": "system", "content": "You are a compassionate assistant who helps people understand and manage phobias and anxiety."}
        ]
        for msg in chat_history[-12:]:
            if msg.get("is_user"):
                messages.append({"role": "user", "content": msg["text"]})
            else:
                messages.append({"role": "assistant", "content": msg["text"]})
        messages.append({"role": "user", "content": user_text})
        return messages

    def get_ai_response(user_text: str) -> str:
        if api_key and api_key.startswith("sk-"):
            try:
                url = "https://api.openai.com/v1/chat/completions"
                headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
                payload = {
                    "model": "gpt-3.5-turbo",
                    "messages": build_conversation_prompt(user_text),
                    "max_tokens": 220,
                    "temperature": 0.8,
                    "n": 1
                }
                req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=15) as resp:
                    result = json.loads(resp.read().decode())
                    return result["choices"][0]["message"]["content"].strip()
            except Exception as e:
                traceback.print_exc()
                return "Sorry, I couldn't reach the assistant service. Please check your internet connection and API key, or try again later."
        return fallback_response(user_text)

    def send_message():
        message = user_input.get().strip()
        if not message:
            return

        send_btn.configure(state="disabled")
        add_message(message, is_user=True)
        chat_history.append({"text": message, "is_user": True})
        save_history()

        user_input.delete(0, "end")

        thinking = ctk.CTkLabel(chat_frame, text="Analyzing your message...", text_color="gray", font=font_text)
        thinking.pack(anchor="w", padx=20, pady=8)

        def process():
            reply = get_ai_response(message)
            thinking.destroy()
            add_message(reply, is_user=False)
            chat_history.append({"text": reply, "is_user": False})
            save_history()
            send_btn.configure(state="normal")

        threading.Thread(target=process, daemon=True).start()

    # Send Button
    send_btn = ctk.CTkButton(input_frame, text="Send", width=110, height=52,
                            corner_radius=20, fg_color="#22c55e", 
                            hover_color="#16a34a", command=send_message)
    send_btn.pack(side="right")

    user_input.bind("<Return>", lambda e: send_message())

    # Welcome Message (only first time)
    if not chat_history:
        welcome = "Hello! I'm your Phobia Assistant.\n\nDescribe what you're feeling, and I will provide calm, structured support."
        add_message(welcome)
        chat_history.append({"text": welcome, "is_user": False})
        save_history()