import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

class FrictionAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Friction AI")
        self.root.geometry("700x650")
        self.root.minsize(500, 500)

        self.bg_color = "#111827"
        self.panel_color = "#1f2937"
        self.primary_color = "#6366f1"
        self.user_color = "#2563eb"
        self.bot_color = "#374151"
        self.text_color = "#ffffff"
        self.muted_color = "#9ca3af"

        self.root.configure(bg=self.bg_color)

        self.create_header()
        self.create_chat_area()
        self.create_input_area()

        self.add_message(
            "Friction AI",
            "Hello! I am Friction AI. How can I help you today?",
            is_user=False
        )

    def create_header(self):
        header = tk.Frame(
            self.root,
            bg=self.primary_color,
            height=80
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        logo = tk.Label(
            header,
            text="F",
            font=("Arial", 24, "bold"),
            bg="white",
            fg=self.primary_color,
            width=3,
            height=1
        )
        logo.pack(side="left", padx=(20, 10), pady=15)

        title_frame = tk.Frame(header, bg=self.primary_color)
        title_frame.pack(side="left", pady=12)

        title = tk.Label(
            title_frame,
            text="Friction AI",
            font=("Arial", 20, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            title_frame,
            text="Your intelligent chat assistant",
            font=("Arial", 10),
            bg=self.primary_color,
            fg="#ddd6fe"
        )
        subtitle.pack(anchor="w")

        clear_button = tk.Button(
            header,
            text="Clear",
            command=self.clear_chat,
            font=("Arial", 10, "bold"),
            bg="#818cf8",
            fg="white",
            activebackground="#a5b4fc",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6
        )
        clear_button.pack(side="right", padx=20)

    def create_chat_area(self):
        chat_frame = tk.Frame(
            self.root,
            bg=self.bg_color
        )
        chat_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(15, 5)
        )

        self.chat_area = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=("Arial", 12),
            bg=self.panel_color,
            fg=self.text_color,
            insertbackground="white",
            selectbackground=self.primary_color,
            relief="flat",
            padx=15,
            pady=15,
            state="disabled"
        )
        self.chat_area.pack(fill="both", expand=True)

        self.chat_area.tag_configure(
            "user_name",
            foreground="#60a5fa",
            font=("Arial", 11, "bold")
        )

        self.chat_area.tag_configure(
            "bot_name",
            foreground="#a78bfa",
            font=("Arial", 11, "bold")
        )

        self.chat_area.tag_configure(
            "message",
            foreground=self.text_color,
            font=("Arial", 12)
        )

        self.chat_area.tag_configure(
            "time",
            foreground=self.muted_color,
            font=("Arial", 9)
        )

    def create_input_area(self):
        input_frame = tk.Frame(
            self.root,
            bg=self.bg_color
        )
        input_frame.pack(fill="x", padx=15, pady=15)

        self.input_box = tk.Entry(
            input_frame,
            font=("Arial", 13),
            bg="#374151",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.input_box.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=12,
            padx=(0, 10)
        )

        self.input_box.insert(0, "")
        self.input_box.bind("<Return>", self.send_message)

        send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=("Arial", 11, "bold"),
            bg=self.primary_color,
            fg="white",
            activebackground="#818cf8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=22,
            pady=10
        )
        send_button.pack(side="right")

    def add_message(self, sender, message, is_user):
        self.chat_area.configure(state="normal")

        current_time = datetime.now().strftime("%H:%M")

        if is_user:
            self.chat_area.insert(
                tk.END,
                f"\nYou  ",
                "user_name"
            )
        else:
            self.chat_area.insert(
                tk.END,
                f"\n{sender}  ",
                "bot_name"
            )

        self.chat_area.insert(
            tk.END,
            f"{current_time}\n",
            "time"
        )

        self.chat_area.insert(
            tk.END,
            f"{message}\n",
            "message"
        )

        self.chat_area.configure(state="disabled")
        self.chat_area.see(tk.END)

    def send_message(self, event=None):
        user_message = self.input_box.get().strip()

        if not user_message:
            return

        self.add_message(
            "You",
            user_message,
            is_user=True
        )

        self.input_box.delete(0, tk.END)

        self.root.after(
            500,
            lambda: self.show_bot_response(user_message)
        )

    def show_bot_response(self, user_message):
        response = self.generate_response(user_message)

        self.add_message(
            "Friction AI",
            response,
            is_user=False
        )

    def generate_response(self, message):
        text = message.lower()

        if any(word in text for word in ["hello", "hi", "hey"]):
            return (
                "Hello! I am Friction AI. "
                "What would you like to explore?"
            )

        if "your name" in text or "who are you" in text:
            return (
                "My name is Friction AI. "
                "I am a simple Python chatbot assistant."
            )

        if "help" in text:
            return (
                "I can answer basic questions, explain ideas, "
                "help with brainstorming, and respond to messages."
            )

        if "python" in text:
            return (
                "Python is a popular programming language used for "
                "web development, automation, data science, and AI."
            )

        if "time" in text:
            current_time = datetime.now().strftime("%H:%M:%S")
            return f"The current time is {current_time}."

        if "date" in text:
            current_date = datetime.now().strftime("%Y-%m-%d")
            return f"Today's date is {current_date}."

        if "thank" in text:
            return "You're welcome! I am always happy to help."

        if "bye" in text or "goodbye" in text:
            return "Goodbye! Have a great day."

        return (
            f'You said: "{message}"\n\n'
            "I am currently running in demo mode. "
            "You can connect me to an AI API for more intelligent answers."
        )

    def clear_chat(self):
        self.chat_area.configure(state="normal")
        self.chat_area.delete("1.0", tk.END)
        self.chat_area.configure(state="disabled")

        self.add_message(
            "Friction AI",
            "Chat cleared. How can I help you?",
            is_user=False
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = FrictionAI(root)
    root.mainloop()

