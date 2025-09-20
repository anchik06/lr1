from collections import Counter
text = """    
    Python is a powerful programming language. 
    It is used in data science, web development, automation, and many other fields!
    PYTHON is easy to learn, yet very versatile.
"""
text.strip()
text = text.lower()
text = text.replace("!", ".")
text1 = text.split('.')
t1 = text1[0].strip()
t2 = text1[1].strip()
t3 = text1[2].strip()
wl = t1.split(' ')
cpython = wl.count('python')
print(t1.startswith('python', t1.endswith('python')))
print(len(text), text.count('a'), text.find('data'))
d = t1 + t2 + t3
d1 = '-'.join(t1 + t2 + t3)
print(d1)
print(Counter(d))
text = t1 + t2 + t3
def clean_text(text):
    text = text.replace('.', ' ').replace('.', ' ').replace(',', ' ')
    text = text.strip()
    text = text.lower()
    return text
print(clean_text(text))
