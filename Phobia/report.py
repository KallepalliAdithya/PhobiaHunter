import customtkinter as ctk
import datetime
import webbrowser
from pathlib import Path
from tkinter import messagebox

def generate_html_report(user_data, base_dir):
    sessions = user_data.get("sessions", [])
    journals = user_data.get("journals", [])
    
    total_sessions = len(sessions)
    total_journals = len(journals)
    
    # Calculate some basic stats
    avg_anxiety = "N/A"
    if sessions:
        avg_anxiety = round(sum(s.get("rating", 0) for s in sessions) / len(sessions), 1)
        
    latest_mood = "N/A"
    recent_triggers = set()
    if journals:
        latest_mood = journals[-1].get("summary", "N/A")
        for j in journals[-5:]: # last 5 journals
            if "triggers" in j:
                recent_triggers.update(j["triggers"])
                
    triggers_str = ", ".join(recent_triggers) if recent_triggers else "None detected recently"
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Phobia Tracker - Patient Report</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #333; line-height: 1.6; padding: 40px; max-width: 800px; margin: auto; }}
            h1 {{ color: #c084fc; border-bottom: 2px solid #f472b6; padding-bottom: 10px; }}
            h2 {{ color: #f472b6; margin-top: 30px; }}
            .summary-box {{ background-color: #f8fafc; padding: 20px; border-radius: 10px; border: 1px solid #e2e8f0; }}
            .stat {{ font-weight: bold; color: #3b82f6; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 15px; }}
            th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
            th {{ background-color: #f1f5f9; }}
            .footer {{ margin-top: 50px; font-size: 12px; color: #888; text-align: center; }}
        </style>
    </head>
    <body>
        <h1>Phobia Tracker - Patient Report</h1>
        <p><strong>Generated on:</strong> {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
        
        <div class="summary-box">
            <h2>Assistant & Usage Summary</h2>
            <p>Total Check-in Sessions: <span class="stat">{total_sessions}</span></p>
            <p>Total Journal Entries: <span class="stat">{total_journals}</span></p>
            <p>Average Anxiety Level (from Check-ins): <span class="stat">{avg_anxiety} / 10</span></p>
            <p>Recently Detected Triggers: <span class="stat">{triggers_str}</span></p>
            <p>Latest Assistant Mood Analysis: <span class="stat">{latest_mood}</span></p>
        </div>
        
        <h2>Recent Check-in Sessions</h2>
        <table>
            <tr><th>Date</th><th>Anxiety Rating</th><th>Notes</th></tr>
    """
    
    for s in sessions[-5:][::-1]: # Show last 5
        html_content += f"<tr><td>{s.get('date', '')}</td><td>{s.get('rating', '')}/10</td><td>{s.get('note', '')}</td></tr>"
        
    html_content += """
        </table>
        
        <h2>Recent Journal Entries</h2>
        <table>
            <tr><th>Date</th><th>Journal Snippet</th><th>Assistant Score</th></tr>
    """
    
    for j in journals[-5:][::-1]:
        snippet = j.get('text', '')[:60] + "..." if len(j.get('text', '')) > 60 else j.get('text', '')
        html_content += f"<tr><td>{j.get('date', '')}</td><td>{snippet}</td><td>{j.get('score', '')}/10</td></tr>"
        
    html_content += """
        </table>
        
        <div class="footer">
            Generated automatically by the PhobiaTracker assistant. <br>
            Please share this report with your healthcare provider or therapist to discuss your progress.
        </div>
    </body>
    </html>
    """
    
    report_path = base_dir / "doctor_report.html"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    return report_path

def render_report_page(content, font_header, font_sub, font_text, app_width, user_data, base_dir):
    for w in content.winfo_children():
        w.destroy()
        
    header = ctk.CTkLabel(content, text="📄 Doctor Report Generator", font=font_header, text_color="black")
    header.pack(pady=(12, 6))
    
    desc = ctk.CTkLabel(content, text="Generate a professional summary of your anxiety history, mood tracking, and assistant insights.\nThis report can be easily printed as a PDF to share with your doctor or therapist.", text_color="gray", font=font_text, justify="center")
    desc.pack(pady=(0, 20))
    
    card = ctk.CTkFrame(content, corner_radius=15, fg_color="#ffffff", border_width=1, border_color="#dddddd")
    card.pack(pady=20, padx=40, fill="both", expand=True)
    
    ctk.CTkLabel(card, text="What's included in the report?", font=font_sub, text_color="black").pack(pady=(20, 10))
    
    items = [
        "✔️ Overall anxiety averages and trends",
        "✔️ Total sessions and journal entries",
        "✔️ Assistant-detected stress triggers (from journals)",
        "✔️ Recent daily check-in notes",
        "✔️ Latest assistant mood summaries"
    ]
    
    for item in items:
        ctk.CTkLabel(card, text=item, font=font_text, text_color="#334155", anchor="w").pack(padx=40, pady=4, fill="x")
        
    def do_generate():
        try:
            path = generate_html_report(user_data, base_dir)
            msg = f"Report successfully generated!\n\nSaved at:\n{path}\n\nWould you like to open it now in your browser? You can print it as a PDF from there."
            if messagebox.askyesno("Success", msg):
                webbrowser.open(f"file://{path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report: {str(e)}")

    btn = ctk.CTkButton(card, text="Generate & View Report", command=do_generate, height=45, corner_radius=12, fg_color="#f472b6", hover_color="#ec4899", text_color="white", font=font_sub)
    btn.pack(pady=(30, 20))
