text = input("Enter a string: ")

rev = ""
for ch in text:
    rev = ch + rev

print("Reversed string:", rev)

cleaned = ""
for ch in text.lower():
    if ch.isalnum():
        cleaned += ch

if cleaned == cleaned[::-1] and cleaned != "":
    print("It is a palindrome")
else:
    print("It is not a palindrome")
