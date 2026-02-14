# PHASE 1: Example Script Analysis Document

## 1. Key Patterns Extracted

### From `fal_stream_client.py`:
- **Pattern:** Using `fal_client.stream` with `path="/stream"` enables chunk-by-chunk audio delivery.
- **Benefit:** Reduces Time-to-First-Audio (TTFA) drastically by decoding Base64 chunks as they arrive.
- **Format:** PCM16 (16kHz, mono) is the standard for fast playback.

### From `tts_stt_pipeline.py`:
- **Pattern:** STT endpoint should point to `/audio/transcriptions` for OpenAI compatibility.
- **Parameters:** `language="tr"` must be explicitly set for Turkish optimization.
- **Timing:** Real-time tracking using `time.perf_counter()` is essential for monitoring latency metrics.

### From `livekit_integration.py`:
- **Pattern:** Use `openai.AsyncClient` as a wrapper.
- **Authentication:** `api_key="stub"` is used because authentication is handled via `default_headers` with the property `Authorization: Key <FAL_KEY>`.
- **Model Names:** Explicitly use `freya-stt-v1` and `freya-tts-v1`.

## 2. Optimization Opportunities

| Optimization | Method | Impact |
| :--- | :--- | :--- |
| **Endpoint Choice** | Switch from `/generate` to `/stream` | Reduces latency by ~1.5s |
| **Parallelism** | LLM + TTS streaming overlap | Sentence-level response generation |
| **VAD Tuning** | Aggressive thresholds (250ms silence) | Faster response triggering |
| **Model Selection** | Freya models | Native Turkish support with high speed |

## 3. Conclusions for Implementation
The production agent must use the `/stream` endpoints and the `AsyncClient` wrapper pattern to ensure LiveKit can pipe the stream directly to the participants with minimal buffering.
