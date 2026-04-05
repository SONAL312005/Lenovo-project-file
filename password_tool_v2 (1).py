"""
Password Generator Tool
Clean UI | Fully Working | Beginner Friendly
"""

import tkinter as tk
from tkinter import messagebox
import random
import string
import re

# ══════════════════════════════════════════
#  COLOR THEME  (Teal / Green)
# ══════════════════════════════════════════
BG       = "#f0faf8"
WHITE    = "#ffffff"
HEADER   = "#0d9488"
HEADER2  = "#0f766e"
ACCENT   = "#0d9488"
ACCENT_H = "#0f766e"
LIGHT    = "#ccfbf1"
TEXT     = "#134e4a"
GRAY     = "#6b7280"
BORDER   = "#99f6e4"
GREEN    = "#16a34a"
RED      = "#dc2626"
ORANGE   = "#ea580c"
BLUE     = "#0369a1"
FONT     = "Segoe UI"

# ══════════════════════════════════════════
#  LOGIC
# ══════════════════════════════════════════
def generate_password(length, upper, lower, digits, symbols):
    chars = ""
    if upper:   chars += string.ascii_uppercase
    if lower:   chars += string.ascii_lowercase
    if digits:  chars += string.digits
    if symbols: chars += "!@#$%^&*()"
    if not chars:
        return None
    rng = random.SystemRandom()
    return ''.join(rng.choice(chars) for _ in range(length))


def check_strength(pw):
    checks = [
        len(pw) >= 8,
        len(pw) >= 12,
        bool(re.search(r'[A-Z]', pw)),
        bool(re.search(r'[a-z]', pw)),
        bool(re.search(r'\d', pw)),
        bool(re.search(r'[!@#$%^&*(),.?\":{}|<>]', pw)),
    ]
    score = sum(checks)
    if score <= 2:   label, color = "Weak",        RED
    elif score == 3: label, color = "Medium",      ORANGE
    elif score == 4: label, color = "Strong",      BLUE
    else:            label, color = "Very Strong", GREEN
    return checks, score, label, color


