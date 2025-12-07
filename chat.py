from tkinter import*


def send_message():
    msg = entry.get()
    if msg.strip() == "":
        return

    chat_box.insert(END, "You: " + msg + "\n")
    entry.delete(0, END)


root = Tk()
root.title(" Chat ")
root.geometry("300x400")

chat_box =Text(root, width=40, height=20)
chat_box.pack(pady=10)


entry = Entry(root, width=25)
entry.pack(side="left", padx=5, pady=5)


sendbutton = Button(root, text="Send", command=send_message)
sendbutton.pack(side="right", padx=5, pady=5)

root.mainloop()
