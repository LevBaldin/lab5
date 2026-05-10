import re

def sort_key(word):
    alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz"
    return [alphabet.find(char) if char in alphabet else 999 for char in word.lower()]

with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()

print(text)
print("-" * 50)

words = re.findall(r'[A-Za-zА-Яа-яЄєІіЇїҐґ_]+', text)
sorted_words = sorted(words, key=sort_key)

print(sorted_words)