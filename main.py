#1
def salom():
    soat = 10

    if soat < 12:
        print("Xayrli tong")
    elif soat < 18:
        print("Xayrli kun")
    else:
        print("Xayrli kech")

#2
def iqtibos():
    import random

    a = random.randint(1, 5)

    if a == 1:
        print("Harakat qil")
    elif a == 2:
        print("Taslim bo‘lma")
    elif a == 3:
        print("Ishon")
    elif a == 4:
        print("Mehnat qil")
    else:
        print("Oldinga yur")

#3
def yoz():
    f = open("salom.txt", "a")
    f.write("Dastur ishga tushdi\n")
    f.close()

#4
def teskari():
    print("nohtyP")
    print("nohtyP")
    print("nohtyP")

#5
def hisob():
    a = 10
    b = 20
    c = 30

    print(a + b + c)
    print(a * b * c)

#6
def sanash():
    print(10)
    print(9)
    print(12)
