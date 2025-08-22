import tkinter as tk
import requests
from threading import Thread

# API endpoint
api = "http://api.quotable.io/random"

# Function to fetch quote in a separate thread
def get_random_quote():
    def fetch():
        try:
            response = requests.get(api)
            data = response.json()
            
            quote = f'"{data["content"]}"\n— {data["author"]}'
            
            # Category logic
            famous_authors = famous_authors = [
    "Albert Einstein",
    "Mark Twain",
    "Oscar Wilde",
    "Maya Angelou",
    "William Shakespeare",
    "Confucius",
    "Ralph Waldo Emerson",
    "Friedrich Nietzsche",
    "C.S. Lewis",
    "Jane Austen",
    "George Orwell",
    "Leo Tolstoy",
    "Virginia Woolf",
    "Buddha",
    "Socrates",
    "Aristotle",
    "Benjamin Franklin",
    "Dalai Lama",
    "Sun Tzu",
    "J.K. Rowling"
]

            if data["author"] in famous_authors:
                category = "Famous Author"
            else:
                category = "just an Author"
            
            # Update label
            label.config(text=f"{quote}\n\nCategory: {category}")
        except:
            label.config(text="Failed to fetch quote.")
    
    Thread(target=fetch).start()

# Window setup
window = tk.Tk()
window.geometry("900x300")
window.title("Quote Generator")
window.grid_columnconfigure(0, weight=1)
window.configure(bg="green")

# Label to display quote
label = tk.Label(
    window,
    text="Your Quote Will Appear Here",
    bg="green",
    fg="white",
    font=("Arial", 18),
    wraplength=800
)
label.grid(row=0, column=0, sticky="news", padx=20, pady=50)

# Button to generate quote
button = tk.Button(
    window,
    text="Generate",
    command=get_random_quote,
    bg='#f0fc03',
    fg='#030303',
    activebackground='green',
    font=("Arial", 18)
)
button.grid(row=1, column=0, sticky="we", padx=20, pady=10)

# Run the app
if __name__ == "__main__":
    window.mainloop()
