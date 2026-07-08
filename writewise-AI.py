import tkinter as tk
from tkinter import messagebox
import re

# -------------------------------
# Grammar Checking Function
# -------------------------------
def check_text():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    suggestions = []

    # Double spaces
    if "  " in text:
        suggestions.append("• Remove extra spaces.")

    # Sentence starts with capital
    sentences = re.split(r'[.!?]+', text)
    for s in sentences:
        s = s.strip()
        if s and not s[0].isupper():
            suggestions.append(f"• Sentence should start with a capital letter: '{s}'")

    # Ends with punctuation
    if text[-1] not in ".!?":
        suggestions.append("• Add a full stop (.) at the end.")

    # Common spelling corrections
    corrections = {
        "teh": "the",
        "recieve": "receive",
        "adress": "address",
        "writting": "writing",
        "langauge": "language",
        "pyhton": "python"
    }

    corrected = text
    for wrong, right in corrections.items():
        corrected = re.sub(r"\b" + wrong + r"\b", right, corrected, flags=re.IGNORECASE)

    output_text.delete("1.0", tk.END)

    if suggestions:
        output_text.insert(tk.END, "Grammar Suggestions:\n\n")
        for item in suggestions:
            output_text.insert(tk.END, item + "\n")
    else:
        output_text.insert(tk.END, "No grammar mistakes found.\n")

    output_text.insert(tk.END, "\nCorrected Text:\n\n")
    output_text.insert(tk.END, corrected)


# -------------------------------
# Style Improvement
# -------------------------------
def improve_style():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    improved = text.replace("very", "extremely")
    improved = improved.replace("good", "excellent")
    improved = improved.replace("bad", "poor")
    improved = improved.replace("nice", "pleasant")

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, "Improved Style:\n\n")
    output_text.insert(tk.END, improved)


# -------------------------------
# Word Count
# -------------------------------
def word_count():
    text = input_text.get("1.0", tk.END)

    words = len(text.split())
    chars = len(text) - 1

    messagebox.showinfo(
        "Statistics",
        f"Words : {words}\nCharacters : {chars}"
    )


# -------------------------------
# Clear Text
# -------------------------------
def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


# -------------------------------
# GUI
# -------------------------------
root = tk.Tk()
root.title("WriteWise AI - Smart Grammar & Style Checker")
root.geometry("800x600")
root.configure(bg="#EAF6FF")

title = tk.Label(
    root,
    text="WriteWise AI - Smart Grammar & Style Checker",
    font=("Arial", 18, "bold"),
    bg="#EAF6FF",
    fg="blue"
)
title.pack(pady=10)

tk.Label(root, text="Enter Your Text:", font=("Arial", 12, "bold"), bg="#EAF6FF").pack()

input_text = tk.Text(root, height=10, width=90)
input_text.pack(pady=5)

button_frame = tk.Frame(root, bg="#EAF6FF")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Check Grammar", command=check_text, bg="lightgreen", width=18).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Improve Style", command=improve_style, bg="lightblue", width=18).grid(row=0, column=1, padx=5)

tk.Button(button_frame, text="Word Count", command=word_count, bg="orange", width=18).grid(row=0, column=2, padx=5)

tk.Button(button_frame, text="Clear", command=clear_text, bg="red", fg="white", width=18).grid(row=0, column=3, padx=5)

tk.Label(root, text="Output:", font=("Arial", 12, "bold"), bg="#EAF6FF").pack()

output_text = tk.Text(root, height=12, width=90)
output_text.pack(pady=5)

root.mainloop()
