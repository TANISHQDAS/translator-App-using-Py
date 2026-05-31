from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

languages = {
    "English": "en",
    "Hindi": "hi",
    "Chinese": "zh-CN",
    "Russian": "ru",
    "German": "de"
}

def translate_text():
    text = input_text.get("1.0", END).strip()

    if not text:
        messagebox.showwarning("Warning", "Enter some text")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = Tk()
root.title("Language Translator")
root.geometry("700x500")

Label(root, text="Source Language", font=("Arial", 12)).pack(pady=5)

source_lang = StringVar(value="English")
ttk.Combobox(
    root,
    textvariable=source_lang,
    values=list(languages.keys()),
    state="readonly"
).pack()

Label(root, text="Target Language", font=("Arial", 12)).pack(pady=5)

target_lang = StringVar(value="Hindi")
ttk.Combobox(
    root,
    textvariable=target_lang,
    values=list(languages.keys()),
    state="readonly"
).pack()

Label(root, text="Input Text", font=("Arial", 12)).pack(pady=5)

input_text = Text(root, height=8, width=70)
input_text.pack(pady=5)

Button(
    root,
    text="Translate",
    command=translate_text,
    font=("Arial", 12)
).pack(pady=10)

Label(root, text="Translated Text", font=("Arial", 12)).pack(pady=5)

output_text = Text(root, height=8, width=70)
output_text.pack(pady=5)

root.mainloop()
