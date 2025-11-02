# 1. Ad soyad
ad = input("Adınızı girin: ")
soyad = input("Soyadınızı girin: ")
print("Tam adınız:", ad, soyad)

print("-" * 40)

# 2. İki sayının toplamı, farkı, çarpımı
a = int(input("1. sayıyı girin: "))
b = int(input("2. sayıyı girin: "))
print("Toplam:", a + b)
print("Fark:", a - b)
print("Çarpım:", a * b)

print("-" * 40)

# 3. Yaş kontrolü
yas = int(input("Yaşınızı girin: "))
print("18'den büyük mü:", yas > 18)

print("-" * 40)

# 4. Dikdörtgen alan ve çevre
kisa = int(input("Kısa kenar: "))
uzun = int(input("Uzun kenar: "))
print("Alan:", kisa * uzun)
print("Çevre:", 2 * (kisa + uzun))

print("-" * 40)

# 5. Pozitif mi?
sayi = int(input("Bir sayı girin: "))
print("Pozitif mi:", sayi > 0)

print("-" * 40)

# 6. Kelimenin ilk 3 ve son 2 harfi
kelime = input("Bir kelime girin: ")
print("İlk 3 harf:", kelime[0:3])
print("Son 2 harf:", kelime[-2:])

print("-" * 40)

# 7. İki sayının ortalaması
x = float(input("1. sayı: "))
y = float(input("2. sayı: "))
print("Ortalama:", (x + y) / 2)

print("-" * 40)

# 8. Her iki sayı çift mi?
s1 = int(input("1. sayı: "))
s2 = int(input("2. sayı: "))
print("Her ikisi de çift mi:", s1 % 2 == 0 and s2 % 2 == 0)

print("-" * 40)

# 9. Metin uzunluğu ve büyük hali
metin = input("Bir metin girin: "))
print("Uzunluk:", len(metin))
print("Büyük harf:", metin.upper())

print("-" * 40)

# 10. Daire alanı
r = float(input("Yarıçap girin: "))
alan = 3.14 * (r ** 2)
print("Daire alanı:", alan)

print("-" * 40)

# 11. Eşit mi? İlk sayı büyük mü?
a = int(input("1. sayı: "))
b = int(input("2. sayı: "))
print("Eşit mi:", a == b)
print("İlk sayı daha büyük mü:", a > b)

print("-" * 40)

# 12. Hem 3'e hem 5'e bölünür mü?
n = int(input("Bir sayı girin: "))
print("Hem 3'e hem 5'e bölünüyor mu:", n % 3 == 0 and n % 5 == 0)
