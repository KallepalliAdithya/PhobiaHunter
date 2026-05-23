import customtkinter as ctk

QUESTIONS = [
    {
        "text": "1. Do you feel intense fear when in crowded spaces?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Agoraphobia": [0, 1, 2, 4, 5], "Social Anxiety": [0, 1, 3, 4, 5]}
    },
    {
        "text": "2. Does the sight or thought of spiders make your heart race?",
        "options": ["Not at all", "Slightly", "Moderately", "Very much", "Extremely"],
        "scores": {"Arachnophobia": [0, 1, 3, 4, 5]}
    },
    {
        "text": "3. How uncomfortable are you in small, enclosed spaces (e.g., elevators)?",
        "options": ["Not at all", "Slightly", "Moderately", "Very much", "Extremely"],
        "scores": {"Claustrophobia": [0, 1, 3, 4, 5]}
    },
    {
        "text": "4. Do you avoid social gatherings because you fear being judged?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Social Anxiety": [0, 1, 2, 4, 5]}
    },
    {
        "text": "5. Do you experience panic when looking down from a high place?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Acrophobia": [0, 1, 3, 4, 5]}
    },
    {
        "text": "6. Does the thought of receiving an injection make you feel faint?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Trypanophobia": [0, 1, 3, 4, 5]}
    },
    {
        "text": "7. Do you feel extreme distress when flying in an airplane?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Aerophobia": [0, 1, 3, 4, 5]}
    },
    {
        "text": "8. How often do you worry about having a panic attack where escape is difficult?",
        "options": ["Never", "Rarely", "Sometimes", "Often", "Always"],
        "scores": {"Agoraphobia": [0, 1, 3, 4, 5]}
    }
]

def render_quiz_page(content, font_header, font_sub, font_text, app_width):
    for w in content.winfo_children():
        w.destroy()
        
    header = ctk.CTkLabel(content, text="🧠 Phobia Self-Assessment", font=font_header, text_color="black")
    header.pack(pady=(12, 6))
    
    desc = ctk.CTkLabel(content, text="Complete the guided questions to uncover your anxiety patterns and get a confidence-based assessment.", text_color="gray", font=font_text)
    desc.pack(pady=(0, 15))
    
    scroll_frame = ctk.CTkScrollableFrame(content, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    scroll_frame.pack(expand=True, fill="both", padx=16, pady=(0, 10))
    
    # Store user selections
    selections = []
    
    for i, q in enumerate(QUESTIONS):
        q_frame = ctk.CTkFrame(scroll_frame, fg_color="#f8fafc", corner_radius=10)
        q_frame.pack(fill="x", padx=10, pady=8)
        
        lbl = ctk.CTkLabel(q_frame, text=q["text"], font=font_sub, text_color="black", wraplength=int(app_width * 0.6), justify="left")
        lbl.pack(anchor="w", padx=15, pady=(10, 5))
        
        var = ctk.IntVar(value=-1)
        selections.append((var, q))
        
        options_frame = ctk.CTkFrame(q_frame, fg_color="transparent")
        options_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        for j, opt in enumerate(q["options"]):
            rb = ctk.CTkRadioButton(options_frame, text=opt, variable=var, value=j, text_color="black", radiobutton_width=18, radiobutton_height=18, fg_color="#f472b6", hover_color="#ec4899")
            rb.pack(side="left", padx=(0, 15))

    def submit_quiz():
        phobia_scores = {}
        total_possible = {}
        
        for var, q in selections:
            val = var.get()
            if val == -1:
                # Require all questions? Let's just assume 0 if not answered for now, or alert user.
                from tkinter import messagebox
                messagebox.showwarning("Incomplete", "Please answer all questions before submitting.")
                return
                
            for phobia, scores in q["scores"].items():
                phobia_scores[phobia] = phobia_scores.get(phobia, 0) + scores[val]
                total_possible[phobia] = total_possible.get(phobia, 0) + max(scores)
                
        # Calculate percentages
        results = []
        for phobia, score in phobia_scores.items():
            if total_possible[phobia] > 0:
                pct = int((score / total_possible[phobia]) * 100)
                if pct > 0:
                    results.append((phobia, pct))
                    
        results.sort(key=lambda x: x[1], reverse=True)
        top_3 = results[:3]
        
        show_results(top_3)

    def show_results(top_results):
        for w in content.winfo_children():
            w.destroy()
            
        header = ctk.CTkLabel(content, text="📊 Assessment Results", font=font_header, text_color="black")
        header.pack(pady=(20, 10))
        
        if not top_results:
            ctk.CTkLabel(content, text="Great news! Your responses don't indicate strong signs of these common phobias.", text_color="black", font=font_sub).pack(pady=20)
        else:
            ctk.CTkLabel(content, text="Based on your answers, here are the top predicted phobias and their confidence levels:", text_color="black", font=font_text).pack(pady=10)
            
            res_frame = ctk.CTkFrame(content, fg_color="#ffffff", corner_radius=15, border_width=1, border_color="#e2e8f0")
            res_frame.pack(pady=10, padx=20, fill="x")
            
            for phobia, pct in top_results:
                row = ctk.CTkFrame(res_frame, fg_color="transparent")
                row.pack(fill="x", pady=10, padx=15)
                
                # Determine color based on severity
                if pct > 75:
                    color = "#ef4444" # red
                elif pct > 50:
                    color = "#f97316" # orange
                elif pct > 25:
                    color = "#eab308" # yellow
                else:
                    color = "#22c55e" # green
                    
                ctk.CTkLabel(row, text=phobia, font=font_sub, text_color="black", width=150, anchor="w").pack(side="left")
                
                bar = ctk.CTkProgressBar(row, fg_color="#f1f5f9", progress_color=color, height=12)
                bar.pack(side="left", fill="x", expand=True, padx=15)
                bar.set(pct / 100.0)
                
                ctk.CTkLabel(row, text=f"{pct}%", font=font_sub, text_color="black").pack(side="right")
                
        ctk.CTkLabel(content, text="Note: This self-assessment is informational and not a medical diagnosis.\nPlease consult a professional for proper medical advice.", text_color="gray", font=font_text).pack(pady=20)
        
        def retry():
            render_quiz_page(content, font_header, font_sub, font_text, app_width)
            
        ctk.CTkButton(content, text="Retake Quiz", command=retry, corner_radius=12, fg_color="#38bdf8", hover_color="#0ea5e9", text_color="white").pack(pady=10)

    btn_frame = ctk.CTkFrame(content, fg_color="transparent")
    btn_frame.pack(fill="x", pady=10)
    
    submit_btn = ctk.CTkButton(btn_frame, text="Get Assessment", command=submit_quiz, height=40, corner_radius=12, fg_color="#c084fc", hover_color="#a855f7", text_color="white")
    submit_btn.pack(pady=5)
