from languages import english



loaded ={
    "english" : english.WORDS,
    
}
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
    