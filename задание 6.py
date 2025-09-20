scores = {"Alice": 85, "Bob": 90}
scores ['Charlie']=78
print (scores)
scores ['Bob']=95
print (scores.get ('Dave'), scores.get ('Bob'))
#dave_score = scores.get ("Dave", "не найден")
scores.pop ('Alice')
print (scores, len(scores))
print (list(scores.keys()),list(scores.values()))