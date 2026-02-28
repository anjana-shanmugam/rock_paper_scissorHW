from tkinter import*
import random

root=Tk()
root.geometry("400x400")
root.title("Rock, Paper, Scissor game")

lbl = Label(root, text="Choose Rock, Paper, or Scissor.", font=("Arial", 12))
lbl.pack(pady=20)

selected_choice = None

def select_choice(choice):
    global selected_choice
    selected_choice=choice
    print(selected_choice)

    for btn in buttons.values():
        btn.config(bg="pink")

    buttons[choice].config(bg="blue")
    print(selected_choice)


rock_btn=Button(root,text="Rock",bg="pink",fg="black",command=lambda: select_choice("Rock"))
paper_btn=Button(root,text="Paper",bg="pink",fg="black",command=lambda: select_choice("Paper"))
scissor_btn=Button(root,text="Scissor",bg="pink",fg="black",command=lambda: select_choice("Scissor"))

rock_btn.pack(pady=10)
paper_btn.pack(pady=10)
scissor_btn.pack(pady=10)

buttons = {
    "Rock": rock_btn,
    "Paper": paper_btn,
    "Scissor": scissor_btn
}

def playgame():
    global selected_choice
    if selected_choice is None:
        print("please pick rock, paper, or scissor first.")
        return
    computer_choice=random.choice(["Rock","Paper","Scissor"])
    print(f"Player chose: {selected_choice}")
    print(f"Computer chose: {computer_choice}")

    if selected_choice == computer_choice:
        print("it is a tie.")
    elif (selected_choice == "Rock" and computer_choice == "Scissor") or \
         (selected_choice == "Paper" and computer_choice == "Rock") or \
         (selected_choice == "Scissor" and computer_choice == "Paper"):
        print("You win!")
    else:
        print("computer wins!")

done_btn = Button(root, text="Done", bg="light blue", fg="black", command=playgame)
done_btn.pack(pady=20)

root.mainloop()