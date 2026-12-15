def selamla(isim):
    return f"Merhaba, {isim}!"

def indirim_hesapla(fiyat, oran):
    return fiyat-(fiyat*oran/100)

if __name__ == "__main__":
    print(selamla("Hasmolam"))
    print(indirim_hesapla(100,40))
    