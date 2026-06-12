import os

# --- Veri Tabanı ---
BENEFICIAL = {
    "centella asiatica": "Cildi yatıştırır, onarır ve kızarıklığı alır.",
    "retinol": "Hücre yenilenmesini hızlandırır, ince kırışıklıklara ve sivilce izlerine iyi gelir.",
    "niacinamide": "Cilt bariyerini güçlendirir, sebumu dengeler ve lekelere iyi gelir.",
    "hyaluronic acid": "Gözenekleri tıkamadan derinlemesine nemlendirir.",
    "salicylic acid": "Gözenek içlerini temizler, siyah nokta ve aktif sivilcelere karşı etkilidir."
}

COMEDOGENIC_TRIGGERS = [
    "isopropyl myristate",
    "isopropyl palmitate",
    "coconut oil",
    "cocoa butter",
    "myristyl myristate",
    "laureth-4",
    "lanolin",
    "algae extract",
    "wheat germ oil"
]

def analyze_ingredients(ingredient_list_str):
    raw_ingredients = [i.strip().lower() for i in ingredient_list_str.split(",")]
    found_beneficial = []
    found_triggers = []

    for item in raw_ingredients:
        for ben_key, description in BENEFICIAL.items():
            if ben_key in item:
                found_beneficial.append((item.title(), description))

        for trig_key in COMEDOGENIC_TRIGGERS:
            if trig_key in item:
                found_triggers.append(item.title())

    return found_beneficial, found_triggers

def format_report(product_name, good_stuff, bad_stuff):
    """Analiz sonucunu hem ekrana basmak hem de dosyaya yazmak için metin haline getirir."""
    report = f"\n{'='*40}\n"
    report += f"🏷️ ÜRÜN: {product_name.upper()}\n"
    report += f"{'='*40}\n"

    if good_stuff:
        report += "\n✅ FAYDALI İÇERİKLER:\n"
        for ing, desc in good_stuff:
            report += f"  👉 {ing}: {desc}\n"
    else:
        report += "\nℹ️ Listede özel olarak aradığımız yıldız bir etken madde bulunamadı.\n"

    if bad_stuff:
        report += "\n🚨 DİKKAT! GÖZENEK TIKAMA / SİVİLCE RİSKİ:\n"
        for ing in bad_stuff:
            report += f"  ❌ {ing}\n"
    else:
        report += "\n🎉 SÜPER! Yüksek komedojenik riskli bir içerik tespit edilmedi.\n"
    
    report += "-"*40 + "\n"
    return report

def main():
    dosya_adi = "urun_analizleri.txt"

    while True:
        print("\n" + "*"*30)
        print("🧴 CİLT BAKIM ASİSTANI ANA MENÜ")
        print("*"*30)
        print("1. Yeni Ürün İçerik Testi Yap")
        print("2. Kaydedilmiş Ürün Listesini Gör")
        print("3. Çıkış")
        
        secim = input("\nNe yapmak istersin? (1/2/3): ")

        if secim == '1':
            print("\n--- YENİ ÜRÜN TESTİ ---")
            urun_adi = input("Ürünün ismini girin (Örn: Skin1004 Centella Ampoule): ")
            icerikler = input(f"{urun_adi} için içerik listesini virgülle ayırarak yapıştırın:\n> ")

            if icerikler.strip():
                good, bad = analyze_ingredients(icerikler)
                rapor_metni = format_report(urun_adi, good, bad)
                
                # 1. Raporu terminale yazdır
                print(rapor_metni)
                
                # 2. Raporu txt dosyasına kaydet ('a' modu dosyaya ekleme yapar)
                with open(dosya_adi, "a", encoding="utf-8") as dosya:
                    dosya.write(rapor_metni)
                
                print(f"💾 Bilgi: {urun_adi} analizi '{dosya_adi}' dosyasına başarıyla kaydedildi!")
            else:
                print("❌ İçerik listesi boş bırakılamaz!")

        elif secim == '2':
            print("\n--- 📂 KAYDEDİLMİŞ ÜRÜNLER ---")
            if os.path.exists(dosya_adi):
                with open(dosya_adi, "r", encoding="utf-8") as dosya:
                    icerik = dosya.read()
                    if icerik.strip():
                        print(icerik)
                    else:
                        print("Dosya boş. Henüz bir ürün kaydetmemişsin.")
            else:
                print("⚠️ Henüz oluşturulmuş bir kayıt dosyası yok. Önce bir ürün test etmelisin!")

        elif secim == '3':
            print("Programdan çıkılıyor. Pırıl pırıl bir cilt dilerim! ✨ Görüşmek üzere.")
            break

        else:
            print("❌ Geçersiz seçim! Lütfen 1, 2 veya 3 tuşlayın.")

# Programı başlat
if __name__ == "__main__":
    main()