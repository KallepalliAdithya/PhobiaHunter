import customtkinter as ctk

def render_breathing_page(content, font_header, font_sub, font_text, app_width):
    for w in content.winfo_children():
        w.destroy()
        
    header = ctk.CTkLabel(content, text="🌬️ Guided Breathing & CBT", font=font_header, text_color="black")
    header.pack(pady=(12, 6))
    
    desc = ctk.CTkLabel(content, text="Use these exercises to calm your nervous system and reframe anxious thoughts.", text_color="gray", font=font_text)
    desc.pack(pady=(0, 20))
    
    # Split layout
    main_frame = ctk.CTkFrame(content, fg_color="transparent")
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    left_panel = ctk.CTkFrame(main_frame, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
    
    right_panel = ctk.CTkFrame(main_frame, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
    
    # --- Left Panel: Breathing Animation ---
    ctk.CTkLabel(left_panel, text="4-7-8 Breathing Method", font=font_sub, text_color="black").pack(pady=(20, 5))
    ctk.CTkLabel(left_panel, text="Inhale for 4s, Hold for 7s, Exhale for 8s.", text_color="gray", font=font_text).pack()
    
    circle_container = ctk.CTkFrame(left_panel, fg_color="transparent", width=350, height=350)
    circle_container.pack(pady=20)
    circle_container.pack_propagate(False)
    
    # The circle
    circle = ctk.CTkFrame(circle_container, width=100, height=100, corner_radius=200, fg_color="#38bdf8")
    circle.place(relx=0.5, rely=0.5, anchor="center")
    
    instruction_lbl = ctk.CTkLabel(left_panel, text="Ready?", font=font_header, text_color="#3b82f6")
    instruction_lbl.pack(pady=10)
    
    # State variables for animation
    anim_state = {"running": False, "phase": "ready", "step": 0}
    
    def animate():
        if not anim_state["running"]:
            return
            
        current_w = circle.cget("width")
        
        if anim_state["phase"] == "inhale":
            # Target width 300 over 4 seconds (4000ms). Assume 50ms interval -> 80 steps
            # Total growth = 200. Growth per step = 200/80 = 2.5
            new_w = current_w + 2.5
            if new_w >= 300:
                new_w = 300
                anim_state["phase"] = "hold"
                anim_state["step"] = 0
                instruction_lbl.configure(text="Hold... (7s)", text_color="#f59e0b")
                circle.configure(fg_color="#fcd34d")
            
            circle.configure(width=new_w, height=new_w)
            
        elif anim_state["phase"] == "hold":
            # Hold for 7 seconds (140 steps of 50ms)
            anim_state["step"] += 1
            if anim_state["step"] >= 140:
                anim_state["phase"] = "exhale"
                instruction_lbl.configure(text="Exhale... (8s)", text_color="#10b981")
                circle.configure(fg_color="#6ee7b7")
                
        elif anim_state["phase"] == "exhale":
            # Target width 100 over 8 seconds (8000ms). 160 steps
            # Shrink = 200. Shrink per step = 200/160 = 1.25
            new_w = current_w - 1.25
            if new_w <= 100:
                new_w = 100
                anim_state["phase"] = "inhale"
                instruction_lbl.configure(text="Inhale... (4s)", text_color="#3b82f6")
                circle.configure(fg_color="#93c5fd")
            
            circle.configure(width=new_w, height=new_w)

        if anim_state["running"]:
            # Check if this frame still exists
            if circle.winfo_exists():
                circle.after(50, animate)
            else:
                anim_state["running"] = False

    def toggle_animation():
        if anim_state["running"]:
            anim_state["running"] = False
            start_btn.configure(text="Start Exercise", fg_color="#3b82f6", hover_color="#2563eb")
            instruction_lbl.configure(text="Stopped", text_color="gray")
            circle.configure(width=100, height=100, fg_color="#38bdf8")
        else:
            anim_state["running"] = True
            anim_state["phase"] = "inhale"
            instruction_lbl.configure(text="Inhale... (4s)", text_color="#3b82f6")
            circle.configure(fg_color="#93c5fd")
            start_btn.configure(text="Stop Exercise", fg_color="#ef4444", hover_color="#dc2626")
            animate()

    start_btn = ctk.CTkButton(left_panel, text="Start Exercise", command=toggle_animation, corner_radius=12, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", height=40)
    start_btn.pack(pady=20)
    
    # --- Right Panel: CBT & Grounding ---
    ctk.CTkLabel(right_panel, text="CBT & Grounding", font=font_sub, text_color="black").pack(pady=(20, 5))
    
    cbt_scroll = ctk.CTkScrollableFrame(right_panel, fg_color="transparent")
    cbt_scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    
    # 5-4-3-2-1 Grounding
    ctk.CTkLabel(cbt_scroll, text="5-4-3-2-1 Grounding Technique", font=font_sub, text_color="#c084fc").pack(anchor="w", pady=(10, 5))
    ctk.CTkLabel(cbt_scroll, text="Acknowledge the following around you to ground yourself in the present moment:", text_color="black", wraplength=300, justify="left").pack(anchor="w")
    
    grounding_steps = [
        "👁️ 5 things you can SEE",
        "🖐️ 4 things you can FEEL",
        "👂 3 things you can HEAR",
        "👃 2 things you can SMELL",
        "👅 1 thing you can TASTE"
    ]
    for step in grounding_steps:
        ctk.CTkLabel(cbt_scroll, text=step, text_color="#334155", font=font_text).pack(anchor="w", padx=10, pady=2)
        
    # CBT Reframing
    ctk.CTkLabel(cbt_scroll, text="Thought Reframing (CBT)", font=font_sub, text_color="#f472b6").pack(anchor="w", pady=(25, 5))
    
    reframes = [
        ("Anxious Thought:", "I'm losing control, this is a disaster.", "#ef4444"),
        ("Reframe:", "I am feeling uncomfortable right now, but I am safe and this feeling will pass.", "#22c55e"),
        ("Anxious Thought:", "Everyone is judging me.", "#ef4444"),
        ("Reframe:", "Most people are focused on themselves. I don't need everyone's approval.", "#22c55e")
    ]
    
    for prefix, txt, col in reframes:
        row = ctk.CTkFrame(cbt_scroll, fg_color="transparent")
        row.pack(fill="x", pady=2)
        ctk.CTkLabel(row, text=prefix, text_color=col, font=font_text, width=120, anchor="w").pack(side="left")
        ctk.CTkLabel(row, text=txt, text_color="black", font=font_text, wraplength=200, justify="left").pack(side="left", fill="x", expand=True)
