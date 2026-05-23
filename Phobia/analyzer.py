import customtkinter as ctk
import datetime
import matplotlib.pyplot as plt
import json
import urllib.request
import urllib.error
from tkinter import messagebox

# Simple mock NLP for local usage
NEGATIVE_WORDS = ["sad", "scared", "fear", "anxious", "panic", "overwhelmed", "nervous", "terrified", "stressed", "worried"]
TRIGGER_WORDS = ["crowd", "spider", "flight", "plane", "small space", "elevator", "heights", "needles", "blood", "social", "party"]
POSITIVE_WORDS = ["happy", "calm", "relaxed", "peaceful", "better", "improving", "good", "great"]

def analyze_text(text):
    text_lower = text.lower()
    
    # 1. Trigger word detection
    triggers_found = [word for word in TRIGGER_WORDS if word in text_lower]
    
    # 2. Sentiment/Anxiety Score (0-10, where 10 is very anxious)
    neg_count = sum(1 for word in NEGATIVE_WORDS if word in text_lower)
    pos_count = sum(1 for word in POSITIVE_WORDS if word in text_lower)
    
    base_score = 5
    score = base_score + (neg_count * 1.5) - (pos_count * 1.5)
    score = max(1, min(10, int(score))) # Clamp between 1 and 10
    
    # 3. Emotional Summary
    if score >= 8:
        summary = "High anxiety detected. It seems like a tough day. Remember to be kind to yourself."
    elif score >= 5:
        summary = "Moderate stress levels. You're handling things okay, but could use some relaxation."
    else:
        summary = "Positive mood detected! It looks like you're feeling calm and balanced."
        
    return score, triggers_found, summary


