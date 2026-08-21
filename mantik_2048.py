def _satiri_sola_kaydir(satir):
    """Tek bir satiri (4 elemanli liste) SOLA dogru kaydirir ve birlestirir.
    Donen deger: (yeni_satir, bu_satirdan_kazanilan_puan)"""
    # 1) once bosluklari (0) at, sadece dolu sayilari sirali birak
    sayilar = [s for s in satir if s != 0]

    # 2) soldan baslayarak bitisik ayni sayilari birlestir
    birlesmis = []
    puan = 0
    i = 0
    while i < len(sayilar):
        if i + 1 < len(sayilar) and sayilar[i] == sayilar[i + 1]:
            yeni_deger = sayilar[i] * 2
            birlesmis.append(yeni_deger)
            puan += yeni_deger  # gercek 2048'de puan, olusan yeni tasin degeri kadar artar
            i += 2  # iki tasi birden tukettik, bir sonrakini bu ikiliyle tekrar birlestirme
        else:
            birlesmis.append(sayilar[i])
            i += 1

    # 3) sondaki eksik yerleri tekrar 0 ile doldur (4 elemanli kalsin diye)
    while len(birlesmis) < 4:
        birlesmis.append(0)

    return birlesmis, puan


def _transpoze(tahta):
    """Satirlari sutun yapar, sutunlari satir yapar (matris devrigi)."""
    return [list(sutun) for sutun in zip(*tahta)]


def hamle_yap(tahta, yon):
    """
    tahta: 4x4 liste (satir listelerinden olusan liste)
    yon: "sol", "sag", "yukari", "asagi"
    Donen deger: (yeni_tahta, degisti_mi, kazanilan_puan)
    """
    # Her yonu, tahtayi dondurup/cevirip SOLA kaydirma islemine indirgiyoruz.
    # Boylece tek bir cekirdek fonksiyon (_satiri_sola_kaydir) 4 yonu da hallediyor.
    #   sol    -> oldugu gibi kaydir
    #   sag    -> satirlari ters cevir, sola kaydir, tekrar ters cevir
    #   yukari -> transpoze et (sutunlar satir olsun), sola kaydir, tekrar transpoze et
    #   asagi  -> transpoze et, satirlari ters cevir, sola kaydir, ters cevir, tekrar transpoze et

    if yon == "sol":
        calisma_tahtasi = [satir[:] for satir in tahta]
    elif yon == "sag":
        calisma_tahtasi = [satir[::-1] for satir in tahta]
    elif yon == "yukari":
        calisma_tahtasi = _transpoze(tahta)
    elif yon == "asagi":
        calisma_tahtasi = [satir[::-1] for satir in _transpoze(tahta)]
    else:
        raise ValueError("Gecersiz yon: " + str(yon))

    yeni_satirlar = []
    toplam_puan = 0
    for satir in calisma_tahtasi:
        yeni_satir, satir_puani = _satiri_sola_kaydir(satir)
        yeni_satirlar.append(yeni_satir)
        toplam_puan += satir_puani

    # simdi islemi tersine cevirip orijinal yone geri donduruyoruz
    if yon == "sol":
        yeni_tahta = yeni_satirlar
    elif yon == "sag":
        yeni_tahta = [satir[::-1] for satir in yeni_satirlar]
    elif yon == "yukari":
        yeni_tahta = _transpoze(yeni_satirlar)
    elif yon == "asagi":
        yeni_tahta = _transpoze([satir[::-1] for satir in yeni_satirlar])

    degisti_mi = (yeni_tahta != tahta)
    return yeni_tahta, degisti_mi, toplam_puan


if __name__ == "__main__":
    test_tahta = [
        [2, 2, 0, 4],
        [0, 0, 2, 2],
        [4, 0, 0, 4],
        [0, 0, 0, 0],
    ]

    for yon in ["sol", "sag", "yukari", "asagi"]:
        yeni_tahta, degisti_mi, puan = hamle_yap(test_tahta, yon)
        print(f"\nYon: {yon} | Degisti: {degisti_mi} | Kazanilan puan: {puan}")
        for satir in yeni_tahta:
            print(satir)