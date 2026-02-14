# 🚀 LiveKit Kurulum Rehberi - 5 Dakika

## ✅ FAL API Key Hazır!
Sizin FAL API key'iniz zaten `.env` dosyasına eklendi:
```
FAL_KEY=6fee981a-8f55-4edd-ad60-55647a582c67:8c12c05cec0c27d6307d4ce3412b9eb9
```

**Kalan kredi:** $99.64 ✅

---

## 🔑 Şimdi Sadece LiveKit Credentials Gerekli

### Seçenek 1: LiveKit Cloud (ÖNERİLEN - 5 dakika)

#### Adım 1: Kayıt Ol
1. **https://cloud.livekit.io/** adresine git
2. **Sign Up** → Gmail ile giriş yap
3. Email doğrula

#### Adım 2: Proje Oluştur
1. **Create New Project** butonuna tıkla
2. Proje adı gir: `hackathon-voice-bot` (veya istediğin isim)
3. **Create** tıkla

#### Adım 3: API Keys Al
1. Sol menüden **Settings** → **Keys** tıkla
2. Şunları göreceksin:

```
WebSocket URL: wss://hackathon-voice-bot-xxxxx.livekit.cloud
API Key: APIxxxxxxxxxxxxxxxxx
API Secret: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

#### Adım 4: .env Dosyasına Ekle

PowerShell'de:
```powershell
cd C:\Users\Kullanıcı\Desktop\voice\
notepad .env
```

`.env` dosyasında şu satırları bul ve değiştir:
```bash
LIVEKIT_URL=wss://hackathon-voice-bot-xxxxx.livekit.cloud
LIVEKIT_API_KEY=APIxxxxxxxxxxxxxxxxx
LIVEKIT_API_SECRET=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Kaydet ve kapat!**

---

### Seçenek 2: Localhost Test (Gelişmiş - Docker gerekli)

Docker yüklüyse:

```powershell
# LiveKit server başlat
docker run -d `
  --name livekit `
  -p 7880:7880 `
  -p 7881:7881 `
  -p 7882:7882/udp `
  -e LIVEKIT_KEYS="devkey: secret" `
  livekit/livekit-server:latest
```

`.env` dosyasında:
```bash
LIVEKIT_URL=ws://localhost:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
```

---

## 🚀 Agent'ı Çalıştır

### 1. Virtual Environment Aktif Et
```powershell
cd C:\Users\Kullanıcı\Desktop\voice\
.\venv\Scripts\Activate.ps1
```

Terminal'de `(venv)` görmelisin.

### 2. Agent'ı Başlat
```powershell
python livekit_agent_tutorial_part3_production.py dev
```

### Beklenen Çıktı:
```
======================================================================
🎙️  FAL FREYA + OPENROUTER + LIVEKIT VOICE AGENT
======================================================================

📦 Components:
   ✅ Fal Freya TTS (Text-to-Speech)
   ✅ Fal Freya STT (Speech-to-Text)
   ✅ OpenRouter LLM (via Fal)
   ✅ Silero VAD (Voice Activity Detection)

🔧 Settings:
   Model: google/gemini-2.5-flash
   Language: tr
   Voice: eloy

✅ Configuration validated
======================================================================

============================================================
🎙️ FAL FREYA + OPENROUTER VOICE AGENT
============================================================
Room: random-room-abc123

📡 Connecting to room...
✅ Connected!

🔧 Setting up components...
✅ All components ready!

🤖 Creating voice assistant...
✅ Voice assistant created!

🚀 Starting voice assistant...
✅ Voice assistant is running!

============================================================
💬 READY! Start talking to the agent...
============================================================
```

---

## 🌐 Test Et

### Yöntem 1: LiveKit Playground (Kolay)

1. Browser'da aç: **https://agents-playground.livekit.io/**

2. **Connect to LiveKit** tıkla

3. Credentials gir:
   - **Server URL:** `wss://hackathon-voice-bot-xxxxx.livekit.cloud`
   - **Token:** Boş bırak (otomatik oluşur)

