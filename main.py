from tkinter import Entry, Label, Tk, Button, StringVar, OptionMenu
from languages import english, Igbo_10, kamwe, oyana, Yoruba
loaded = {
    "english": english.WORDS,
    "igbo": Igbo_10.WORDS,
    "kamwe": kamwe.WORDS,
    "oyana": oyana.WORDS,
    "yoruba": Yoruba.WORDS,
}
# For each language, make a forward and a reverse lookup, all lowercase
lookup = {}
for lang, words in loaded.items():
    forward = {k.strip().lower(): v for k, v in words.items()}
    reverse = {v.strip().lower(): k for k, v in words.items()}
    lookup[lang] = (forward, reverse)
def translate(lang, word):
    word = word.strip().lower()
    forward, reverse = lookup[lang]
    if word in forward:
        return forward[word]
    if word in reverse:
        return reverse[word]
    return "Not added yet"
def run_terminal():
    while True:
        print("\nlanguages:", ", ".join(loaded))
        lang = input("Choose a language (or type stop): ").lower()
        if lang == "stop":
            break
        if lang not in loaded:
            print("language not found")
            continue
        word = input("Enter a word: ")
        print(translate(lang, word))
def run_gui():
    window = Tk()
    window.title("language")
    window.geometry("500x250")
    selected = StringVar(value="english")
    result = StringVar()
    def search_word():
        result.set(translate(selected.get(), entry.get()))
    OptionMenu(window, selected, *loaded.keys()).pack(pady=10)
    entry = Entry(window)
    entry.pack(pady=10)
    Label(window, textvariable=result).pack(pady=10)
    Button(window, text="Translate", command=search_word).pack(pady=10)
    window.mainloop()
choice = input("Type 1 for terminal or 2 for window: ")
if choice == "1":
    run_terminal()
else:
    run_gui()