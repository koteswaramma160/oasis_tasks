import secrets
import string
import tkinter as tk
from tkinter import ttk, messagebox

AMBIGUOUS = set("0O1lI")

class PasswordGenerator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Secure Password Generator")
        self.geometry("540x590")
        self.minsize(480, 540)
        self.configure(bg="#f4f7fb")
        self.history = []
        self._build_ui()

    def _build_ui(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TLabel", background="#f4f7fb", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 21, "bold"), foreground="#183153")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("Accent.TButton", background="#2463eb", foreground="white")
        style.map("Accent.TButton", background=[("active", "#1749bd")])

        root = ttk.Frame(self, padding=24)
        root.pack(fill="both", expand=True)
        ttk.Label(root, text="Secure Password Generator", style="Title.TLabel").pack(anchor="w")
        ttk.Label(root, text="Create a strong password with your preferred character types.").pack(anchor="w", pady=(4, 18))

        length_row = ttk.Frame(root)
        length_row.pack(fill="x", pady=5)
        ttk.Label(length_row, text="Password length").pack(side="left")
        self.length_var = tk.IntVar(value=16)
        self.length_spin = ttk.Spinbox(length_row, from_=8, to=64, textvariable=self.length_var, width=8)
        self.length_spin.pack(side="right")

        options = ttk.LabelFrame(root, text="Include character types", padding=12)
        options.pack(fill="x", pady=12)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        self.ambiguous_var = tk.BooleanVar(value=False)
        for label, var in [
            ("Uppercase letters (A–Z)", self.upper_var),
            ("Lowercase letters (a–z)", self.lower_var),
            ("Numbers (0–9)", self.digits_var),
            ("Symbols (!@#$...)", self.symbols_var),
        ]:
            ttk.Checkbutton(options, text=label, variable=var).pack(anchor="w", pady=3)
        ttk.Checkbutton(options, text="Allow ambiguous characters (0, O, 1, l, I)", variable=self.ambiguous_var).pack(anchor="w", pady=(8, 3))

        ttk.Button(root, text="Generate Password", style="Accent.TButton", command=self.generate).pack(fill="x", pady=(8, 12))
        result_box = ttk.LabelFrame(root, text="Generated password", padding=12)
        result_box.pack(fill="x")
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(result_box, textvariable=self.password_var, font=("Consolas", 13), justify="center")
        self.password_entry.pack(fill="x", pady=(0, 10))
        self.strength_var = tk.StringVar(value="Strength: not generated")
        ttk.Label(result_box, textvariable=self.strength_var, foreground="#15803d").pack(anchor="w")
        ttk.Button(result_box, text="Copy to Clipboard", command=self.copy_password).pack(fill="x", pady=(10, 0))

        history_box = ttk.LabelFrame(root, text="Recent passwords (this session only)", padding=10)
        history_box.pack(fill="both", expand=True, pady=14)
        self.history_list = tk.Listbox(history_box, height=5, font=("Consolas", 10))
        self.history_list.pack(fill="both", expand=True)
        ttk.Label(root, text="Passwords are not saved to disk. Copy and store them securely.",
                  foreground="#64748b").pack(anchor="w")

    def generate(self):
        try:
            length = int(self.length_var.get())
        except (ValueError, tk.TclError):
            messagebox.showerror("Invalid length", "Enter a whole-number password length.")
            return
        if not 8 <= length <= 64:
            messagebox.showerror("Invalid length", "Choose a length between 8 and 64.")
            return

        selected = []
        if self.upper_var.get(): selected.append(string.ascii_uppercase)
        if self.lower_var.get(): selected.append(string.ascii_lowercase)
        if self.digits_var.get(): selected.append(string.digits)
        if self.symbols_var.get(): selected.append("!@#$%^&*()-_=+[]{};:,.?")
        if len(selected) < 2:
            messagebox.showerror("Choose character types", "Select at least two character types.")
            return

        if not self.ambiguous_var.get():
            selected = ["".join(c for c in group if c not in AMBIGUOUS) for group in selected]
        if any(not group for group in selected):
            messagebox.showerror("Character selection", "One selected character set is empty.")
            return
        if length < len(selected):
            messagebox.showerror("Password length", "Length must be at least the number of selected types.")
            return

                                                                    
        chars = [secrets.choice(group) for group in selected]
        pool = "".join(selected)
        chars.extend(secrets.choice(pool) for _ in range(length - len(chars)))
        secrets.SystemRandom().shuffle(chars)
        password = "".join(chars)
        self.password_var.set(password)

        variety = len(selected)
        if length >= 16 and variety >= 3:
            strength = "Strong"
        elif length >= 12 and variety >= 2:
            strength = "Medium"
        else:
            strength = "Basic"
        self.strength_var.set(f"Strength: {strength}  |  Length: {length}  |  Types: {variety}")

        self.history.insert(0, password)
        self.history = self.history[:5]
        self.history_list.delete(0, tk.END)
        for item in self.history:
            self.history_list.insert(tk.END, item)

    def copy_password(self):
        password = self.password_var.get()
        if not password:
            messagebox.showinfo("Nothing to copy", "Generate a password first.")
            return
        self.clipboard_clear()
        self.clipboard_append(password)
        self.update()
        messagebox.showinfo("Copied", "Password copied to clipboard.")

if __name__ == "__main__":
    PasswordGenerator().mainloop()
