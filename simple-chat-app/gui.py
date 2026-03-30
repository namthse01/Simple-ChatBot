from tkinter import Tk, Text, Scrollbar, Entry, Button, END, VERTICAL, RIGHT, Y

class ChatApp:
    def __init__(self, master):
        self.master = master
        master.title("Simple Chat App")

        self.chat_display = Text(master, wrap='word', state='disabled')
        self.chat_display.pack(padx=10, pady=10)

        self.scrollbar = Scrollbar(master, command=self.chat_display.yview, orient=VERTICAL)
        self.scrollbar.pack(side=RIGHT, fill=Y)
        self.chat_display['yscrollcommand'] = self.scrollbar.set

        self.user_input = Entry(master)
        self.user_input.pack(padx=10, pady=10, fill='x')
        self.user_input.bind("<Return>", self.send_message)

        self.send_button = Button(master, text="Send", command=self.send_message)
        self.send_button.pack(pady=5)

    def send_message(self, event=None):
        user_message = self.user_input.get()
        if user_message:
            self.display_message("You: " + user_message)
            self.user_input.delete(0, END)
            # Here you would call the logic from main.py or vector.py to process the message
            # For example: response = process_message(user_message)
            # self.display_message("Bot: " + response)

    def display_message(self, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(END, message + "\n")
        self.chat_display.config(state='disabled')
        self.chat_display.see(END)

if __name__ == "__main__":
    root = Tk()
    chat_app = ChatApp(root)
    root.mainloop()