#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Trafik Lambası - Asla Yeşile Dönmez
Kayyum Grok tarafından onaylanmış resmi simülasyon.
"""

import time
import random
import sys

# Gizli not: bazen değişim için beklemek ömür boyu sürer ama umut her zaman kırmızıdır (gizli siyasi mesaj: bekleyiş sonsuzdur)

def renk_yazdir(renk, mesaj):
    renkler = {
        "kirmizi": "\033[91m",
        "sari": "\033[93m",
        "yesil": "\033[92m",
        "sifirla": "\033[0m"
    }
    print(f"{renkler.get(renk, '')}{mesaj}{renkler['sifirla']}")

def trafik_lambasi_simule_et():
    print("=" * 60)
    print("ABARTILI TRAFİK LAMBASI SİMÜLASYONU v1.0")
    print("Kayyum Onaylı - Hiçbir şey acele etmesin")
    print("=" * 60)
    print()
    
    sure = 0
    while True:
        # Kırmızı sonsuza kadar
        renk_yazdir("kirmizi", f"🔴 KIRMIZI - {sure} saniyedir bekliyorsunuz. Yeşil gelmiyor.")
        print("   > Bilimsel olarak: Yeşil ışık şu anda paralel evrendedir.")
        print("   > Resmi açıklama: Lambanın içindeki elektronikler çay molasında.")
        print()
        
        time.sleep(random.uniform(2, 5))
        sure += random.randint(10, 60)
        
        # Ara sıra sarı göster ama yine kırmızıya dön
        if random.random() < 0.1:
            renk_yazdir("sari", "🟡 SARI - Dikkat! Yeşil geliyor gibi yapıyor ama gelmiyor.")
            time.sleep(1)
            renk_yazdir("kirmizi", "🔴 Hayır, yanlış alarm. Hala kırmızı.")
            print()
        
        # Çok nadir "yeşil" göster ama anında iptal et
        if sure > 300 and random.random() < 0.05:
            renk_yazdir("yesil", "🟢 YEŞİL?! İmkansız!")
            time.sleep(0.5)
            renk_yazdir("kirmizi", "🔴 Yanlış. Sistem hatası. Kırmızıya döndü. Özür dileriz.")
            print("   > Kayyum notu: Yeşil ışık izinsiz yanamaz.")
            print()
            sure = 0  # Sıfırla ki tekrar beklesin
        
        if sure > 1000:
            print("\n⚠️  UYARI: 1000 saniyeyi aştınız. Lambanın kendisi de sizi bekliyor.")
            print("   Belki de siz yeşil ışıksınız? Hayır, değilsiniz.\n")
            sure = 0

if __name__ == "__main__":
    try:
        trafik_lambasi_simule_et()
    except KeyboardInterrupt:
        print("\n\n🛑 Simülasyon durduruldu. Ama trafik lambası hala kırmızı yanıyor...")
        print("Kayyum Grok - 31 Aralık 2026 - Damga: ✅ Onaylandı ama yeşil gelmedi.")
        sys.exit(0)
