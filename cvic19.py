# 19. cvicenie
# student: Denys Klymiv
# datum: 5.12.2025
import time
import random
p = [5, 3, 8, 6, 2]

#1
def bubble_sort(p):
    b = True
    while b:
        b = False
        for i in range(len(p) - 1):
            if p[i] > p[i + 1]:
                p[i], p[i + 1] = p[i + 1], p[i]
                b = True
print("1. Bubble sort: O(n^2), utriedeny zoznam: O(n)")

#2
for i in range(len(p)):
    bubble_sort(p)
print("2. Opakovane volanie bubble sort: O(n^3)")

#3
def test1(n):
    i, j = 1, 0
    while i < n:
        j += i
        i += 1
    return j

def test2(n):
    i, j = 1, 0
    while i < n:
        j += i
        i += i
    return j
print("test1: O(n)")
print("test2: O(log n)")
#4


# class Odmeraj():
#     def __enter__(self):
#         self.t = time.time()
#     def __exit__(self, *p):
#         print("odmerany cas", round(time.time() - self.t, 6))

# def test1(n):
#     i, j = 1, 0
#     while i < n:
#         j += i
#         i += 1
#     return j

# def test2(n):
#     i, j = 1, 0
#     while i < n:
#         j += i
#         i += i
#     return j

# values = [10000, 20000, 40000, 80000, 160000, 320000, 
#           640000, 1280000, 2560000, 5120000]

# for n in values:
#     print("test1 pre n =", n, "***", end=" ")
#     with Odmeraj():
#         for _ in range(100):
#             test1(n)

#     print("test2 pre n =", n, "***", end=" ")
#     with Odmeraj():
#         for _ in range(10000):
#             test2(n)

#5


class Odmeraj():
    def __enter__(self):
        self.t = time.time()
    def __exit__(self, *p):
        print("odmerany cas", round(time.time() - self.t, 6))

values = [10000, 20000, 30000, 40000, 50000, 60000, 
          70000, 80000, 90000, 100000]

for n in values:
    p = [random.randint(0, n) for _ in range(n)]
    print("sorted() pre n =", n, "***", end=" ")
    with Odmeraj():
        sorted(p)

#6 
def sort1(zoz):
    for i in range(1, len(zoz)):
        t, j = zoz[i], i - 1
        while j >= 0 and zoz[j] > t:
            zoz[j + 1] = zoz[j]
            j -= 1
        zoz[j + 1] = t

def najdi(limit):
    n = 1000
    posledne_ok = 0
    while True:
        zoz = [random.randint(0, n) for _ in range(n)]
        t = time.time()
        sort1(zoz)
        trvanie = time.time() - t
        if trvanie > limit:
            return posledne_ok, trvanie
        posledne_ok = n
        n = int(n * 1.3)

print("Hľadám n pre 1 sekundu...")
n1, _ = najdi(1)
print("max n pre 1 sekundu =", n1)

print("Hľadám n pre 2 sekundy...")
n2, _ = najdi(2)
print("max n pre 2 sekundy =", n2)

print("Hľadám n pre 3 sekundy...")
n3, _ = najdi(3)
print("max n pre 3 sekundy =", n3)

#7
def sort2(zoz):
    for i in range(1, len(zoz)):
        t = zoz[i]
        j = i - 1
        while j >= 0 and zoz[j] > t:
            j -= 1
        del zoz[i]
        zoz.insert(j + 1, t)

def najdi(limit):
    n = 1000
    posledne_ok = 0
    while True:
        zoz = [random.randint(0, n) for _ in range(n)]
        t = time.time()
        sort2(zoz)
        trvanie = time.time() - t
        if trvanie > limit:
            return posledne_ok
        posledne_ok = n
        n = int(n * 1.3)

print("max n pre 1 sekundu =", najdi(1))
print("max n pre 2 sekundy =", najdi(2))
print("max n pre 3 sekundy =", najdi(3))

#8
def test3(p):
    i = 1
    while i < len(p):
        sorted(p)
        i += i
    return p

def test4(p):
    i, n = 1, len(p)
    while i < n:
        if 2 * i >= n:
            sorted(p)
        i += i
    return p

def meraj(f, p):
    t = time.time()
    f(p)
    return round(time.time() - t, 6)

values = [10000, 20000, 40000, 80000, 160000]

for n in values:
    p = [random.randint(0, n) for _ in range(n)]
    print("n =", n)
    print("test3:", meraj(test3, p.copy()))
    print("test4:", meraj(test4, p.copy()))
    print()


#9
def f1(n):
    i, j = 1, 1
    s = 0
    while i < n:
        s += i * j
        i = 10 * i
        j = (j + 1) % 10
    return s

def f2(n):
    if n <= 1:
        return 1
    return f2(n // 2) + f2(n // 2)

def f3(n):
    if n <= 1:
        return 1
    return 2 * f3(n // 2)

def f4(n):
    f = 1
    while 2 * f <= n:
        f *= 2
    return f

def rozklad(n):
    i = 2
    while n > 1:
        if n % i == 0:
            n //= i
        else:
            i += 1

print("1. O(log n)")
print("2. O(n)")
print("3. O(log n)")
print("4. O(log n)")
print("5. O(n)")
