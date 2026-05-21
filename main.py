# to_do_lisgorevler = []

def gorevleri_goster():
    print("-----GÖREV LİSTESİ-----")

    if len(gorevler) == 0:
        print("Henüz görev eklenmedi!")
        return

    for index, gorev in enumerate(gorevler):

        durum = "❌"
        if gorev["tamamlandi"] == True:
            durum = "✅"

        print(
            index,
            "-",
            gorev["isim"],
            "-",
            "Durum:",
            durum
        )


def gorev_ekle(gorev_ismi):
    yeni_gorev = {
        "isim": gorev_ismi,
        "tamamlandi": False
    }

  
    gorevler.append(yeni_gorev)

    return "Görev Eklendi"


def gorev_tamamla(gorev_no):

    
    if gorev_no >= len(gorevler):
        return "Geçersiz Görev Numarası!"

    gorevler[gorev_no]["tamamlandi"] = True

    return "Görev Tamamlandı"


def gorev_sil(gorev_no):

  
    if gorev_no >= len(gorevler):
        return "Geçersiz Görev Numarası"

    silinen_gorev = gorevler.pop(gorev_no)

    return "Görev Silindi!"


while True:
    print("\n**** TODO LİST ****")
    print("1- Görev Listele")
    print("2- Görev Ekle")
    print("3- Görev Tamamla")
    print("4- Görev Sil")
    print("5- Çıkış")

    secim = input("Lütfen yapmak istediğiniz işlemi yazınız: ")

    if secim == "1":
        gorevleri_goster()

    elif secim == "2":
        gorev_ismi = input("Lütfen eklemek istediğiniz görevi yazınız: ")
        sonuc = gorev_ekle(gorev_ismi)
        print(sonuc)

    elif secim == "3":
        gorevleri_goster()

     
        gorev_no = int(input("Tamamlanacak görev numarası: "))

        sonuc = gorev_tamamla(gorev_no)
        print(sonuc)

    elif secim == "4":
        gorevleri_goster()

        gorev_no = int(input("Lütfen silmek istediğiniz görev numarasını yazınız: "))

        sonuc = gorev_sil(gorev_no)
        print(sonuc)

    elif secim == "5":
        print("Program kapatılıyor...")
        break

    else:
        print("Geçersiz Seçim!")t