4. **Connect** tıkla

5. **Allow Microphone** → İzin ver

6. **Konuş!** → "Merhaba" de

### Yöntem 2: Custom Test Page

Agent çalışırken terminal'de bir URL göreceksin:
```
Dev server running at: http://localhost:3000
```

Bu URL'i browser'da aç.

---

## 🗣️ Ne Söyleyebilirsin?

### Temel Komutlar:
- "Merhaba"
- "Nasılsın?"
- "İstanbul'da hava nasıl?"
- "Bana bir şaka anlat"
- "25 çarpı 4 kaç eder?"

### Agent Özellikleri:
✅ Türkçe konuşur
✅ Hava durumu soruları
✅ Şaka anlatır
✅ Hesaplama yapar
✅ Doğal sohbet eder
✅ Kesintilere izin verir (konuşurken kesebilirsin)

---

## 🔧 Sorun Giderme

### Problem: "FAL_KEY not set"
```powershell
# .env dosyasını kontrol et
Get-Content .env | Select-String FAL_KEY
```

Çıktı şöyle olmalı:
```
FAL_KEY=6fee981a-8f55-4edd-ad60-55647a582c67:...
```

### Problem: "LIVEKIT_URL not set"
LiveKit credentials'ı `.env` dosyasına ekle (yukarıdaki adımlar).

### Problem: "Execution Policy" Hatası
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Sonra tekrar dene:
```powershell
.\venv\Scripts\Activate.ps1
```

### Problem: "Module not found"
```powershell
# Virtual environment aktif mi kontrol et
.\venv\Scripts\Activate.ps1

# Dependencies tekrar yükle
pip install -r requirements.txt
```

### Problem: "Connection refused"
- LiveKit URL'in `wss://` ile başladığından emin ol (localhost için `ws://`)
- LiveKit projesinin aktif olduğunu kontrol et
- Internet bağlantını kontrol et

---

## 📊 Maliyet Takibi

Her konuşma yaklaşık:
- **STT:** ~$0.004 (3 saniye audio)
- **LLM:** ~$0.001 (100 token)
- **TTS:** ~$0.003 (2 saniye audio)
- **TOPLAM:** ~$0.008 per konuşma

**$100 kredi ile:** ~12,500 konuşma yapabilirsin! 🎉

Fal dashboard'dan takip et: **https://fal.ai/dashboard**

---

## 🎯 Hızlı Komutlar

```powershell
# Virtual environment aktif et
.\venv\Scripts\Activate.ps1

# Agent'ı çalıştır
python livekit_agent_tutorial_part3_production.py dev

# .env düzenle
notepad .env

# Setup doğrula
python verify_setup.py

# Logs'u takip et
# Agent çalışırken terminal'i izle
```

---

## 📚 Sonraki Adımlar

1. **✅ LiveKit credentials al** (yukarıdaki adımlar)
2. **✅ .env dosyasına ekle**
3. **✅ Agent'ı çalıştır**
4. **✅ Test et**
5. **🎨 Özelleştir:**
   - System prompt'u değiştir
   - Yeni fonksiyonlar ekle
   - Farklı modeller dene

---

## 💡 İpuçları

- **Hızlı test için:** LiveKit Cloud kullan (Docker'a gerek yok)
- **Geliştirme için:** `dev` mode kullan
- **Production için:** `start` mode kullan
- **Debug için:** `LOG_LEVEL=DEBUG` yap `.env` dosyasında

---

## 🎉 Hazırsın!

**Şu anki durum:**
- ✅ FAL API key hazır
- ⏳ LiveKit credentials gerekli (5 dakika)
- ✅ Kod hazır
- ✅ Dependencies yüklü

**Sonraki adım:** LiveKit credentials al ve çalıştır!

```powershell
python livekit_agent_tutorial_part3_production.py dev
```

**Başarılar! 🚀**