def render_analyzer_page(content, font_header, font_sub, font_text, app_width, user_data, save_callback, base_dir):
    for w in content.winfo_children():
        w.destroy()
        
    header = ctk.CTkLabel(content, text="📝 Mood & Anxiety Analyzer", font=font_header, text_color="black")
    header.pack(pady=(12, 6))
    
    desc = ctk.CTkLabel(content, text="Share how you feel today. The app will analyze your mood and highlight anxiety patterns.", text_color="gray", font=font_text)
    desc.pack(pady=(0, 15))
    
    # Split view: Left for input, Right for results/graph
    main_frame = ctk.CTkFrame(content, fg_color="transparent")
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    left_panel = ctk.CTkFrame(main_frame, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
    
    right_panel = ctk.CTkFrame(main_frame, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
    
    # --- Left Panel: Input ---
    ctk.CTkLabel(left_panel, text="Journal Entry", font=font_sub, text_color="black").pack(pady=(15, 5))
    
    journal_text = ctk.CTkTextbox(left_panel, height=200, corner_radius=10, text_color="black", fg_color="#f8fafc", border_width=1, border_color="#e2e8f0")
    journal_text.pack(fill="both", expand=True, padx=15, pady=10)
    
    def on_analyze():
        text = journal_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Empty", "Please write something to analyze.")
            return
            
        # Try real assistant API if configured
        settings_file = base_dir / "settings.json"
        api_key = ""
        if settings_file.exists():
            with open(settings_file, "r") as f:
                api_key = json.load(f).get("api_key", "").strip()
                
        score, triggers, summary = 5, [], "Analysis failed."
        
        if api_key and api_key.startswith("sk-"):
            try:
                url = "https://api.openai.com/v1/chat/completions"
                headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
                data = {
                    "model": "gpt-3.5-turbo",
                    "messages": [
                        {"role": "system", "content": "You are a mood analyzer. The user provides a journal entry. Respond exactly with this JSON format: {\"score\": <int 1-10>, \"triggers\": [\"<list of detected fears>\"], \"summary\": \"<1 sentence empathetic summary>\"}"},
                        {"role": "user", "content": text}
                    ],
                    "max_tokens": 150
                }
                req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=5) as response:
                    res_body = response.read()
                    res_json = json.loads(json.loads(res_body)["choices"][0]["message"]["content"])
                    score = int(res_json.get("score", 5))
                    triggers = res_json.get("triggers", [])
                    summary = res_json.get("summary", "Analysis complete.")
            except Exception as e:
                print(f"API failed, using local NLP. Error: {e}")
                score, triggers, summary = analyze_text(text)
        else:
            score, triggers, summary = analyze_text(text)
        
        # Save to user data
        today = str(datetime.date.today())
        entry = {
            "date": today,
            "text": text,
            "score": score,
            "triggers": triggers,
            "summary": summary
        }
        
        if "journals" not in user_data:
            user_data["journals"] = []
        user_data["journals"].append(entry)
        save_callback()
        
        # Update Right Panel
        update_right_panel(entry)
        journal_text.delete("1.0", "end")
        messagebox.showinfo("Saved", "Journal entry analyzed and saved successfully.")

    analyze_btn = ctk.CTkButton(left_panel, text="Analyze & Save", command=on_analyze, height=40, corner_radius=12, fg_color="#8b5cf6", hover_color="#7c3aed", text_color="white")
    analyze_btn.pack(pady=(5, 15), padx=15, fill="x")
    
    # --- Right Panel: Results ---
    result_frame = ctk.CTkFrame(right_panel, fg_color="transparent")
    result_frame.pack(fill="both", expand=True, padx=15, pady=15)
    
    def update_right_panel(entry=None):
        for w in result_frame.winfo_children():
            w.destroy()
            
        ctk.CTkLabel(result_frame, text="Latest Analysis", font=font_sub, text_color="black").pack(pady=(0, 10))
        
        if not entry:
            # Try to get the latest from user_data
            if "journals" in user_data and len(user_data["journals"]) > 0:
                entry = user_data["journals"][-1]
            else:
                ctk.CTkLabel(result_frame, text="No journal entries yet.\nWrite your first entry to see analysis.", text_color="gray").pack(pady=40)
                return
                
        # Display entry data
        ctk.CTkLabel(result_frame, text=f"Date: {entry['date']}", text_color="gray", font=font_text).pack(anchor="w", pady=(0, 10))
        
        score_val = entry['score']
        score_color = "#ef4444" if score_val >= 8 else ("#f97316" if score_val >= 5 else "#22c55e")
        ctk.CTkLabel(result_frame, text=f"Anxiety Score: {score_val}/10", font=font_sub, text_color=score_color).pack(anchor="w")
        
        triggers_str = ", ".join(entry['triggers']) if entry['triggers'] else "None detected"
        ctk.CTkLabel(result_frame, text=f"Triggers: {triggers_str}", text_color="black", font=font_text, wraplength=int(app_width * 0.3), justify="left").pack(anchor="w", pady=(5, 10))
        
        ctk.CTkLabel(result_frame, text="Assistant Summary:", font=font_sub, text_color="black").pack(anchor="w")
        ctk.CTkLabel(result_frame, text=entry['summary'], text_color="black", font=font_text, wraplength=int(app_width * 0.3), justify="left").pack(anchor="w", pady=(5, 20))
        
    # Initial load of right panel
    update_right_panel()
    
    def show_graph():
        if "journals" not in user_data or not user_data["journals"]:
            messagebox.showinfo("No Data", "No journal data to plot.")
            return
            
        dates = [j["date"] for j in user_data["journals"]]
        scores = [j["score"] for j in user_data["journals"]]
        
        plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "bmh")
        fig, ax = plt.subplots(figsize=(9, 5))
        
        ax.plot(dates, scores, marker='s', linestyle='-', color='#8b5cf6', linewidth=2.5, markersize=8, label="Daily Mood Score")
        
        ax.fill_between(dates, scores, color='#8b5cf6', alpha=0.15)
        
        # Trendline (Simple Moving Average if enough points)
        if len(scores) > 3:
            import numpy as np
            window = 3
            weights = np.repeat(1.0, window) / window
            sma = np.convolve(scores, weights, 'valid')
            ax.plot(dates[window-1:], sma, color='#10b981', linestyle='--', linewidth=2, label="3-Day Moving Avg")
            
        ax.set_title("Anxiety Level (Journal Analysis)", fontsize=14, fontweight='bold', color='#334155')
        ax.set_xlabel("Date", fontsize=11, fontweight='bold')
        ax.set_ylabel("Anxiety Score (1-10)", fontsize=11, fontweight='bold')
        ax.set_ylim(0, 11)
        ax.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    graph_btn = ctk.CTkButton(right_panel, text="📈 Show Weekly Trend", command=show_graph, height=40, corner_radius=12, fg_color="#3b82f6", hover_color="#2563eb", text_color="white")
    graph_btn.pack(pady=15, padx=15, fill="x")
