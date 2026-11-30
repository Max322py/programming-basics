import re

text = input()
output = ""

words = re.split(r'\s+', text)
for i in range(len(words)):
    if len(words[i]) < 3:
        pass
    else:
        output += words[i][0]
print(output)