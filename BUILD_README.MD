# YouTube Transkript Oluşturucu - EXE Build Rehberi

Bu rehber, Python kodunuzu çalıştırılabilir EXE dosyasına dönüştürmek için gerekli adımları içerir.

## 🛠️ Gereksinimler

### Sistem Gereksinimleri
- **Windows 10/11** (64-bit)
- **Python 3.8 veya üzeri**
- **8GB+ RAM** (önerilen: 16GB)
- **20GB+ boş disk alanı** (kütüphaneler ve build için)
- **İnternet bağlantısı** (kütüphaneleri indirmek için)

### Opsiyonel (Önerilen)
- **NVIDIA GPU** (CUDA destekli)
- **CUDA Toolkit 11.8+**

## 📦 Kurulum Adımları

### Adım 1: Dosyaları Hazırlayın
1. Python kodunuzu `youtube_transkript.py` olarak kaydedin
2. Bu klasöre şu dosyaları da ekleyin:
   - `requirements.txt`
   - `build_exe.spec`
   - `build_exe.bat`
   - `install_dependencies.bat`

### Adım 2: Bağımlılıkları Yükleyin
```bash
# Yönetici olarak Command Prompt açın ve şu komutu çalıştırın:
install_dependencies.bat
```

Bu script:
- Python versiyonunu kontrol eder
- pip'i günceller
- PyTorch (GPU destekli) yükler
- Whisper ve diğer kütüphaneleri yükler
- FFmpeg kontrolü yapar

### Adım 3: EXE Oluşturun
```bash
# Aynı klasörde şu komutu çalıştırın:
build_exe.bat
```

Bu process:
- PyInstaller ile EXE dosyası oluşturur
- Tüm bağımlılıkları paketler
- `dist/` klasöründe EXE dosyası oluşturur

## ⚙️ Build Süreci Detayları

### Build Süresi
- **CPU Build**: 10-15 dakika
- **GPU Build**: 15-25 dakita
- **Toplam boyut**: ~2-3 GB

### Oluşan Dosyalar
```
dist/
└── YouTube_Transkript_Olusturucu.exe  (Ana EXE dosyası)

build/  (Geçici dosyalar - silinebilir)
```

## 🚀 EXE Kullanımı

### İlk Çalıştırma
1. `dist/YouTube_Transkript_Olusturucu.exe` dosyasını çift tıklayın
2. Windows Defender uyarısı çıkarsa "Yine de çalıştır" seçin
3. Program konsol penceresi olarak açılacak

### Gerekli Dış Bağımlılıklar
EXE çalışması için sistem PATH'inde şunlar olmalı:
- **FFmpeg** (`ffmpeg.exe`)
- **CUDA** (GPU kullanımı için)

## 🔧 Build Sorunları ve Çözümleri

### Yaygın Hatalar

#### "ModuleNotFoundError"
```bash
# Eksik modül yükleyin:
pip install [eksik_modul_adi]

# Spec dosyasına hiddenimports'a ekleyin:
hiddenimports += ['eksik_modul_adi']
```

#### "Failed to execute script"
- Spec dosyasında `console=True` olduğundan emin olun
- Antivürüs yazılımını geçici olarak devre dışı bırakın

#### "CUDA out of memory"
- Daha küçük model boyutu seçin (tiny, base, small)
- Segment uzunluğunu azaltın

#### Çok büyük EXE boyutu
```python
# Spec dosyasında excludes listesini genişletin:
excludes=[
    'matplotlib', 'IPython', 'jupyter', 'notebook',
    'pandas', 'seaborn', 'plotly', 'bokeh',
    'tensorflow', 'sklearn'
]
```

### Build Optimizasyonu

#### Boyutu Küçültmek İçin:
1. **UPX kullanın**: `upx=True` (spec dosyasında)
2. **Gereksiz kütüphaneleri hariç tutun**
3. **onefile modu**: Tek EXE dosyası oluşturur

#### Performans İçin:
1. **onedir modu kullanın**: Daha hızlı başlatma
2. **debug=False** ayarını kullanın
3. **strip=True**: Debug bilgilerini kaldırır

## 📋 Manuel Build (İleri Seviye)

### Temel PyInstaller Komutu
```bash
pyinstaller --onefile --console --name="YouTube_Transkript_Olusturucu" youtube_transkript.py
```

### Gelişmiş Seçenekler
```bash
pyinstaller --onefile \
  --console \
  --name="YouTube_Transkript_Olusturucu" \
  --add-data="venv/Lib/site-packages/whisper;whisper" \
  --hidden-import="whisper" \
  --hidden-import="torch" \
  --hidden-import="transformers" \
  --exclude-module="matplotlib" \
  youtube_transkript.py
```

## 🎯 Test Etme

### EXE Testi
1. **Temiz sistem**: VM veya başka bilgisayarda test edin
2. **Antivürüs testi**: Farklı antivürüs yazılımlarında test edin
3. **Performans testi**: CPU ve GPU modlarında test edin

### Test Komut Satırları
```bash
# EXE'yi farklı parametrelerle test edin:
YouTube_Transkript_Olusturucu.exe --help
```

## 🔐 Güvenlik Notları

### Windows Defender
- İlk çalıştırmada uyarı verebilir
- "Yine de çalıştır" seçeneğini kullanın
- Güvenilir liste ekleyebilirsiniz

### Code Signing (Opsiyonel)
EXE'yi imzalamak için:
```bash
# Sertifika alın ve PyInstaller'da kullanın:
--codesign-identity="Sertifika Adı"
```

## 📝 Dağıtım

### Zip Paketi Oluşturma
```bash
# dist/ klasörünü sıkıştırın:
7z a YouTube_Transkript_v1.0.zip dist/
```

### İnstaller Oluşturma (Opsiyonel)
- **Inno Setup** kullanarak Windows installer oluşturabilirsiniz
- **NSIS** ile daha gelişmiş installer yapabilirsiniz

## ❓ Sık Sorulan Sorular

**S: EXE dosyası neden bu kadar büyük?**
C: PyTorch, Whisper modelleri ve diğer ML kütüphaneleri dahil edildiği için. Bu normal.

**S: GPU olmadan çalışır mı?**
C: Evet, CPU modunda çalışır ancak çok daha yavaş olur.

**S: Farklı Windows sürümlerinde çalışır mı?**
C: Windows 10/11'de test edildi. Windows 7/8'de Visual C++ Redistributable gerekebilir.

**S: MacOS/Linux için EXE oluşturabilir miyim?**
C: Hayır, platform-specific build gerekli. Mac için .app, Linux için binary oluşturmalısınız.

## 🆘 Destek

Build sürecinde sorun yaşarsanız:
1. Build loglarını kontrol edin
2. Python/pip versiyonlarını güncelleyin  
3. Sanal ortam (virtual environment) kullanın
4. Stack Overflow'da "PyInstaller + Whisper" araması yapın

---

**Not**: Bu build süreci yoğun kaynak kullanır. Build sırasında bilgisayarınızı başka işler için kullanmayın.