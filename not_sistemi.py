try:
        notu=int(input("0-100 arası bir not gir: "))
        if notu < 0 or notu > 100:
         print("gecersiz not !")
        elif notu >= 90:
         print("harf notu: A")
        elif notu >= 80:
         print("harf notu: B")
        elif notu >= 70:
            print("harf notu: C")
        elif notu >= 60:
            print("harf notu: D")
        else:
            print("harf notu: F")
except:
     print("gecerli bir sayi giriniz!")

