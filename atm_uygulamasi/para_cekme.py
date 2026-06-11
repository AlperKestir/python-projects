
alperHesap = {
    'ad' : 'Alper Kestir',
    'hesapNo' : '123156489',
    'bakiye' : 3000,
    'ekhesap' : 2000
}
gulsenHesap = {
    'ad' : 'Gülşen Açar',
    'hesapNo' : '549845356',
    'bakiye' : 2000,
    'ekhesap' : 1000
}

def paraCek(hesap , miktar):
    print(f'Merhaba {hesap['ad']}')

    if hesap['bakiye'] >= miktar:
        hesap['bakiye'] = hesap['bakiye'] - miktar
        print('Paranızı alabilirsiniz.')
        bakiyeSorgu(hesap)
    else :
        toplam = hesap['bakiye'] + hesap ['ekhesap']
        if toplam >= miktar :
            ekHesapKullanilsinMi = input('Ek hesap kullnılsın mı (e/h)')
            if ekHesapKullanilsinMi == 'e':
                ekhesapKullanilacakMiktar = miktar - hesap['bakiye']
                hesap['bakiye'] = 0
                hesap['ekhesap'] = hesap['ekhesap'] - ekhesapKullanilacakMiktar
                print('Paranızı alabilirsiniz.')
                bakiyeSorgu(hesap)
            else:
                print(f'{hesap['hesapNo']} nolu hesap bakiyenizde {hesap['bakiye']} bulunmaktadır. Güncel ek hesap durumunuz {hesap['ekhesap']}')
        else:
            print('Bakiye yetersiz')
            bakiyeSorgu(hesap)

def bakiyeSorgu(hesap):
     print(f'{hesap['hesapNo']} nolu hesabınızda {hesap['bakiye']} bulunmaktadır. Ek hesap durumunuz {hesap['ekhesap']}dır')
        

paraCek(alperHesap , 3000)
print('***************************')
paraCek(alperHesap , 2000)


















