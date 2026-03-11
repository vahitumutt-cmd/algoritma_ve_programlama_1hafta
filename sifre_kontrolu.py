sifre=input("sifre gir: ")
if len(sifre) < 8:
    print ("sifre en az 8 karakter olmali")
elif not any (harf.isdigit() for harf in sifre):
    print("şifre en az 1 sayı olmalı")
else:
    print("sifre gecerli")