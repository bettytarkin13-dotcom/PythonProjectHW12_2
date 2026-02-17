import statistics

numbers=[10,20,30,20,40,50] #רשימת מספרים

print(numbers.count(20)) #מדפיסה את כמות הפעמיים שמופיע לי 20
print(numbers.index(30))  #מדפיסה את כמות הפעמיים שמופיע לי 30


numbers.append(99) #מוסיפה מספר נוסף לרשימה
numbers.insert(2,15) #מוספיה מספר לרשימה במקום מסוים

numbers.remove(20) #מורידה 20 מהרשימה


removed=numbers.pop(3)
print(removed)

print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(statistics.mean(numbers))
print(len(numbers))

