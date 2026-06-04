
sayi = int(input('Bir sayı giriniz: '))
sayi2 = int(input('İkinci sayıyı girniz: '))
islem = input('Hnagi işlemi yapmak istiyorsunuz "+" "-" "/" "*" :')

if islem == '+':
    print(sayi+sayi2)
elif islem == '-':
    print(sayi-sayi2)
elif islem == '/':
    print(sayi/sayi2)
elif islem == '*':
    print(sayi*sayi2)
else:
    print('Geçersiz işlem')
