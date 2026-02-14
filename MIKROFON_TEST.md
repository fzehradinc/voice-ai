# Mikrofon Kontrolü (Audio track gelmiyorsa)

## Adım 1: Tarayıcı konsolu (F12)

Playground açıkken Console sekmesinde çalıştırın:

```javascript
navigator.mediaDevices.getUserMedia({ audio: true })
  .then(stream => console.log("✅ Mikrofon OK:", stream))
  .catch(err => console.log("❌ Mikrofon sorunu:", err))
```

- **Hata alırsanız:** Mikrofon izni verin (site ayarları / adres çubuğu kilidi) veya farklı cihaz seçin.
- **"✅ Mikrofon OK" görürseniz:** Mikrofon tarayıcıda çalışıyor; sorun agent/abonelik tarafında olabilir.

## Adım 2: Ses testi (waveform)

Tarayıcıda şu adresi açıp konuşun; dalga görüyor musunuz?

**https://www.onlinemictest.com/**

Waveform hareket etmiyorsa mikrofon veya sürücü sorunudur.

## Başarı kriteri (terminal)

Agent çalışırken şunları görmelisiniz:

```
✅ Connected to room: ...
✅ Fal Freya STT initialized
✅ Fal Freya TTS initialized (zeynep)
✅ Fal OpenRouter LLM initialized (Gemini 2.5 Flash)
✅ VoiceAssistant created with Fal.ai
💬 FAL.AI AGENT HAZIR - KONUŞUN!

[Konuşunca:]
✅ AUDIO TRACK ALINDI: audio from user-...
👂 KULLANICI: Merhaba
🗣️ AGENT: Merhaba! Size nasıl yardımcı olabilirim?
```

**"AUDIO TRACK ALINDI" hiç gelmiyorsa** sorun büyük ihtimalle playground/tarayıcı mikrofonunda (izin veya cihaz).
