def sayi_al():
    while True:
        try:
            a= int(input("1.sayı: "))
            break
        except ValueError:
            print("lütfen geçerli sayı girin.")
    
    while True:
        try:
            b= int(input("2.sayı: "))
            break
        except ValueError:
            print("lütfen geçerli sayı girin.")
    return a,b