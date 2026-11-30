import re

text = input()
count = 0
sentences = re.split(r'(?<=[.?!] )', text)
for i in range(len(sentences)):
    print(sentences[i])
print(f"Предложений в тексте: {len(sentences)}")