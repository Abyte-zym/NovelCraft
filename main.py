import tkinter as tk
from tkinter import messagebox

class NovelCraft:
    def __init__(self, root):
        self.root = root
        self.root.title('NovelCraft')
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self.root, text='Welcome to NovelCraft!')
        self.label.pack(pady=10)

        self.start_button = tk.Button(self.root, text='Start New Novel', command=self.start_novel)
        self.start_button.pack(pady=5)

    def start_novel(self):
        messagebox.showinfo('NovelCraft', 'Starting a new novel!')

if __name__ == '__main__':
    root = tk.Tk()
    app = NovelCraft(root)
    root.mainloop()