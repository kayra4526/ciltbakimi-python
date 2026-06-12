# 🧴 Cilt Bakım Asistanı (Skincare Ingredient Analyzer)

Bu proje, kopyalayıp yapıştırdığınız kozmetik içerik listelerini (INCI) analiz eden, gözenek tıkayan (komedojenik) maddeleri yakalayan ve cilde faydalı "yıldız" içerikleri öven terminal tabanlı bir Python asistanıdır. Ayrıca test ettiğiniz tüm ürünleri bir `.txt` dosyasına kaydederek kendi cilt bakım veri tabanınızı oluşturmanızı sağlar! ✨

## 🚀 Özellikler

*   **Yıldız İçerik Tespiti:** Niacinamide, Hyaluronic Acid, Centella gibi faydalı içerikleri bulur ve ne işe yaradıklarını açıklar.
*   **Komedojenik (Gözenek Tıkayan) Uyarıları:** Sivilceye meyilli ciltler için risk taşıyan maddeleri (Isopropyl Myristate, Coconut Oil vb.) anında kırmızı bayrakla işaretler.
*   **Etkileşimli Ana Menü:** Yeni ürün ekleme, kaydedilmiş geçmiş analizleri okuma ve güvenli çıkış yapma seçenekleri.
*   **Kalıcı Kayıt:** Yaptığınız tüm testleri otomatik olarak `urun_analizleri.txt` dosyasına düzenli bir formatta kaydeder.

💡 Kendine Göre Özelleştir!
Kendi cildinin sevmediği veya çok sevdiği özel içerikler mi var? Kodun içindeki veri tabanını genişletmek çok kolay. BENEFICIAL (Faydalılar) veya COMEDOGENIC_TRIGGERS (Gözenek Tıkayıcılar) kısımlarına istediğin maddeyi ekleyebilirsin.

## 🛠️ Kurulum ve Kullanım

Bu proje herhangi bir dış kütüphaneye (library) ihtiyaç duymaz, tamamen saf (built-in) Python ile yazılmıştır.

1. Projeyi bilgisayarınıza indirin (clone).
2. Terminali (veya komut satırını) açın.
3. Kodun bulunduğu dizine gidin ve şu komutu çalıştırın:
```bash
   python main.py
