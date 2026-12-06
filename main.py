
from tkinter import Entry, Label ,Tk , Button, StringVar,OptionMenu
from languages import english, oyana ,Igbo_10, kamwe,Yoruba
loaded ={
    "english" : english.WORDS,
    "igbo": Igbo_10.WORDS,
    "kamwe":kamwe.WORDS,
    "oyana":oyana.WORDS,
    "yoruba":Yoruba.WORDS,
    
}

def run_terminal():
 while True:
    print("\nlanguages :","," .join(loaded))
    lang =input("choose a language(or type stop):").lower()
    
    if lang == "stop":
        break
    if lang not in loaded:
        print("language not found")
        continue
    word = input ("Enter a word:").lower()
    print(loaded[lang].get(word,"Not added yet"))
    
def run_gui(): 
    window= Tk()
    window.title("language")
    window.geometry("500x250")
    
    
    selected = StringVar(value="english")
    result = StringVar()
    
    def search_word():
     word = entry.get().strip().lower()
     result.set(loaded[selected.get()].get(word,"Not added yet"))
     
    OptionMenu(window, selected, *loaded.keys()).pack(pady=10)
    entry = Entry(window)
    entry.pack(pady=10)
    Label(window, textvariable=result).pack(pady=10)
    Button(window, text="Translate", command=search_word).pack(pady=10)
    window.mainloop()


choice = input("Type 1 for for terminal or 2 window: ")
if choice == "1":
    run_terminal()
else:
    run_gui()