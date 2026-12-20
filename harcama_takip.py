def harcama_ekle(harcamalar):
    ad = input("Harcama adı: ")
    if ad == "":
        print("Harcama adı boş olamaz.")
        return

    tutar_metni = input("Tutar (TL): ")
    if tutar_metni == "":
        print("Tutar boş olamaz.")
        return

    try:
        tutar = float(tutar_metni)
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")
        return

    if tutar <= 0:
        print("Tutar 0'dan büyük olmalıdır.")
    else:
        harcamalar.append([ad, tutar])
        print("Harcama eklendi.")


def harcamalari_listele(harcamalar):
    if len(harcamalar) == 0:
        print("Henüz eklenmiş bir harcama yok.")
    else:
        sira = 1
        for harcama in harcamalar:
            print(sira, "-", harcama[0], ":", harcama[1], "TL")
            sira = sira + 1


def toplam_goster(harcamalar):
    toplam = 0
    for harcama in harcamalar:
        toplam = toplam + harcama[1]
    print("Toplam harcama:", toplam, "TL")


def main():
    harcamalar = []

    while True:
        print("\n--- Harcama Takip ---")
        print("1 - Harcama ekle")
        print("2 - Harcamaları listele")
        print("3 - Toplam harcamayı göster")
        print("4 - Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            harcama_ekle(harcamalar)
        elif secim == "2":
            harcamalari_listele(harcamalar)
        elif secim == "3":
            toplam_goster(harcamalar)
        elif secim == "4":
            print("Programdan çıkılıyor.")
            break
        else:
            print("Geçersiz seçim. Lütfen 1 ile 4 arasında bir sayı girin.")


main()
