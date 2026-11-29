from languages import english
from languages import igbo_10
from languages import yoruba
from languages import kamwe
from languages import oyana

loaded ={
    "english" : english.WORDS,
    "igbo": igbo_10.WORDS,
    "kamwe":kamwe.WORDS,
    "oyana":oyana.WORDS,
    "yoruba":yoruba.WORDS,
    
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
    