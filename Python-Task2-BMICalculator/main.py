import csv
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "bmi_records.csv")
FIELDS = ["timestamp", "name", "weight_kg", "height_m", "bmi", "category"]

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"

def save_record(record):
    try:
        file_exists = os.path.exists(DATA_FILE)
        with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)
    except OSError as exc:
        raise RuntimeError(f"Could not save the record: {exc}") from exc

def read_records():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except (OSError, csv.Error) as exc:
        raise RuntimeError(f"Could not read saved records: {exc}") from exc

class BMICalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI Calculator")
        self.geometry("520x610")
        self.minsize(460, 560)
        self.configure(bg="#f3f6fb")
        self._build_ui()

    def _build_ui(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TLabel", background="#f3f6fb", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 21, "bold"), foreground="#183153")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("Accent.TButton", background="#2463eb", foreground="white")
        style.map("Accent.TButton", background=[("active", "#1749bd")])

        outer = ttk.Frame(self, padding=24)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="BMI Calculator", style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text="Enter your details to calculate your Body Mass Index.").pack(anchor="w", pady=(4, 20))

        form = ttk.LabelFrame(outer, text="Your details", padding=16)
        form.pack(fill="x")
        self.name_var = tk.StringVar()
        self.weight_var = tk.StringVar()
        self.height_var = tk.StringVar()
        for label, var, hint in [
            ("Name", self.name_var, "e.g. Alex"),
            ("Weight (kg)", self.weight_var, "e.g. 65"),
            ("Height (metres)", self.height_var, "e.g. 1.70"),
        ]:
            row = ttk.Frame(form)
            row.pack(fill="x", pady=7)
            ttk.Label(row, text=label, width=18).pack(side="left")
            entry = ttk.Entry(row, textvariable=var)
            entry.pack(side="left", fill="x", expand=True)
            entry.insert(0, "")
        ttk.Button(outer, text="Calculate BMI", style="Accent.TButton", command=self.calculate).pack(fill="x", pady=16)

        self.result_var = tk.StringVar(value="Your result will appear here.")
        self.result_label = tk.Label(outer, textvariable=self.result_var, bg="white", fg="#183153",
                                     font=("Segoe UI", 13, "bold"), padx=16, pady=20,
                                     wraplength=420, justify="center", relief="solid", bd=1)
        self.result_label.pack(fill="x")
        ttk.Label(outer, text="BMI categories: Underweight < 18.5 | Normal 18.5–24.9 | "
                              "Overweight 25–29.9 | Obese ≥ 30",
                  wraplength=440, justify="left").pack(anchor="w", pady=14)
        buttons = ttk.Frame(outer)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="View saved records", command=self.show_records).pack(side="left")
        ttk.Button(buttons, text="Clear", command=self.clear).pack(side="right")
        ttk.Label(outer, text="This calculator is for general information only, not a medical diagnosis.",
                  foreground="#64748b", wraplength=440).pack(anchor="w", pady=(18, 0))

    def calculate(self):
        name = self.name_var.get().strip()
        try:
            weight = float(self.weight_var.get())
            height = float(self.height_var.get())
            if not name:
                raise ValueError("Please enter a name.")
            if weight <= 0 or height <= 0:
                raise ValueError("Weight and height must be greater than zero.")
            if weight > 500 or height > 3:
                raise ValueError("Please check the entered weight and height.")
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc) if str(exc).startswith("Please") else
                                 "Enter a valid name, weight, and height using numbers.")
            return

        bmi = weight / (height ** 2)
        category = classify_bmi(bmi)
        self.result_var.set(f"{name}: BMI {bmi:.2f}\nCategory: {category}")
        colors = {"Underweight": "#d97706", "Normal": "#15803d",
                  "Overweight": "#b45309", "Obese": "#b91c1c"}
        self.result_label.configure(fg=colors[category])
        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "name": name, "weight_kg": f"{weight:.2f}", "height_m": f"{height:.2f}",
            "bmi": f"{bmi:.2f}", "category": category
        }
        try:
            save_record(record)
        except RuntimeError as exc:
            messagebox.showwarning("Save warning", str(exc))

    def show_records(self):
        try:
            records = read_records()
        except RuntimeError as exc:
            messagebox.showerror("File error", str(exc))
            return
        win = tk.Toplevel(self)
        win.title("Saved BMI Records")
        win.geometry("700x350")
        columns = ("timestamp", "name", "weight_kg", "height_m", "bmi", "category")
        tree = ttk.Treeview(win, columns=columns, show="headings")
        headings = ["Date & time", "Name", "Weight (kg)", "Height (m)", "BMI", "Category"]
        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(col, width=110, anchor="center")
        for rec in records[-200:]:
            tree.insert("", "end", values=[rec.get(c, "") for c in columns])
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        if not records:
            ttk.Label(win, text="No records saved yet.").pack(pady=8)

    def clear(self):
        self.name_var.set("")
        self.weight_var.set("")
        self.height_var.set("")
        self.result_var.set("Your result will appear here.")
        self.result_label.configure(fg="#183153")

if __name__ == "__main__":
    BMICalculator().mainloop()
