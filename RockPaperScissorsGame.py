import random
import tkinter as tk
from tkinter import messagebox

# --- Game Logic ---
def play(player_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    # Determine the winner
    if player_choice == computer_choice:
        result = "It's a tie!"
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "Computer wins!"
    
    # Update the display text in the window
    display_text = f"Your Choice: {player_choice}\nComputer's Choice: {computer_choice}\n\nResult: {result}"
    result_label.config(text=display_text)

# 1. Create the main window
root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.geometry("400x300")
root.config(padx=20, pady=20)

# 2. Add an introductory label
intro_label = tk.Label(root, text="Make your move:", font=("Arial", 14, "bold"))
intro_label.pack(pady=10)

# 3. Add Buttons for Player Choices
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.pack(side="left", padx=5)

paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.pack(side="left", padx=5)

scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_btn.pack(side="left", padx=5)

# 4. Add the Display Area for Messages
result_label = tk.Label(root, text="Waiting for your move...", font=("Arial", 12), justify="center", pady=20)
result_label.pack(expand=True)

# 5. Run the window application
root.mainloop()