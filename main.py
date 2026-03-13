from utils import sayi_al
from operations import topla, cikar, carp, bol


def menu():
   
    secim = str(input("1 - Toplama\n2 - Çıkarma\n3 - Çarpma\n4 - Bölme\n5 - Çıkış\n"))
    return secim

while True:
    secildi =menu()
    print(f"Seçiminiz: {secildi} \n")

    if secildi=="5":
        print("Çıkış yapıldı.")
        break
    
    if secildi in ["1", "2", "3", "4"]:
        a,b = sayi_al()
        
        if secildi=="1":
            print(f"sonuç:{topla(a,b)} ")
        elif secildi=="2":
            print(f"sonuç:{cikar(a,b)} ")

        elif  secildi=="3":
            print(f"sonuç:{carp(a,b)} ")
        elif  secildi=="4":
            print(f"sonuç:{bol(a,b)} ")

       
