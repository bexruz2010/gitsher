text = input("Matn kiriting: ")

eng_kop = ""
max_son = 0

for i in text:
    if i.isalpha() and text.count(i) > max_son:
        max_son = text.count(i)
        eng_kop = i

print(eng_kop)

lst = [1, 2, 3, 2, 4, 5, 1, 6]

takror = []

for i in lst:
    if lst.count(i) > 1 and i not in takror:
        takror.append(i)

print(takror)