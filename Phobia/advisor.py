import customtkinter as ctk
import webbrowser

def analyze_severity(user_data):
    # Gather scores from check-in sessions and journal entries
    scores = []
    
    if "sessions" in user_data:
        scores.extend([s.get("rating", 0) for s in user_data["sessions"][-7:]]) # last 7
        
    if "journals" in user_data:
        scores.extend([j.get("score", 0) for j in user_data["journals"][-7:]]) # last 7
        
    if not scores:
        return "Unknown", 0, "Not enough data to analyze. Please complete daily check-ins or journal entries."
        
    avg_score = sum(scores) / len(scores)
    
    if avg_score >= 8:
        level = "Red"
        text = "Severe Anxiety Detected. Please seek professional help or contact an emergency hotline."
    elif avg_score >= 6:
        level = "Orange"
        text = "High Anxiety. We recommend consulting a therapist or medical professional to discuss these symptoms."
    elif avg_score >= 4:
        level = "Yellow"
        text = "Moderate Anxiety. Keep monitoring your symptoms. Make sure to use the breathing exercises daily."
    else:
        level = "Green"
        text = "Mild Anxiety. Your anxiety levels appear to be well-managed right now."
        
    return level, round(avg_score, 1), text

def render_advisor_page(content, font_header, font_sub, font_text, app_width, user_data):
    for w in content.winfo_children():
        w.destroy()
        
    header = ctk.CTkLabel(content, text="🩺 Health Advisor", font=font_header, text_color="black")
    header.pack(pady=(12, 6))
    
    desc = ctk.CTkLabel(content, text="Reviews your latest wellness data and provides a clear, supportive recommendation path.", text_color="gray", font=font_text)
    desc.pack(pady=(0, 20))
    
    # Calculate severity
    level, avg_score, recommendation = analyze_severity(user_data)
    
    # Severity Colors
    color_map = {
        "Red": "#ef4444",
        "Orange": "#f97316",
        "Yellow": "#eab308",
        "Green": "#22c55e",
        "Unknown": "#94a3b8"
    }
    
    card_color = color_map.get(level, "#94a3b8")
    
    # Status Card
    card = ctk.CTkFrame(content, corner_radius=15, fg_color="#ffffff", border_width=3, border_color=card_color)
    card.pack(pady=10, padx=40, fill="x")
    
    # Banner inside card
    banner = ctk.CTkFrame(card, corner_radius=12, fg_color=card_color)
    banner.pack(fill="x", padx=10, pady=10)
    
    ctk.CTkLabel(banner, text=f"Current Status: {level.upper()}", font=font_header, text_color="white").pack(pady=10)
    
    if level != "Unknown":
        ctk.CTkLabel(card, text=f"Recent Average Anxiety Score: {avg_score} / 10", font=font_sub, text_color="black").pack(pady=(10, 5))
        
    ctk.CTkLabel(card, text=recommendation, font=font_sub, text_color="#334155", wraplength=int(app_width * 0.5), justify="center").pack(pady=(10, 20), padx=20)
    
    # Resources Section
    res_frame = ctk.CTkFrame(content, corner_radius=12, fg_color="#f8fafc", border_width=1, border_color="#e2e8f0")
    res_frame.pack(pady=20, padx=40, fill="both", expand=True)
    
    ctk.CTkLabel(res_frame, text="Mental Health Resources & Hotlines", font=font_sub, text_color="black").pack(pady=(15, 10))
    
    def open_link(url):
        webbrowser.open(url)
        
    hotlines = [
        ("National Suicide Prevention Lifeline (US)", "Call or Text 988", "https://988lifeline.org/"),
        ("Crisis Text Line", "Text HOME to 741741", "https://www.crisistextline.org/"),
        ("Find a Therapist (Psychology Today)", "Directory", "https://www.psychologytoday.com/us/therapists")
    ]
    
    for name, detail, url in hotlines:
        row = ctk.CTkFrame(res_frame, fg_color="transparent")
        row.pack(fill="x", pady=5, padx=30)
        
        ctk.CTkLabel(row, text=name, font=font_text, text_color="black", anchor="w", width=250).pack(side="left")
        ctk.CTkLabel(row, text=detail, font=font_sub, text_color="#38bdf8", anchor="w", width=150).pack(side="left")
        
        btn = ctk.CTkButton(row, text="Visit Website", width=100, corner_radius=8, fg_color="#e2e8f0", hover_color="#cbd5e1", text_color="black", command=lambda u=url: open_link(u))
        btn.pack(side="right")
        
    ctk.CTkLabel(content, text="Disclaimer: This application is for informational purposes only.\nIt is not a substitute for professional medical advice, diagnosis, or treatment.", text_color="gray", font=ctk.CTkFont(size=10)).pack(side="bottom", pady=20)
