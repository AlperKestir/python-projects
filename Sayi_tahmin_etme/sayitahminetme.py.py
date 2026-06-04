
import random

rastgeleSayi = random.randint(1,10)
can = int(input('Kaç hak kullanmak istersiniz: '))
hak = can
sayac = 0

while hak > 0:
    hak = hak - 1
    sayac = sayac + 1
    tahmin = int(input('tahmin: '))
    if rastgeleSayi==tahmin:
        print(f'Tebrikler {sayac} hamlede bildiniz. Toplam puanınız:{100-(100/can)*(sayac-1)}')
        break
    elif rastgeleSayi > tahmin:
        print('Yukarı')
    else:
        print('Aşağı')
    if hak == 0 :
        print(f'Hakkınız bitti sayı: {rastgeleSayi} idi.')



    
   
   
















