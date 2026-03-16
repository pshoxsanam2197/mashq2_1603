# 1. LIST
# 1-s
a = [10, 20, 30, 40]
print(len(a))

# 2-s
a = [5, 8, 12, 7]
print(a)

# 3-s
mevalar = ["olma", "anor", "uzum"]
print(mevalar)

# 4-s
sonlar = [1, 2, 3, 4, 5]
print(sonlar[-1])

# 5-s
a = [11, 22, 33]
print(a[0])

# 2. LIST YARATISH
# 1-s
a = list((1,2,3,4))
print(a)

# 2-s
a = [10, 20, 30]
a.append(40)
print(a)

# 3-s
davlatlar = ["Uzbekistan", "Kazakhstan"]
davlatlar.append("Kyrgyzstan")
print(davlatlar)

# 4-s
a = [7, 8, 9]
b = len(a)
print(b)

# 5-s
a = [1, 2, 3, 4]

for x in a:
    print(x)

#3. List elementlariga murojaat qilish
# 1-s
a = [5, 10, 15, 20]
print(a[1])

# 2-s
a = [4, 6, 8, 10]
print(a[2])

# 3-s
a = [9, 8, 7, 6]
print(a[-1])

# 4-s
a = [1, 2, 3, 4, 5]
print(a[1:3])

# 5-s
a = [100, 200, 300]

a[0] = 500
print(a)

# 4. List metodlari
# 1-s
a = [1, 2, 3]
a. append(4)
print(a)

# 2-s
a = [10, 20, 40]
a.insert(2,30)
print(a)

# 3-s
a = [5, 6, 7, 8]
a.remove(7)
print(a)

# 4-s
a = [11, 22, 33]
a.pop()
print(a)

# 5-s
a = [3, 6, 9, 12]
a.pop(1)
print(a)

# 5. List bilan ishlash
# 1-s
a = [2, 4, 6, 8]
b = len(a)
print(a)
print(b)

2-s
a = [10, 20, 30]

for x in a:
    print(x)

# 3-s
a = [5, 7, 9]

natija = 7 in a
print(natija)

# 4-s
a = [1, 3, 5, 7]

for c in a:
    print(c)

# 5-s
a = [100, 200, 300]

for e in a:
    print(e * 2)

# 6. Tuple
# 1-s
t = (10, 20, 30)
print(t[0])

# 2-s
t = (5, 6, 7, 8)
print(t[-1])

# 3-s
t = (1, 2, 3, 4, 5)
print(len(t))

# 4-s
t = ("olma", "anor", "uzum")
print(t[1])

# 5-s
t = (10, 20, 30, 40)
y_t = t[0:2]
print(y_t)

# 7. Tuple yaratish va ishlatish
# 1-s
t = (3, 6, 9)
print(t)

# 2-s
t = (100, 200, 300)
s = len(t)
print(s)

# 3-s
t = ("A", "B", "C")
print(t[-1])

# 4-s
t = (7, 14, 21)

for element in t:
    print(element)

# 5-s
t = (1, 2, 3, 4)
print(t[1:3])

# 8. Tuple va List farqi
# 1-s
a = [10, 20, 30]

a[1] = 50
print(a)

# 2-s
t = (10, 20, 30)
print(t[1])

# 3-s
a = [1,2,3]
t = (4,5,6)

print(f"List elementi {a}")

# 4-s
a = [7,8,9]
t = (10,11,12)

print(f'Tuple elementi{t}')

# 5-s
a = [3,6,9]
a.append(12)
print(a)

# 9. Dictionary tushunchasi
# 1-s
d = {"ism":"Ali", "yosh":20}
print(d['ism'])

# 2-s
d = {"a":1, "b":2, "c":3}
print(d)

# 3-s
d = {'x':10, 'y':20}
print(d.values())

# 4-s
d = {"name":"Tom", "age":25}
print(d['age'])

# 5-s
d = {"a": 5, "b": 10}
print(d)

# 10. Dictionary yaratish usullari
# 1-s
d = dict(a=1, b=2, c=3)
print(d)

# 2-s
d = {"name": "Ali"}
d["age"] = 25
print(d)

# 3-s
d = {"a":10, "b":20}
d['c'] = 30
print(d)

# 4-s
d = {}
d['name'] = "Aziz"
print(d)

# 5-s
d = {"x":1}
d['y'] = 2
print(d)

# 11. Dictionary metodlari
# 1-s
d = {"a":1,"b":2,"c":3}
d.keys()
print(d)

# 2-s
d = {"x":10,"y":20}
d.values()
print(d)

# 3-s
d = {"a":1,"b":2}
d.items()
print(d)

# 4-s
d = {"name":"Ali","age":20}
print(d)

# 5-s
d = {"a": 5, "b": 6, "c": 7}

for value in d.values():
    print(value)

# 12. Funksiya nima
# 1-s
def salom():
    return "Salom"
salom()

# 2-s
def test():
    return "Python"
test()
test()

# 3-s
def xabar():
    return "Hello"
xabar()

# 4-s
# def info():
#     return "Malumot"
# info()

# 5-s
def chiqar():
    return "Test"
chiqar()

# 13. Funksiya yaratish (def)
# 1-s
def summa(a, b):
    return a + b

summa(5, 7)

# 2-s
def kvadrat(x):
    return x * x

kvadrat(4)

# 3-s
def salom(ism):
    return 'ism'

salom("Guli")

# 4-s
def kopaytir(a,b):
    return a * b

res = kopaytir(2, 5)
print(res)

# 5-s
def minus(a,b):
    return a - b

res = minus(5, 2)
print(res)

# 14. Funksiyaga argument berish
# 1-s
def salom(ism):
    return ("Ali")

res = salom("Ali")
print(res)

# 2-s
def yosh(y):
    return y

res = yosh(20)
print(res)

# 3-s
def summa(a,b):
    return a,b

res = summa(5, 6)
print(res)

# 4-s
def summa(a,b):
    return a,b

res = summa(3, 4)
print(res)

# 5-s
def chiqar(x):
    return x
res = chiqar(10)
print(res)

# 15. Return bilan va returnsiz funksiyalar
# 1-s
def summa(a,b):
    return a+b

res = summa(18, 23)
print(res)

#2-s
def kvadrat(x):
    return x*x

res = kvadrat(5)
print(res)

# 3-s
def salom():
    print("Hello")

salom()

# 4-s
def minus(a,b):
    return a-b

res = minus(23, 6)
print(res)

# 5-s
def kub(x):
    return x**3

res = kub(5)
print(res)