# ══════════════════════════════════════════
#  MAIN APP
# ══════════════════════════════════════════
class PasswordTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("500x680")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)
        self._build_header()
        self._build_generator()

    # ── Header ─────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self.root, bg=HEADER, pady=22)
        hdr.pack(fill="x")

        tk.Label(
            hdr,
            text="🔐  Password Generator",
            font=(FONT, 17, "bold"),
            fg=WHITE, bg=HEADER
        ).pack()

        tk.Label(
            hdr,
            text="Create strong & secure passwords instantly",
            font=(FONT, 9),
            fg="#99f6e4", bg=HEADER
        ).pack(pady=(4, 0))

    # ── Card Helper ────────────────────
    def _card(self, parent, pady=(0, 14)):
        frame = tk.Frame(
            parent, bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        frame.pack(fill="x", padx=24, pady=pady)
        return frame

    def _section_label(self, parent, text):
        tk.Label(
            parent, text=text,
            font=(FONT, 8, "bold"),
            fg=GRAY, bg=WHITE
        ).pack(anchor="w", padx=14, pady=(12, 2))
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(0, 6))

    # ════════════════════════════════════
    #  GENERATOR
    # ════════════════════════════════════
    def _build_generator(self):
        # Scrollable canvas so nothing gets cut off
        canvas = tk.Canvas(self.root, bg=BG, highlightthickness=0)
        canvas.pack(fill="both", expand=True)

        scroll = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set)

        content = tk.Frame(canvas, bg=BG)
        win = canvas.create_window((0, 0), window=content, anchor="nw")

        def _on_resize(e):
            canvas.itemconfig(win, width=e.width)
        canvas.bind("<Configure>", _on_resize)

        def _on_frame(e):
            canvas.configure(scrollregion=canvas.bbox("all"))
        content.bind("<Configure>", _on_frame)

        canvas.bind_all("<MouseWheel>",
            lambda e: canvas.yview_scroll(-1 if e.delta > 0 else 1, "units"))

        tk.Frame(content, bg=BG, height=14).pack()

        # ── Length Card ──
        c1 = self._card(content)
        self._section_label(c1, "PASSWORD LENGTH")

        row = tk.Frame(c1, bg=WHITE)
        row.pack(fill="x", padx=14, pady=(0, 14))

        self.len_var = tk.IntVar(value=12)

        self.len_num = tk.Label(
            row, text="12",
            font=(FONT, 28, "bold"),
            fg=ACCENT, bg=WHITE, width=3, anchor="e"
        )
        self.len_num.pack(side="right")

        tk.Scale(
            row, from_=6, to=32,
            orient="horizontal",
            variable=self.len_var,
            showvalue=False,
            bg=WHITE, fg=ACCENT,
            troughcolor=LIGHT,
            activebackground=ACCENT,
            highlightthickness=0,
            sliderlength=22, width=12, bd=0,
            command=lambda v: self.len_num.config(text=str(int(float(v))))
        ).pack(fill="x", side="left", expand=True, padx=(0, 10))

        # ── Options Card ──
        c2 = self._card(content)
        self._section_label(c2, "CHARACTER OPTIONS")

        self.v_upper  = tk.BooleanVar(value=True)
        self.v_lower  = tk.BooleanVar(value=True)
        self.v_digits = tk.BooleanVar(value=True)
        self.v_sym    = tk.BooleanVar(value=False)

        for txt, var in [
            ("  Uppercase Letters   (A - Z)", self.v_upper),
            ("  Lowercase Letters   (a - z)", self.v_lower),
            ("  Numbers             (0 - 9)", self.v_digits),
            ("  Symbols          (!@#$%^&*)", self.v_sym),
        ]:
            tk.Checkbutton(
                c2, text=txt, variable=var,
                font=(FONT, 11), fg=TEXT, bg=WHITE,
                selectcolor=LIGHT,
                activebackground=WHITE,
                activeforeground=ACCENT,
                anchor="w", cursor="hand2",
                pady=5
            ).pack(fill="x", padx=10)

        tk.Frame(c2, bg=WHITE, height=6).pack()

        # ── Generate Button ──
        self.gen_btn = tk.Button(
            content,
            text="  ⚡  Generate Password  ",
            command=self._do_generate,
            font=(FONT, 12, "bold"),
            bg=ACCENT, fg=WHITE,
            activebackground=ACCENT_H,
            activeforeground=WHITE,
            relief="flat", cursor="hand2",
            pady=14, bd=0
        )
        self.gen_btn.pack(fill="x", padx=24, pady=(0, 14))
        self.gen_btn.bind("<Enter>", lambda e: self.gen_btn.config(bg=ACCENT_H))
        self.gen_btn.bind("<Leave>", lambda e: self.gen_btn.config(bg=ACCENT))

        # ── Result Card ──
        c3 = self._card(content, pady=(0, 20))
        self._section_label(c3, "GENERATED PASSWORD")

        self.pw_var = tk.StringVar()
        self.pw_entry = tk.Entry(
            c3,
            textvariable=self.pw_var,
            font=("Courier New", 14, "bold"),
            fg=ACCENT, bg=LIGHT,
            relief="flat", justify="center",
            bd=14, insertbackground=ACCENT,
            state="readonly",
            readonlybackground=LIGHT
        )
        self.pw_entry.pack(fill="x", padx=12, pady=(6, 10))

        tk.Button(
            c3,
            text="📋   Copy to Clipboard",
            command=self._do_copy,
            font=(FONT, 10),
            bg=WHITE, fg=ACCENT,
            activebackground=LIGHT,
            activeforeground=ACCENT_H,
            relief="flat", cursor="hand2",
            pady=9, bd=0
        ).pack(pady=(0, 10))

    def _do_generate(self):
        pw = generate_password(
            self.len_var.get(),
            self.v_upper.get(),
            self.v_lower.get(),
            self.v_digits.get(),
            self.v_sym.get()
        )
        if pw is None:
            messagebox.showwarning(
                "No Options Selected",
                "Please select at least one character type!"
            )
            return
        self.pw_var.set(pw)
        _, _, _, color = check_strength(pw)
        self.pw_entry.config(fg=color)

    def _do_copy(self):
        pw = self.pw_var.get()
        if not pw:
            messagebox.showwarning("Empty", "Please generate a password first!")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        self.root.update()
        messagebox.showinfo("Copied! ✅", "Password copied to clipboard successfully!")


# ══════════════════════════════════════════
#  RUN
# ══════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    PasswordTool(root)
    root.mainloop()
