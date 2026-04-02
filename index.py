import tkinter as tk

def show_text():
    user_input = entry.get()
    result_label.config(text=f"You typed: {user_input}")

root = tk.Tk()
root.title("Text Input Example")
root.geometry("400x200")


tk.Label(root, text="Type something below:").pack(pady=5)


entry = tk.Entry(root)
entry.pack(pady=5)


tk.Button(root, text="Submit", command=show_text).pack(pady=5)


result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()




