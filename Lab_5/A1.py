text = input()

while "(" and ")" in text:
    left = text.find("(")
    right = text.find(")")
    text = text.replace(text[left:right + 1],'')
print(text)