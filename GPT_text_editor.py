import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename
from tkinter import messagebox


# ---------------------- Functions ----------------------
def open_file():
    """Open a text file and display its content in the editor."""
    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    try:
        with open(filepath, "r", encoding="utf-8") as input_file:
            text = input_file.read()
            txt_edit.delete(1.0, tk.END)
            txt_edit.insert(tk.END, text)
        window.title(f"Almadrasa Text Editor - {filepath}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open file:\n{e}")


def save_file():
    """Save the content of the text editor to a file."""
    filepath = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    try:
        with open(filepath, "w", encoding="utf-8") as output_file:
            text = txt_edit.get(1.0, tk.END)
            output_file.write(text)
        window.title(f"Almadrasa Text Editor - {filepath}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file:\n{e}")


# ---------------------- GUI Layout ----------------------
window = tk.Tk()
window.title("Almadrasa Text Editor")
window.rowconfigure(0, minsize=600, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

# Text box
txt_edit = tk.Text(window, wrap="word", font=("Arial", 12))
txt_edit.grid(row=0, column=1, sticky="nsew")

# Frame for buttons
frame_buttons = tk.Frame(window, relief=tk.RAISED, bd=2)
frame_buttons.grid(row=0, column=0, sticky="ns")

# Buttons
btn_open = tk.Button(frame_buttons, text="📂 Open", command=open_file)
btn_save = tk.Button(frame_buttons, text="💾 Save", command=save_file)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5, pady=5)

# Start the app
window.mainloop()
