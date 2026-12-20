# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 1 | Question: 1.2
import re

text = input('Enter paragraph: ')
words = re.findall(r'\b\w+\b', text)
print('Words:', len(words))
print('Sentences:', len([s for s in re.split(r'[.!?]+', text) if s.strip()]))
print('Uppercase:', sum(c.isupper() for c in text))
print('Lowercase:', sum(c.islower() for c in text))
print('Digits:', sum(c.isdigit() for c in text))
print('Spaces:', text.count(' '))
print('Special symbols:', sum(not c.isalnum() and not c.isspace() for c in text))
print('Palindrome words:', [w for w in words if w.lower() == w.lower()[::-1]])
print('Reversed words:', ' '.join(w[::-1] for w in words))
print('Masked preview:', text[:2] + '*' * max(0, len(text)-2))
p = input('Enter password: ')
rules = [len(p) >= 10, any(c.isupper() for c in p) and any(c.islower() for c in p), any(c.isdigit() for c in p), any(not c.isalnum() and not c.isspace() for c in p), not any(c.isspace() for c in p)]
print('Password strength:', sum(rules), '/ 5')
