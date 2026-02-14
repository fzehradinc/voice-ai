# 🚀 BURADAN BAŞLA - LiveKit Voice Agent

## 📍 Şu Anki Durum

✅ **HAZIR:**
- FAL API Key aktif ($99.64 kredi)
- TTS (Text-to-Speech) çalışıyor ✅
- STT (Speech-to-Text) çalışıyor ✅
- Python environment kurulu
- Tüm dependencies yüklü
- Production code hazır

⏳ **SADECE BU EKSİK:**
- LiveKit credentials (5 dakika)

---

## 🎯 3 Adımda Çalıştır

### Adım 1: LiveKit Credentials Al (5 dakika)

**En Kolay Yol:**
1. https://cloud.livekit.io/ → **Sign Up** (Gmail ile)
2. **Create New Project** → İsim ver: `hackathon-voice-bot`
3. **Settings** → **Keys** → Credentials'ı kopyala
4. `.env` dosyasını aç ve yapıştır:

```powershell
notepad .env
```

`.env` dosyasında şu satırları bul ve değiştir:
```bash
LIVEKIT_URL=wss://hackathon-voice-bot-xxxxx.livekit.cloud
LIVEKIT_API_KEY=APIxxxxxxxxxxxxxxxxx
LIVEKIT_API_SECRET=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Kaydet ve kapat!**

### Adım 2: Agent'ı Başlat

```powershell
# Virtual environment aktif et
cd C:\Users\Kullanıcı\Desktop\voice\
.\venv\Scripts\Activate.ps1

# Agent'ı çalıştır
python livekit_agent_tutorial_part3_production.py dev
```

### Adım 3: Test Et

1. Browser'da aç: **https://agents-playground.livekit.io/**
2. **Connect to LiveKit** → Credentials gir
3. **Allow Microphone** → İzin ver
4. **Konuş:** "Merhaba" de

**İşte bu kadar! 🎉**

---

## 🎤 Ne Söyleyebilirsin?

- "Merhaba, nasılsın?"
- "İstanbul'da hava nasıl?"
- "Bana bir şaka anlat"
- "25 çarpı 4 kaç eder?"
- Herhangi bir soru veya sohbet!

---

## 📁 Önemli Dosyalar

### 🤖 Ana Agent (Bunu çalıştır!)
```
livekit_agent_tutorial_part3_production.py
```
- FAL Freya TTS/STT kullanır
- OpenRouter LLM (Google Gemini 2.5 Flash)
- Türkçe ses (Zeynep)
- Production-ready

### 🧪 Test Dosyaları
```
test_fal_api.py          - FAL API'yi test et (LiveKit olmadan)
verify_setup.py          - Setup'ı kontrol et
test_tts_output.wav      - TTS test çıktısı (dinleyebilirsin!)
```

### 📚 Dokümantasyon
```
LIVEKIT_SETUP.md         - LiveKit kurulum rehberi (DETAYLI)
FAL_API_TEST_RESULTS.md  - Test sonuçları
QUICKSTART.md            - Hızlı başlangıç
README.md                - Tam dokümantasyon
```

### ⚙️ Konfigürasyon
```
.env                     - API keys (FAL ✅, LiveKit ⏳)
```

---

## 🔧 Sorun mu Var?

### "Execution Policy" Hatası
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### FAL API Test Et
```powershell
python test_fal_api.py
```

Çıktı:
```
✅ TTS: PASSED
✅ STT: PASSED
```

### Setup Kontrol Et
```powershell
python verify_setup.py
```

### Yardım Lazım?
- `LIVEKIT_SETUP.md` dosyasını oku (detaylı rehber)
- `QUICKSTART.md` dosyasını oku (hızlı başlangıç)

---

## 💰 Maliyet

**Mevcut Kredi:** $99.64

**Konuşma Başına:** ~$0.008

**Yapabileceğin Konuşma:** ~12,500 🎉

**Hackathon için:** FAZLASIYLA YETER! ✅

---

## 🎨 Özelleştirme

### System Prompt Değiştir
```python
# livekit_agent_tutorial_part3_production.py
# Satır ~75-90

SYSTEM_PROMPT = """
Sen kibar ve yardımsever bir Türkçe yapay zeka asistanısın.
# Buradan değiştir!
"""
```

### Model Değiştir
```python
# Satır ~48
OPENROUTER_MODEL = "google/gemini-2.5-flash"  # Hızlı ve ucuz

# Alternatifler:
# "anthropic/claude-3.5-sonnet"  # En iyi kalite (pahalı)
# "openai/gpt-4-turbo"           # İyi kalite (pahalı)
```

### Ses Değiştir
```python
# Satır ~52
TTS_VOICE = "zeynep"  # Türkçe kadın sesi

# Alternatifler:
# "ali"    # Türkçe erkek sesi
# "alloy"  # İngilizce
```

---

## 📊 Proje Yapısı

```
voice/
│
├── 🎯 BAŞLAT
│   └── livekit_agent_tutorial_part3_production.py  ⭐ BUNU ÇALIŞTIR
│
├── 🧪 Test
│   ├── test_fal_api.py
│   ├── verify_setup.py
│   └── test_tts_output.wav
│
├── ⚙️ Config
│   └── .env  (FAL ✅, LiveKit ⏳)
│
├── 📚 Docs
│   ├── START_HERE.md              (Bu dosya)
│   ├── LIVEKIT_SETUP.md           (Detaylı rehber)
│   ├── FAL_API_TEST_RESULTS.md    (Test sonuçları)
│   └── QUICKSTART.md              (Hızlı başlangıç)
│
└── 📦 Diğer
    ├── livekit_agent_tutorial_part1.py  (Basic - OpenAI)
    ├── livekit_agent_tutorial_part2.py  (Advanced - OpenAI)
    └── venv/                            (Virtual environment)
```

---

## ✅ Checklist

- [x] FAL API key hazır
- [x] TTS çalışıyor
- [x] STT çalışıyor
- [x] Virtual environment kurulu
- [x] Dependencies yüklü
- [x] Production code hazır
- [ ] LiveKit credentials al (5 dakika)
- [ ] .env dosyasına ekle
- [ ] Agent'ı çalıştır
- [ ] Test et

---

## 🚀 HEMEN BAŞLA!

```powershell
# 1. LiveKit credentials al
https://cloud.livekit.io/

# 2. .env dosyasına ekle
notepad .env

# 3. Agent'ı çalıştır
.\venv\Scripts\Activate.ps1
python livekit_agent_tutorial_part3_production.py dev

# 4. Test et
https://agents-playground.livekit.io/
```

---

## 🎉 Başarılar!

Herhangi bir sorun olursa:
1. `LIVEKIT_SETUP.md` oku
2. `python verify_setup.py` çalıştır
3. `python test_fal_api.py` ile FAL API'yi test et

**Sesli asistanın seni bekliyor! 🎙️**
