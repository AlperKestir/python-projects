

ilkNot = float(input('ilk notunuz: '))
ikinciNot = float(input('ikinci notunuz: '))
sözlüNot = float(input('sözlü notunuz: '))

ortalama = (ilkNot + ikinciNot + sözlüNot) / 3

if (ortalama >= 0 ) and (ortalama < 24):
    print(f'ortalamanız: {ortalama} ve notunuz: 0')
elif (ortalama >= 24 ) and (ortalama < 44):
    print(f'ortalamanız: {ortalama} ve notunuz: 1')
elif (ortalama >= 45 ) and (ortalama < 54):
    print(f'ortalamanız: {ortalama} ve notunuz: 2')
elif (ortalama >= 55 ) and (ortalama < 69):
    print(f'ortalamanız: {ortalama} ve notunuz: 3')
elif (ortalama >= 70 ) and (ortalama < 84):
    print(f'ortalamanız: {ortalama} ve notunuz: 4')
elif (ortalama >= 85 ) and (ortalama <= 100):
    print(f'ortalamanız: {ortalama} ve notunuz: 5')
else:
    print('geçersiz not girdiniz')
  