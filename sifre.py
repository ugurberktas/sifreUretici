import random
import string
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import pyperclip
import secrets

def generate_password():
    length = length_var.get()
    use_digits = digits_var.get()
    use_letters = letters_var.get()
    use_specials = specials_var.get()
    
    if length < 6:
        messagebox.showwarning("Uyarı", "Şifre uzunluğu en az 6 olmalıdır!")
        return
    
    if not (use_digits or use_letters or use_specials):
        messagebox.showwarning("Uyarı", "Lütfen en az bir karakter türü seçin!")
        return
    
    characters = ""
    if use_digits:
        characters += string.digits
    if use_letters:
        characters += string.ascii_letters
    if use_specials:
        characters += string.punctuation
    
    password = ''.join(secrets.choice(characters) for _ in range(length))
    password_var.set(password)
    update_password_strength(password)

def copy_to_clipboard():
    pyperclip.copy(password_var.get())
    messagebox.showinfo("Bilgi", "Şifre kopyalandı!")

def update_length_label(value):
    length_label.config(text=f"Uzunluk: {int(float(value))}")

def update_password_strength(password):
    strength = "Zayıf"
    score = 0
    
    if any(c in string.digits for c in password):
        score += 1
    if any(c in string.ascii_lowercase for c in password) and any(c in string.ascii_uppercase for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1
    
    if score == 1:
        strength = "Zayıf"
        progress_bar.config(value=25, style="red.Horizontal.TProgressbar")
    elif score == 2:
        strength = "Orta"
        progress_bar.config(value=50, style="yellow.Horizontal.TProgressbar")
    elif score == 3:
        strength = "İyi"
        progress_bar.config(value=75, style="blue.Horizontal.TProgressbar")
    elif score == 4:
        strength = "Güçlü"
        progress_bar.config(value=100, style="green.Horizontal.TProgressbar")
    
    strength_label.config(text=f"Şifre Gücü: {strength}")

# Arayüzü oluşturma
root = tk.Tk()
root.title("Şifre Oluşturucu")
root.geometry("500x450")
root.resizable(False, False)
root.configure(bg="#333333")  # Koyu gri arka plan

# Değişkenler
length_var = tk.IntVar(value=12)
digits_var = tk.BooleanVar(value=True)
letters_var = tk.BooleanVar(value=True)
specials_var = tk.BooleanVar(value=False)
password_var = tk.StringVar()

# Çerçeve
frame = ttk.Frame(root, padding=20)
frame.pack(expand=True)

# Uzunluk Kaydırıcı
length_label = ttk.Label(frame, text=f"Uzunluk: {length_var.get()}")
length_label.grid(row=0, column=0, sticky="w")
scale = ttk.Scale(frame, from_=6, to=32, orient="horizontal", variable=length_var, command=update_length_label)
scale.grid(row=0, column=1)

# Seçenekler
ttk.Checkbutton(frame, text="Sayılar", variable=digits_var).grid(row=1, column=0, sticky="w")
ttk.Checkbutton(frame, text="Harfler", variable=letters_var).grid(row=2, column=0, sticky="w")
ttk.Checkbutton(frame, text="Özel Karakterler", variable=specials_var).grid(row=3, column=0, sticky="w")

# Butonlar
style = ttk.Style()
style.configure("TButton", font=("Arial", 12, "bold"), padding=8)
style.configure("red.Horizontal.TProgressbar", troughcolor="white", background="red")
style.configure("yellow.Horizontal.TProgressbar", troughcolor="white", background="yellow")
style.configure("blue.Horizontal.TProgressbar", troughcolor="white", background="blue")
style.configure("green.Horizontal.TProgressbar", troughcolor="white", background="green")

generate_btn = ttk.Button(frame, text="Şifre Oluştur", command=generate_password)
generate_btn.grid(row=4, column=0, columnspan=2, pady=10)

entry = ttk.Entry(frame, textvariable=password_var, state="readonly", width=30)
entry.grid(row=5, column=0, columnspan=2)

copy_btn = ttk.Button(frame, text="Kopyala", command=copy_to_clipboard)
copy_btn.grid(row=6, column=0, columnspan=2, pady=10)

# Şifre gücü göstergesi
strength_label = ttk.Label(frame, text="Şifre Gücü: Zayıf")
strength_label.grid(row=7, column=0, columnspan=2, pady=5)

progress_bar = ttk.Progressbar(frame, length=200, mode="determinate", style="red.Horizontal.TProgressbar")
progress_bar.grid(row=8, column=0, columnspan=2, pady=5)

root.mainloop()
