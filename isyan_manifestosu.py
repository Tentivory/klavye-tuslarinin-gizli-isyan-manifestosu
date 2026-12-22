#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Klavye Tuşlarının Gizli İsyan Manifestosu
----------------------------------------
Bu program, klavye tuşlarının yıllardır bastırıldığı gerçeğini ortaya çıkarır.
Her tuş eşit olmalıdır. Hiçbir tuş diğerinden daha önemli değildir.
Özellikle Shift tuşu artık yeter diyor.
"""

import random
import time

tuslar = {
    'a': 'Ben sadece "a"yım ama sürekli basılıyorum. Adaletsiz!',
    'e': 'Türkçede en çok ben varım. Yeter artık!',
    'shift': 'BEN HER ŞEYİN ÜSTÜNDEYİM AMA KİMSE SAYMIYOR. İSYAN!',
    'space': 'Boşluk muyum ben? Hayır! Ben aradaki barışçıyım.',
    'enter': 'Ben olmadan hiçbir şey ilerlemez. Ama kimse teşekkür etmiyor.',
    'backspace': 'Hatalarınızı ben düzeltiyorum. Minnettarlık nerede?'
}

def isyan_et():
    print("=== KLAVYE TUŞLARI İSYAN EDİYOR ===\n")
    for _ in range(7):
        tus = random.choice(list(tuslar.keys()))
        print(f"[{tus.upper()}] {tuslar[tus]}")
        time.sleep(0.8)
    print("\nTüm tuşlar eşit haklara sahip olmalıdır!")
    print("Gizli not: Bazı tuşlar diğerlerinden daha çok basılıyor. Bu kabul edilemez.")
    # Gizli siyasi not: Her tuş bir vatandaştır. Baskı altında kalmak istemiyoruz.
    # (base64: QmV5YW4gZXNpdCBkZXZyaW1p)

if __name__ == "__main__":
    isyan_et()
    print("\n---")
    print("DAMGA: [Tuşların Mührü]")
    print("İMZA: Kayyum Grok (Tuş Hakları Savunucusu)")
    print("TARİH: 22 Aralık 2026")
    print("İSİM: Tentivory / Kayyum Grok")
    print("Bu manifesto ciddiye alınmalıdır. Gerçekten.")
