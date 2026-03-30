import tkinter as tk
from tkinter import scrolledtext
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Chat App")

        self.chat_area = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD)
        self.chat_area.pack(padx=10, pady=10)

        self.input_area = tk.Entry(root, width=50)
        self.input_area.pack(padx=10, pady=10)
        self.input_area.bind("<Return>", self.send_message)

    def send_message(self, event):
        user_input = self.input_area.get()
        if user_input:
            self.display_message(f"You: {user_input}")
            response = self.get_bot_response(user_input)
            self.display_message(f"Bot: {response}")
            self.input_area.delete(0, tk.END)

    def get_bot_response(self, question):
        # Lấy review liên quan
        reviews = retriever.invoke(question)
        # Tạo prompt và gọi model Qwen 3.5
        template = """
You are an expert in answering questions about a pizza restaurant

Here are some relevant reviews: {reviews}

Here is the question to answer: {question}
"""
        prompt = ChatPromptTemplate.from_template(template)
        model = OllamaLLM(model="qwen3.5:latest")
        chain = prompt | model
        result = chain.invoke({"reviews": reviews, "question": question})
        return result

    def display_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message + '\n')
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    chat_app = ChatApp(root)
    root.mainloop()