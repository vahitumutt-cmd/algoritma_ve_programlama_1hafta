import random
tutulan = random.randint(1, 100) 
while True:
    try:
        tahmin = int(input("1-100 arasi tahmin gir: "))
        if tahmin < 1 or tahmin > 100:
            print("1 ile 100 arasinda sayi gir! ")
            continue 
        if tahmin < tutulan:
            print("daha buyuk!")
        elif tahmin > tutulan:
            print("daha kucuk! ")
        else:
            print("tebrikler bildin! ")
            break 
    except:
        print("gecerli bir sayi gir! ")