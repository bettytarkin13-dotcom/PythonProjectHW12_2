

words = ["HELLO", "WORLD", "PYTHON", "CODE", "DEVELOPER", "AI"]

print(all(word.isupper() for word in words)) #בודקת מילה מילה עם כולם מתאים למה שביקשתי
print(any(len(word)>5 for word in words))#בודקת שלפחות מילה אחת מתאימה למה שביקשתי