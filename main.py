import tkinter as tk
from tkinter import messagebox


def vigenere_cipher(text, key, mode='encrypt'):
    """Шифр Виженера для шифрования и расшифрования"""
    result = ""
    key = key.upper()
    key_length = len(key)

    for i, char in enumerate(text):
        if char.isalpha():
            # Определяем сдвиг для текущей буквы ключа
            key_char = key[i % key_length]
            shift = ord(key_char) - ord('A')

            if mode == 'decrypt':
                shift = -shift

            # Шифруем/расшифровываем букву
            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

            result += new_char
        else:
            # Не буквы оставляем без изменений
            result += char

    return result


def encrypt():
    """Функция шифрования"""
    text = text_entry.get()
    key = key_entry.get()

    if not text or not key:
        messagebox.showwarning("Внимание", "Введите текст и ключ!")
        return

    if not key.isalpha():
        messagebox.showwarning("Внимание", "Ключ должен содержать только буквы!")
        return

    result = vigenere_cipher(text, key, 'encrypt')
    result_label.config(text=f"Зашифрованный текст:\n{result}")


def decrypt():
    """Функция расшифрования"""
    text = text_entry.get()
    key = key_entry.get()

    if not text or not key:
        messagebox.showwarning("Внимание", "Введите текст и ключ!")
        return

    if not key.isalpha():
        messagebox.showwarning("Внимание", "Ключ должен содержать только буквы!")
        return

    result = vigenere_cipher(text, key, 'decrypt')
    result_label.config(text=f"Расшифрованный текст:\n{result}")


def clear():
    """Очистка всех полей"""
    text_entry.delete(0, tk.END)
    key_entry.delete(0, tk.END)
    result_label.config(text="")


# Создание главного окна
root = tk.Tk()
root.title("Шифр Виженера")
root.geometry("500x400")

# Заголовок
title_label = tk.Label(root, text="Шифр Виженера", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Поле для ввода текста
text_frame = tk.Frame(root)
text_frame.pack(pady=5)
tk.Label(text_frame, text="Текст:").pack(side=tk.LEFT)
text_entry = tk.Entry(text_frame, width=40)
text_entry.pack(side=tk.LEFT, padx=5)

# Поле для ввода ключа
key_frame = tk.Frame(root)
key_frame.pack(pady=5)
tk.Label(key_frame, text="Ключ:").pack(side=tk.LEFT)
key_entry = tk.Entry(key_frame, width=40)
key_entry.pack(side=tk.LEFT, padx=5)

# Кнопки
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

encrypt_btn = tk.Button(button_frame, text="Зашифровать", command=encrypt,
                        bg="lightgreen", width=15)
encrypt_btn.pack(side=tk.LEFT, padx=5)

decrypt_btn = tk.Button(button_frame, text="Расшифровать", command=decrypt,
                        bg="lightblue", width=15)
decrypt_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(button_frame, text="Очистить", command=clear,
                      bg="lightcoral", width=15)
clear_btn.pack(side=tk.LEFT, padx=5)

# Поле для вывода результата
result_label = tk.Label(root, text="", font=("Arial", 10), fg="blue",
                        wraplength=450, justify=tk.LEFT)
result_label.pack(pady=20)

# Запуск главного цикла
root.mainloop()