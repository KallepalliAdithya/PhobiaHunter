import json
import hashlib
import customtkinter as ctk
from tkinter import messagebox

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

class AuthManager:
    def __init__(self, app, base_dir, font_header, font_sub, on_success):
        self.app = app
        self.base_dir = base_dir
        self.font_header = font_header
        self.font_sub = font_sub
        self.on_success = on_success
        
        self.auth_frame = ctk.CTkFrame(app, corner_radius=20, fg_color="#ffffff", border_color="#dddddd", border_width=1, width=400, height=450)
        self.auth_frame.pack_propagate(False)

    def show_login(self):
        for w in self.auth_frame.winfo_children():
            w.destroy()
            
        self.auth_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # App logo or title
        ctk.CTkLabel(self.auth_frame, text="Phobia Tracker", font=self.font_header, text_color="#c084fc").pack(pady=(40, 10))
        ctk.CTkLabel(self.auth_frame, text="Welcome Back", font=self.font_sub, text_color="gray").pack(pady=(0, 20))
        
        user_entry = ctk.CTkEntry(self.auth_frame, placeholder_text="Username", width=250, corner_radius=12, text_color="black")
        user_entry.pack(pady=10)
        
        pass_entry = ctk.CTkEntry(self.auth_frame, placeholder_text="Password", show="*", width=250, corner_radius=12, text_color="black")
        pass_entry.pack(pady=10)
        
        def do_login():
            u = user_entry.get().strip()
            p = pass_entry.get().strip()
            if not u or not p:
                messagebox.showerror("Error", "Please fill all fields")
                return
                
            accounts_file = self.base_dir / "accounts.json"
            if accounts_file.exists():
                with open(accounts_file, "r") as f:
                    accounts = json.load(f)
            else:
                accounts = {}
                
            if u in accounts and accounts[u] == hash_password(p):
                self.auth_frame.place_forget()
                self.on_success()
            else:
                messagebox.showerror("Error", "Invalid username or password")

        ctk.CTkButton(self.auth_frame, text="Login", command=do_login, width=250, corner_radius=12, fg_color="#c084fc", hover_color="#a855f7", text_color="white").pack(pady=20)
        
        ctk.CTkButton(self.auth_frame, text="Create Account", command=self.show_signup, width=250, corner_radius=12, fg_color="transparent", border_width=1, border_color="#c084fc", text_color="#c084fc", hover_color="#f3e8ff").pack(pady=5)

    def show_signup(self):
        for w in self.auth_frame.winfo_children():
            w.destroy()
            
        self.auth_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(self.auth_frame, text="Create Account", font=self.font_header, text_color="#f472b6").pack(pady=(40, 20))
        
        user_entry = ctk.CTkEntry(self.auth_frame, placeholder_text="Username", width=250, corner_radius=12, text_color="black")
        user_entry.pack(pady=10)
        
        pass_entry = ctk.CTkEntry(self.auth_frame, placeholder_text="Password", show="*", width=250, corner_radius=12, text_color="black")
        pass_entry.pack(pady=10)
        
        pass_confirm = ctk.CTkEntry(self.auth_frame, placeholder_text="Confirm Password", show="*", width=250, corner_radius=12, text_color="black")
        pass_confirm.pack(pady=10)
        
        def do_signup():
            u = user_entry.get().strip()
            p = pass_entry.get().strip()
            c = pass_confirm.get().strip()
            
            if not u or not p or not c:
                messagebox.showerror("Error", "Please fill all fields")
                return
            if p != c:
                messagebox.showerror("Error", "Passwords do not match")
                return
                
            accounts_file = self.base_dir / "accounts.json"
            if accounts_file.exists():
                with open(accounts_file, "r") as f:
                    accounts = json.load(f)
            else:
                accounts = {}
                
            if u in accounts:
                messagebox.showerror("Error", "Username already exists")
                return
                
            accounts[u] = hash_password(p)
            with open(accounts_file, "w") as f:
                json.dump(accounts, f, indent=4)
                
            messagebox.showinfo("Success", "Account created successfully! Please login.")
            self.show_login()

        ctk.CTkButton(self.auth_frame, text="Sign Up", command=do_signup, width=250, corner_radius=12, fg_color="#f472b6", hover_color="#ec4899", text_color="white").pack(pady=20)
        
        ctk.CTkButton(self.auth_frame, text="Back to Login", command=self.show_login, width=250, corner_radius=12, fg_color="transparent", border_width=1, border_color="#f472b6", text_color="#f472b6", hover_color="#fdf2f8").pack(pady=5)
