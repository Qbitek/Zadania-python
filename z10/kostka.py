import tkinter as tk
import random

def play(players_choice):
    options = ["Papier", "Kamień", "Nożyce"]
    computers_choice = random.choice(options)
    
    if players_choice == computers_choice:
        result = "Remis!"
        result_color = "gray"
    elif (players_choice == "Papier" and computers_choice == "Kamień") or \
         (players_choice == "Kamień" and computers_choice == "Nożyce") or \
         (players_choice == "Nożyce" and computers_choice == "Papier"):
       result = "Zwycięstwo!"
       result_color = "blue"
    else:
        result = "Porażka."
        result_color = "red"
    choices_label.config(text=f"Ty: {players_choice}    Komputer: {computers_choice}")
    result_label.config(text=result, fg=result_color)

root = tk.Tk()
root.title("Papier, Kamień, Nożyce")
root.geometry("400x300")

instruction = tk.Label(root, text="Wybierz swój ruch:", font=("Arial", 14), pady=20)
instruction.pack()

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_p = tk.Button(frame_buttons, text="Papier ✋", width=10, command=lambda: play("Papier"))
btn_p.pack(side=tk.LEFT, padx=5)

btn_k = tk.Button(frame_buttons, text="Kamień ✊", width=10, command=lambda: play("Kamień"))
btn_k.pack(side=tk.LEFT, padx=5)

btn_n = tk.Button(frame_buttons, text="Nożyce ✌️", width=10, command=lambda: play("Nożyce"))
btn_n.pack(side=tk.LEFT, padx=5)

choices_label = tk.Label(root, font=("Arial", 11), pady=10)
choices_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="blue")
result_label.pack(pady=10)


root.mainloop()