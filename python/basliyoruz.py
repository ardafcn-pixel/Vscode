import sys

"""
olumsuzlar = ['değilim', 'hayır', 'degilim','yok', 'no']

print("mustafa aksoy beyler teşrif etmişler")

girdi = input("siz mustafa aksoy değil misiniz? ").strip().lower()

if girdi in olumsuzlar:
    isim = input("bana adınızı bahşeder misiniz? ")
    print(f"hoşgeldiniz {isim} bey ")

else:
    print("baba sen kimsin am")

# ************************************************************************** #

while True:
    try:
        n = int(input("İşiniz ney: "))
        if 1 <= n <= 8:
            break
    except ValueError:
        pass

for i in range(1, n+1):
    bosluk = " " * (n - i)
    kare = "#" * i
    print(f"{bosluk}{kare}  {kare}")

# ************************************************************************** #

while True:
    try:
        dolar = float(input("Kaç doların var "))
        if dolar>=0:
            break
    except ValueError:
        pass

cent = round(dolar * 100)

sayac25 = 0
sayac10 = 0
sayac5 = 0
sayac1 = 1

while (cent >= 25):
    cent = cent - 25
    sayac25 += 1

print(f"25 liklerden {sayac25} tane")

while (cent >= 10):
    cent = cent - 10
    sayac10 += 1

print(f"10 luklardan {sayac10} tane")

while (cent >= 5):
    cent = cent - 5
    sayac5 += 1

print(f"5 liklerden {sayac5} tane")

while (cent > 1):
    cent = cent - 1
    sayac1 += 1

print(f"1 liklerden {sayac1} tane")

# ************************************************************* #

cumle=input("Hangi cümleyi giriceksiniz? ")

harfler=0
cumleler=0

kelimeler=len(cumle.split())

for karakter in cumle:
    if karakter.isalpha():
        harfler += 1
    elif karakter in {'.', '!', '?'}:
        cumleler += 1

print(f"harf sayısı: {harfler}")

print(f"kelime sayısı: {kelimeler}")

print(f"cümle sayısı: {cumleler}")

l = harfler / kelimeler * 100 
s = cumleler / kelimeler * 100 
indeks = round(0.0588 * l - 0.296 * s - 15.8)

if indeks >= 16:
    print("Grade 16 or Higher")
elif indeks < 1:
    print("Grade 1 or Lower")
else:
    print(f"Grade {indeks}")

    
notlar = [45,80,62,95,30,74]

sayi = 0

for x in notlar:
    if x >= 50:
        print(f"{x}")
        sayi += 1

print(f"{sayi} kişi geçti")


ogrenciler = {
    "arda": {"vize1": "56", "vize2": "80", "final": "100"},
    "tarik": {"vize1": "80", "vize2": "12", "final": "100"},
    "alper": {"vize1": "70", "vize2": "60", "final": "67"},
    "ahmet": {"vize1": "44", "vize2": "9", "final": "31"},
    "yakup": {"vize1": "12", "vize2": "90", "final": "69"}}


kullanici = input("Hangi Öğrencinin ortalamasını öğrenmek istersiniz? ").strip().lower()


if kullanici in ogrenciler:    
    toplam = int(ogrenciler[kullanici]["vize1"]) * 0.3 + int(ogrenciler[kullanici]["vize2"]) * 0.3 + int(ogrenciler[kullanici]["final"]) * 0.4 
    print(f"{toplam}")
else:
    print("kim?")

with open("metindna.txt") as dosya:
    yazilar = dosya.read()
    uzunluk = len(yazilar)
    print(f"{yazilar}, {uzunluk}")

with open("notlar.csv") as dosya:
    sozluk = DictReader(dosya)
    for satir in sozluk:
        print(f"{satir['isim']}, vize 1: {satir['vize1']}, vize 2: {satir['vize2']}, final: {satir['final']}")

"""

if len(sys.argv) != 2:
    sys.exit(1)
else: 
    with open(sys.argv[1]) as dosya:
        sozluk = dosya.read()
        print(f"{sozluk}")