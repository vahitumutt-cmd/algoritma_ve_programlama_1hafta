try:
    a=float(input("1.sayı:"))
    b=float(input("2.sayı:"))
    islem = input("islem sec (1=carpma, 2=bolme):")
    if islem == "1":
        print("sonuc: ", a*b)
    elif islem == "2":
        print("sonuc: ", a/b)
    else:
        print ("gecersiz secim!")
        
except:
    print("hatalı giris")
 