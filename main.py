#1-misol
def teskari(royxat):
    return royxat[::-1]

r = input("Ro‘yxat elementlarini probel bilan kiriting: ").split()
print("Teskari ro‘yxat:", teskari(r))

#2-misol
def kalkulyator(a, b, amal):
    if amal == '+':
        return a + b
    elif amal == '-':
        return a - b
    elif amal == '*':
        return a * b
    elif amal == '/':
        return a / b if b != 0 else "0 ga bo‘lish mumkin emas"
    else:
        return "Noto‘g‘ri amal!"

a = float(input("1-son: "))
b = float(input("2-son: "))
amal = input("Amal (+, -, *, /): ")
print("Natija:", kalkulyator(a, b, amal))

#3-misol
def sozlar_soni(matn):
    return len(matn.split())

satr = input("Satr kiriting: ")
print("So‘zlar soni:", sozlar_soni(satr))

#4-misol
def juft_ikki_barobar(royxat):
    return [x * 2 for x in royxat if x % 2 == 0]

sonlar = list(map(int, input("Sonlarni probel bilan kiriting: ").split()))
print("Natija:", juft_ikki_barobar(sonlar))

#5-misol
def kalitlar_royxati(lugat):
    return list(lugat.keys())

n = int(input("Lug‘atda nechta element bo‘ladi? "))
lugat = {}
for i in range(n):
    k = input(f"{i+1}-kalit: ")
    v = input(f"{i+1}-qiymat: ")
    lugat[k] = v

print("Kalitlar ro‘yxati:", kalitlar_royxati(lugat))
