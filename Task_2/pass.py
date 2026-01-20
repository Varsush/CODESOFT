import random
import string
import customtkinter as ctk

# ---------------- Appearance ---------------- #
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- App ---------------- #
app = ctk.CTk()
app.title("Secure Password Generator")
app.geometry("640x650")
app.resizable(False, False)

# ---------------- Logic ---------------- #
def calculate_strength(length, strength):
    score = 0
    if length >= 8:
        score += 30
    if length >= 12:
        score += 30
    if strength == "Medium":
        score += 20
    if strength == "Strong":
        score += 40
    return min(score, 100)

def animate_strength(target):
    strength_bar.set(0)
    steps = 30

    def fill(i=0):
        if i <= steps:
            strength_bar.set((target / steps) * i)
            app.after(12, fill, i + 1)

    fill()

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError
    except ValueError:
        password_entry.delete(0, "end")
        password_entry.insert(0, "⚠ Enter a valid number")
        return

    strength = strength_var.get()

    if strength == "Weak":
        chars = string.ascii_letters
    elif strength == "Medium":
        chars = string.ascii_letters + string.digits
    else:
        chars = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(chars) for _ in range(length))
    password_entry.delete(0, "end")
    password_entry.insert(0, password)

    score = calculate_strength(length, strength)
    animate_strength(score / 100)

    # Color feedback
    if score < 40:
        password_entry.configure(text_color="#f87171")
    elif score < 70:
        password_entry.configure(text_color="#facc15")
    else:
        password_entry.configure(text_color="#22c55e")

    copy_label.configure(text="")

def copy_password():
    pwd = password_entry.get()
    if pwd:
        app.clipboard_clear()
        app.clipboard_append(pwd)
        copy_label.configure(text="✅ Copied!", text_color="#22c55e")
        app.after(1200, lambda: copy_label.configure(text=""))

# ---------------- UI ---------------- #
outer = ctk.CTkFrame(app, corner_radius=26)
outer.pack(padx=18, pady=18, fill="both", expand=True)

# Title
ctk.CTkLabel(
    outer,
    text="🔐 Secure Password Generator",
    font=ctk.CTkFont(size=24, weight="bold")
).pack(pady=(24, 18))

# Length
ctk.CTkLabel(outer, text="Password Length").pack()
length_entry = ctk.CTkEntry(
    outer,
    width=180,
    height=36,
    justify="center",
    font=ctk.CTkFont(size=14)
)
length_entry.pack(pady=10)



# Strength
ctk.CTkLabel(outer, text="Password Strength").pack(pady=(8, 6))
strength_var = ctk.StringVar(value="Strong")

ctk.CTkSegmentedButton(
    outer,
    values=["Weak", "Medium", "Strong"],
    variable=strength_var
).pack(pady=10)

# Generate Button (Premium)
ctk.CTkButton(
    outer,
    text="Generate Password",
    height=46,
    corner_radius=18,
    font=ctk.CTkFont(size=15, weight="bold"),
    command=generate_password
).pack(pady=18)

# Strength Meter
ctk.CTkLabel(outer, text="Password Strength Meter").pack()
strength_bar = ctk.CTkProgressBar(
    outer,
    width=360,
    height=10,
    corner_radius=8
)
strength_bar.set(0)
strength_bar.pack(pady=10)

# Output Section (KEY CHANGE)
ctk.CTkLabel(outer, text="Generated Password").pack(pady=(18, 6))

password_entry = ctk.CTkEntry(
    outer,
    width=420,
    height=44,
    corner_radius=14,
    font=ctk.CTkFont(size=16, weight="bold"),
    justify="center"
)
password_entry.pack(pady=8)

# Copy Button
ctk.CTkButton(
    outer,
    text="📋 Copy Password",
    height=40,
    corner_radius=16,
    command=copy_password
).pack(pady=14)

copy_label = ctk.CTkLabel(outer, text="")
copy_label.pack()

# Footer
ctk.CTkLabel(
    outer,
    text="Secure • Offline • No Data Stored",
    font=ctk.CTkFont(size=11),
    text_color="#9ca3af"
).pack(side="bottom", pady=12)

app.mainloop()
