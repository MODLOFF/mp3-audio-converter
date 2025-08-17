# MP3 Audio Converter 🎵

Python ile geliştirilmiş, FFmpeg tabanlı interaktif MP3 dönüştürücü programı. MP3 dosyalarınızı istediğiniz bitrate ve sample rate değerlerine kolayca dönüştürün.

## ✨ Özellikler

- **İnteraktif Menü Sistemi**: Kullanıcı dostu menü ile kolay navigasyon
- **Esnek Bitrate Seçenekleri**: 64, 96, 128, 160, 192, 256, 320 kbps
- **Sample Rate Seçenekleri**: 22050, 44100, 48000 Hz
- **Çıktı Klasörü Seçimi**: 
  - Orijinal dosyaların üzerine yazma
  - Farklı klasöre kaydetme (orijinal dosyalar korunur)
- **Dosya Bilgi Görüntüleme**: Mevcut MP3 dosyalarının teknik bilgilerini görüntüleme
- **Toplu Dönüştürme**: Klasördeki tüm MP3 dosyalarını tek seferde işleme
- **Hata Kontrolü**: Kapsamlı hata yönetimi ve kullanıcı bildirimleri

## 🛠️ Gereksinimler

- Python 3.6+
- FFmpeg (sistem PATH'inde olmalı)

### FFmpeg Kurulumu

**Windows:**
1. [FFmpeg resmi sitesinden](https://ffmpeg.org/download.html) indirin
2. Dosyaları bir klasöre çıkarın (örn: `C:\ffmpeg`)
3. Sistem PATH'ine ekleyin

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

## 🚀 Kurulum

1. Repoyu klonlayın:
```bash
git clone https://github.com/MODLOFF/mp3-audio-converter.git
cd mp3-audio-converter
```

2. Programı çalıştırın:
```bash
python mp3_converter.py
```

## 📖 Kullanım

### Ana Menü Seçenekleri

1. **Hızlı Dönüştürme (192 kbps, 44100 Hz)**
   - Önceden tanımlanmış ayarlarla hızlı dönüştürme
   
2. **Özel Ayarlarla Dönüştürme**
   - Bitrate ve sample rate'i manuel olarak seçin
   
3. **Dosya Bilgilerini Görüntüle**
   - Klasördeki MP3 dosyalarının mevcut teknik bilgilerini görün
   
4. **Çıkış**
   - Programdan çıkış yapın

### Adım Adım Kullanım

1. Programı başlatın: `python mp3_converter.py`
2. Ana menüden istediğiniz seçeneği yapın
3. MP3 dosyalarının bulunduğu klasör yolunu girin
4. Çıktı seçeneğini belirleyin:
   - Aynı klasöre (orijinal dosyaların üzerine yaz)
   - Farklı klasöre (orijinal dosyalar korunur)
5. Dönüştürme ayarlarını seçin (özel ayarlar için)
6. İşlemi onaylayın ve dönüştürmeyi başlatın

## 📁 Proje Yapısı

```
mp3-audio-converter/
│
├── mp3_converter.py    # Ana program dosyası
├── README.md           # Bu dosya
├── LICENSE             # MIT Lisansı
└── muzik/             # Örnek MP3 dosyaları (isteğe bağlı)
```

## 🔧 Fonksiyonlar

- `find_mp3_files()`: Klasördeki MP3 dosyalarını bulur
- `convert_mp3_with_settings()`: Belirtilen ayarlarla MP3 dönüştürme
- `get_audio_info()`: MP3 dosyasının teknik bilgilerini alır
- `show_menu()`: İnteraktif menüyü gösterir
- `get_bitrate_choice()`: Kullanıcıdan bitrate seçimi alır
- `get_samplerate_choice()`: Kullanıcıdan sample rate seçimi alır
- `get_output_directory()`: Çıktı klasörü seçimi

## 📝 Örnek Kullanım

```bash
$ python mp3_converter.py

==================================================
           MP3 Dönüştürücü
==================================================
1. Hızlı Dönüştürme (192 kbps, 44100 Hz)
2. Özel Ayarlarla Dönüştürme
3. Dosya Bilgilerini Görüntüle
4. Çıkış
==================================================
Seçiminizi yapın (1-4): 2

MP3 dosyalarının bulunduğu klasör yolunu girin: C:\muzik

Dönüştürülen dosyalar nereye kaydedilsin?
1. Aynı klasöre (orijinal dosyaların üzerine yaz)
2. Farklı bir klasöre
Seçiminiz (1-2): 2

Çıktı klasörü yolunu girin: C:\donusturulen_muzik

Bitrate (kbps) Seçin:
1. 64 kbps
2. 96 kbps
3. 128 kbps
4. 160 kbps
5. 192 kbps (Önerilen)
6. 256 kbps
7. 320 kbps
Seçiminiz (1-7): 5

Sample Rate (Hz) Seçin:
1. 22050 Hz
2. 44100 Hz (Önerilen)
3. 48000 Hz
Seçiminiz (1-3): 2
```

## ⚠️ Önemli Notlar

- FFmpeg'in sisteminizde kurulu ve PATH'te olduğundan emin olun
- Büyük dosyalar için dönüştürme işlemi zaman alabilir
- Orijinal dosyaların üzerine yazmadan önce yedek almanız önerilir
- Program, klasördeki tüm MP3 dosyalarını recursive olarak bulur

## 🐛 Sorun Giderme

**"FFmpeg bulunamadı" hatası:**
- FFmpeg'in kurulu olduğundan emin olun
- Sistem PATH'ine eklendiğini kontrol edin
- Terminal/Command Prompt'ta `ffmpeg -version` komutunu test edin

**"Klasör bulunamadı" hatası:**
- Klasör yolunun doğru olduğundan emin olun
- Tırnak işaretleri kullanmayı deneyin
- Klasörün var olduğunu kontrol edin

## 🤝 Katkıda Bulunma

1. Bu repoyu fork edin
2. Feature branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

```
MIT License

Copyright (c) 2025 MODLOFF

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 👨‍💻 Geliştirici

**MODLOFF** - [GitHub Profili](https://github.com/MODLOFF)

## 🙏 Teşekkürler

- [FFmpeg](https://ffmpeg.org/) - Güçlü multimedia framework'ü
- Python topluluğu - Harika kütüphaneler için

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!