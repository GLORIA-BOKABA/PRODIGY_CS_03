import re
import tkinter as tk

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) < 6:
        feedback.append("Too short (min 6 chars).")
    elif len(password) < 10:
        feedback.append("Decent length, but longer is better.")
        score += 1
    else:
        feedback.append("Good length.")
        score += 2

    if re.search(r"[A-Z]", password):
        feedback.append("Has uppercase.")
        score += 1
    else:
        feedback.append("Missing uppercase.")

    if re.search(r"[a-z]", password):
        feedback.append("Has lowercase.")
        score += 1
    else:
        feedback.append("Missing lowercase.")

    if re.search(r"[0-9]", password):
        feedback.append("Has number.")
        score += 1
    else:
        feedback.append("Missing number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        feedback.append("Has special character.")
        score += 1
    else:
        feedback.append("Missing special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


def assess_password():
    pwd = entry.get()
    strength, feedback = check_password_strength(pwd)
    label_result.config(text="Strength: " + strength)

    text_feedback.delete(1.0, tk.END)
    for f in feedback:
        text_feedback.insert(tk.END, f + "\n")


# GUI
root = tk.Tk()
root.title("Password Strength Checker")

tk.Label(root, text="Enter Password:").pack()
entry = tk.Entry(root, width=40, show="*")
entry.pack()

tk.Button(root, text="Check", command=assess_password).pack(pady=5)

label_result = tk.Label(root, text="Strength: ")
label_result.pack()

text_feedback = tk.Text(root, height=8, width=50)
text_feedback.pack()

root.mainloop()
