

sifre = '123456789'
hak = 3
while hak > 0:
   
   sifreSorgu = input('şifrenizi giriniz: ')
   if sifre == sifreSorgu:
      print('Giriş başarılı')
      break
   else :
      hak = hak - 1
      print(f'şifreyi yanlış girdiniz {hak}')
   if hak == 1:
      print('Son hakkınız kaldı')

        
