import tkinter as tk
from tkinter import ttk
import random
import sys

# ---------------- Sound ---------------- #
def play_sound():
    try:
        if sys.platform.startswith("win"):
            import winsound
            winsound.Beep(1200, 150)
        else:
            root.bell()
    except:
        pass


# ---------------- Game Logic ---------------- #
def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (
        (user == "Rock" and computer == "Scissors") or
        (user == "Scissors" and computer == "Paper") or
        (user == "Paper" and computer == "Rock")
    ):
        return "user"
    else:
        return "computer"


def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(["Rock", "Paper", "Scissors"])
    result = determine_winner(user_choice, computer_choice)

    user_lbl.config(text=user_choice)
    comp_lbl.config(text=computer_choice)

    if result == "user":
        user_score += 1
        result_lbl.config(text="YOU GOT THE POINT 🎉", foreground="#22c55e")
    elif result == "computer":
        computer_score += 1
        result_lbl.config(text="OOPS! MISSED A CHANCE 💻", foreground="#ef4444")
    else:
        result_lbl.config(text="IT'S A TIE 🤝", foreground="#facc15")

    score_lbl.config(text=f"{user_score}  :  {computer_score}")

    if user_score == target_score or computer_score == target_score:
        end_game()
    else:
        choice_frame.pack_forget()
        next_btn.pack(pady=15)


# ---------------- GAME END (STREAK UPDATED HERE ONLY) ---------------- #
def end_game():
    global user_game_streak, computer_game_streak

    choice_frame.pack_forget()
    next_btn.pack_forget()

    if user_score > computer_score:
        user_game_streak += 1
        computer_game_streak = 0
        result_lbl.config(text="🏆 YOU WON THE GAME!", foreground="#22c55e")
    else:
        computer_game_streak += 1
        user_game_streak = 0
        result_lbl.config(text="💻 COMPUTER WON THE GAME", foreground="#ef4444")

    streak_lbl.config(
        text=f"🔥 You: {user_game_streak}   |   🤖 Computer: {computer_game_streak}"
    )

    end_frame.pack(pady=20)


# ---------------- Flow ---------------- #
def start_round():
    result_lbl.config(text="")
    user_lbl.config(text="—")
    comp_lbl.config(text="—")
    next_btn.pack_forget()
    show_countdown()


def show_countdown():
    countdown_lbl.config(text="ROCK PAPER SCISSORS")
    root.after(600, shoot)


def shoot():
    countdown_lbl.config(text="SHOOT!")
    play_sound()
    root.after(400, enable_choices)


def enable_choices():
    countdown_lbl.config(text="")
    choice_frame.pack(pady=20)


# ---------------- Target ---------------- #
def set_target():
    global target_score, user_score, computer_score

    val = target_entry.get()
    if not val.isdigit() or int(val) <= 0:
        error_lbl.config(text="Enter a valid number")
        return

    target_score = int(val)
    user_score = 0
    computer_score = 0

    target_value_lbl.config(text=f"Target: {target_score}")
    score_lbl.config(text="0  :  0")

    target_frame.pack_forget()
    start_round()


def reset_for_continue():
    end_frame.pack_forget()
    target_entry.delete(0, tk.END)
    error_lbl.config(text="")
    target_frame.pack(pady=25)


def exit_game():
    root.destroy()


# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("500x650")
root.resizable(False, False)
root.configure(bg="#020617")

style = ttk.Style()
style.theme_use("clam")

style.configure("Primary.TButton", font=("Segoe UI", 11, "bold"),
                padding=10, background="#2563eb", foreground="white")
style.map("Primary.TButton", background=[("active", "#1d4ed8")])

style.configure("Choice.TButton", font=("Segoe UI", 11, "bold"),
                padding=12, background="#1e293b", foreground="white")
style.map("Choice.TButton", background=[("active", "#334155")])

style.configure("Danger.TButton", font=("Segoe UI", 11, "bold"),
                padding=10, background="#ef4444", foreground="white")
style.map("Danger.TButton", background=[("active", "#b91c1c")])

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_BIG = ("Segoe UI", 18, "bold")
FONT_MED = ("Segoe UI", 12)

user_score = 0
computer_score = 0
target_score = 0

# GAME-LEVEL STREAKS
user_game_streak = 0
computer_game_streak = 0

# Title
tk.Label(root, text="ROCK  PAPER  SCISSORS",
         font=FONT_TITLE, fg="white", bg="#020617").pack(pady=12)

# Target display
target_value_lbl = tk.Label(root, text="Target: —",
                            font=("Segoe UI", 11, "bold"),
                            fg="#38bdf8", bg="#020617")
target_value_lbl.pack()

# Streak display (GAME streak)
streak_lbl = tk.Label(root,
                      text="🔥 You: 0     🤖 Computer: 0",
                      font=("Segoe UI", 15, "bold"),
                      fg="#facc15", bg="#020617")
streak_lbl.pack(pady=5)

container = tk.Frame(root, bg="#020617")
container.pack(expand=True)

# Target input
target_frame = tk.Frame(container, bg="#020617")
target_frame.pack(pady=25)

tk.Label(target_frame, text="SET TARGET SCORE",
         font=FONT_MED, fg="#94a3b8", bg="#020617").pack()

target_entry = tk.Entry(target_frame, font=FONT_BIG, width=6, justify="center")
target_entry.pack(pady=8)

ttk.Button(target_frame, text="START GAME",
           style="Primary.TButton",
           command=set_target).pack(pady=6)

error_lbl = tk.Label(target_frame, text="",
                     fg="#ef4444", bg="#020617",
                     font=("Segoe UI", 10))
error_lbl.pack()

# Countdown
countdown_lbl = tk.Label(container, text="",
                         font=FONT_BIG, fg="#38bdf8",
                         bg="#020617")
countdown_lbl.pack(pady=10)

# Score
score_lbl = tk.Label(container, text="0  :  0",
                     font=("Segoe UI", 26, "bold"),
                     fg="white", bg="#020617")
score_lbl.pack(pady=5)

# VS row
vs_frame = tk.Frame(container, bg="#020617")
vs_frame.pack(pady=5)

user_lbl = tk.Label(vs_frame, text="—", font=FONT_MED,
                    fg="white", bg="#020617")
user_lbl.pack(side="left", padx=20)

tk.Label(vs_frame, text="VS", fg="#64748b",
         bg="#020617").pack(side="left")

comp_lbl = tk.Label(vs_frame, text="—", font=FONT_MED,
                    fg="white", bg="#020617")
comp_lbl.pack(side="left", padx=20)

# Result
result_lbl = tk.Label(container, text="",
                      font=FONT_MED, bg="#020617")
result_lbl.pack(pady=10)

# Choice buttons
choice_frame = tk.Frame(container, bg="#020617")

for choice in ["Rock", "Paper", "Scissors"]:
    ttk.Button(choice_frame, text=choice.upper(),
               style="Choice.TButton",
               command=lambda c=choice: play(c)
               ).pack(side="left", padx=8)

# Next round
next_btn = ttk.Button(container, text="NEXT ROUND",
                      style="Primary.TButton",
                      command=start_round)

# End game buttons
end_frame = tk.Frame(container, bg="#020617")

ttk.Button(end_frame, text="CONTINUE",
           style="Primary.TButton",
           command=reset_for_continue).grid(row=0, column=0, padx=8)

ttk.Button(end_frame, text="EXIT",
           style="Danger.TButton",
           command=exit_game).grid(row=0, column=1, padx=8)

root.mainloop()
