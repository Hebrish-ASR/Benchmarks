# Benchmarks

Inference speed of Hebrish ASR models and some comparison models across CPUs and GPUs: how fast a
model turns audio into text, by model, runtime, quantisation and hardware. Accuracy is measured
elsewhere ([Bamba-Bench](https://github.com/Hebrish-ASR/Bamba-Bench),
[English-Hebrew-Codeswitching-ASR-Benchmark](https://github.com/Hebrish-ASR/English-Hebrew-Codeswitching-ASR-Benchmark)).

Updated as new measurements come in. Started 2026-11-30 with every speed figure found in the project's
notes since September 2026.

## Reading the tables

- **RTF** (real-time factor) = processing time ÷ audio length. Lower is faster; 0.05 means one
  minute of audio takes 3 seconds.
- **Speed** = 1 ÷ RTF, in multiples of real time.
- **Scope** says what was timed: the model alone (`asr`), a whole pipeline (VAD, paragraphs), or an
  HTTP round trip that includes the network. Only compare rows with the same scope.
- Rows marked "machine under load" or "upper bound" were measured on a busy machine; the real speed
  is better.
- "Third-party" rows come from published figures, not our own runs.

## Quick answer: which CPU for long-form Hebrish transcription?

Measured: Sabich (int8, sherpa-onnx) runs at about 18-22x real time on an Intel Core i5-12600K
(6 threads), and about 11-13x on a laptop Ryzen 7 5700U. A 25-minute recording takes 1-2.5 minutes.
Any recent 8-core x86 CPU with 16 GB RAM is enough. AVX-512 or VNNI helps int8 decoding.

Not measured yet: speaker diarization (pyannote) on CPU. On an A10G GPU it took 4% of the audio
length, which is about 9 times the ASR time on the same GPU. Expect it to be the slow part on a CPU.

## Results

<!-- results:start -->
### Hebrish models

| Date | Model | Engine (quant) | Hardware | Threads | Audio | RTF | Speed | Scope | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | Sabich-Rolling v6.0 (run r76-roll) | sherpa-onnx (int8) | AMD EPYC (Rome), virtualised | 3 | 28 s | 0.164 | 6.1x | pipeline (Silero VAD + pause cuts + ASR, Docker, 3 GB memory limit) | single voice note |
| 2026-11-12 | Falafel 0.6B | sherpa-onnx (Wyoming) (int8) | Intel Core i5-12600K (Alder Lake) | 8 | 10.65 s | 0.054 | 18.4x | asr | four synthetic clips of 1.7-3.2 s; RTF 0.04-0.10 per clip |
| 2026-10-19 | Parakeet-TDT-0.6B-v2 English-Hebrew code-switching (Jachnun predecessor) `6f61c7e` | transcribe.cpp (ggml CPU) (Q8_0) | Intel Core i5-12600K (Alder Lake) | 6 |  | 0.119 | 8.4x | asr (per request, includes ~250 ms model load) | four short clips: 7.7x, 8.0x, 8.8x, 9.2x (mean shown); short clips understate speed |
| 2026-10-30 | Sabich v2.3 `4cd92a7f` | sherpa-onnx 2.0.1 (int8) | Intel Core i5-12600K (Alder Lake) | 6 | 107.7 s | 0.054 | 18.4x | asr (HTTP server, 15 pieces) | per-clip 20.5-22.9x on four clips |
| 2026-10-30 | Sabich v2.3 `c818843b0e` | NeMo 2.7.3, PyTorch 2.11.0+cpu (fp32) | Intel Core i5-12600K (Alder Lake) |  | 107.7 s | 0.106 | 9.4x | asr (HTTP server) | per-clip 8.0-9.5x; full-precision checkpoint |
| 2026-11-05 | Sabich-Rolling v2.9 | sherpa-onnx (int8) | Intel Core i5-12600K (Alder Lake) | 6 | 6.7 s | 0.104 | 9.6x | http round trip over LAN | 0.6 s and 0.8 s runs; includes network |
| 2026-11-05 | Shakshuka v2.0 (Nemotron streaming) | sherpa-onnx streaming, whole file in 560 ms chunks (int8) | Intel Core i5-12600K (Alder Lake) | 6 | 6.7 s | 0.448 | 2.2x | http round trip over LAN | 2.4 s and 3.6 s runs |
| 2026-11-30 | Sabich-Rolling `2e17dd4e29` | NeMo 2.7.3, PyTorch 2.11.0+cu128 (fp32) | NVIDIA A10G (24 GB) |  | 1340.6 s | 0.005 | 200.1x | asr (15 chunks of ~90 s, batch 4, word timestamps) | warm model; Hebrish-ASR/Transcribe |
| 2026-11-30 | Sabich-Rolling `2e17dd4e29` | NeMo 2.7.3, PyTorch 2.11.0+cu128 (fp32) | NVIDIA A10G (24 GB) |  | 180.9 s | 0.011 | 95.2x | asr (2 chunks, word timestamps) | Hebrish-ASR/Transcribe |
| 2026-10-16 | Parakeet v2 fine-tune r2-en30 | transcribe.cpp (Q8_0) | Modal cloud CPU (model not recorded) | 8 |  | 0.333 | 3.0x | asr | approximate; Q4_K_M was slower (~1.4x) on x86 |
| 2026-10-21 | Sabich-Qwen3-ASR-1.7B | transcribe.cpp v0.4.0 (Q8_0) | Modal cloud CPU (model not recorded) | 8 | 9.3 s | 0.978 | 1.0x | asr | about real time |
| 2026-10-21 | Sabich v1.0 | sherpa-onnx 1.13.8 (int8) | AMD Ryzen 7 5700U (Zen 2) | 2 | 48 s | 0.150 | 6.6x | asr | min of 3 runs |
| 2026-10-21 | Sabich v1.0 | sherpa-onnx 1.13.8 (int8) | AMD Ryzen 7 5700U (Zen 2) | 4 | 48 s | 0.102 | 9.8x | asr | min of 3 runs |
| 2026-10-21 | Sabich v1.0 | sherpa-onnx 1.13.8 (int8) | AMD Ryzen 7 5700U (Zen 2) | 6 | 48 s | 0.098 | 10.2x | asr | min of 3 runs |
| 2026-10-21 | Sabich v1.0 | sherpa-onnx 1.13.8 (int8) | AMD Ryzen 7 5700U (Zen 2) | 8 | 48 s | 0.092 | 10.8x | asr | min of 3 runs |
| 2026-10-27 | Sabich v2.2 | sherpa-onnx (int8) | AMD Ryzen 7 5700U (Zen 2) | 8 | 1158 s | 0.075 | 13.3x | asr (whole take decoded at Stop, 447 pieces) | live mode on the same take: 119-145 s |
| 2026-10-28 | Sabich v2.2 | sherpa-onnx 2.0.1 (int8) | AMD Ryzen 7 5700U (Zen 2) | 16 | 10 s | 0.097 | 10.3x | asr | machine under load (load avg 10-19): upper bound |
| 2026-10-28 | Sabich v2.2 | sherpa-onnx 2.0.1 (int8) | AMD Ryzen 7 5700U (Zen 2) | 16 | 30 s | 0.092 | 10.9x | asr | machine under load: upper bound |
| 2026-10-22 | Shakshuka v2.0 (Nemotron streaming) | sherpa-onnx 1.13.8 streaming (int8) | AMD Ryzen 7 5700U (Zen 2) | 4 | 9 s | 0.206 | 4.9x | asr (streaming) | RTF 0.19-0.22; a 500 ms feed took at most 245 ms; model load 3.5 s |

### Comparison models (stock)

| Date | Model | Engine (quant) | Hardware | Threads | Audio | RTF | Speed | Scope | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 2026-09-22 | granite-speech-5.0-470m-turboctc (stock) | transcribe.cpp (ggml CPU) (Q8_0) | Intel Core i5-12600K (Alder Lake) | 6 | 546.8 s | 0.052 | 19.1x | asr | lowercase, no punctuation |
| 2026-09-22 | parakeet-tdt_ctc-110m (stock) | transcribe.cpp (ggml CPU) (Q8_0) | Intel Core i5-12600K (Alder Lake) | 6 | 546.8 s | 0.071 | 14.2x | asr | threads pinned to P-cores; 130 MB |
| 2026-09-22 | parakeet-unified-en-0.6b (stock) | transcribe.cpp (ggml CPU) (Q8_0) | Intel Core i5-12600K (Alder Lake) | 6 | 546.8 s | 0.151 | 6.6x | asr | 12 threads: 76.4 s; 16 threads: 87.7 s |
| 2026-11-30 | pyannote speaker-diarization-community-1 | pyannote.audio 4.1.1 (fp32) | NVIDIA A10G (24 GB) |  | 1340.6 s | 0.040 | 25.1x | diarization (2 speakers given) | warm model; Hebrish-ASR/Transcribe |
| 2026-11-30 | pyannote speaker-diarization-community-1 | pyannote.audio 4.1.1 (fp32) | NVIDIA A10G (24 GB) |  | 180.9 s | 0.049 | 20.6x | diarization (2 speakers given) | Hebrish-ASR/Transcribe |
| 2026-09-14 | Parakeet TDT 0.6B v2 (stock) | transcribe.cpp (ggml CPU) (Q8_0) | AMD Ryzen 7 PRO 4750U (Zen 2) |  | 35.3 s | 0.079 | 12.7x | asr | third-party figure (transcribe.cpp catalogue); 11 s clip 15.8x |
| 2026-09-14 | parakeet-tdt_ctc-110m (stock) | transcribe.cpp (ggml CPU) (Q8_0) | AMD Ryzen 7 PRO 4750U (Zen 2) |  | 35.3 s | 0.022 | 44.7x | asr | third-party figure (transcribe.cpp catalogue); 11 s clip 55.4x |
| 2026-10-28 | Canary-1b-v2 (stock) | onnx-asr 0.12.0 (int8) | AMD Ryzen 7 5700U (Zen 2) | 16 | 30 s | 0.310 | 3.2x | asr | 10 s clip RTF 0.19; machine under load |
| 2026-10-29 | Parakeet TDT 0.6B (Hebrish desktop 1.011) + Silero VAD + paragraph model | sherpa-onnx 2.0.1 (int8) | AMD Ryzen 7 5700U (Zen 2) | 4 | 95.3 s | 0.126 | 7.9x | pipeline (VAD + ASR + paragraphs) | synthetic speech; ASR load 4.1 s, +892 MB RSS |
| 2026-10-28 | Qwen3-ASR-0.6B (stock) | sherpa-onnx 2.0.1 (int8) | AMD Ryzen 7 5700U (Zen 2) | 16 | 30 s | 0.670 | 1.5x | asr | 10 s clip RTF 0.38; machine under load |
| 2026-10-28 | Whisper large-v3-turbo (stock) | faster-whisper 1.2.1 (int8) | AMD Ryzen 7 5700U (Zen 2) | 16 | 30 s | 0.610 | 1.6x | asr | 10 s clip RTF 0.87; machine under load |

### Machines

| Id | CPU | Cores | ISA | RAM (GB) | GPU | Kind |
|---|---|---|---|---|---|---|
| `ryzen-5700u-laptop` | AMD Ryzen 7 5700U (Zen 2) | 8C/16T | AVX2, no AVX-512 | 16 | Radeon iGPU (unused) | laptop (Lenovo ThinkPad E15 Gen 3) |
| `i5-12600k-server` | Intel Core i5-12600K (Alder Lake) | 6P + 4E, 16T | AVX2 + AVX-VNNI, no AVX-512 | 30 | none (UHD 770 unused) | home server |
| `hetzner-4vcpu-epyc-rome` | AMD EPYC (Rome), virtualised | 4 vCPU | AVX2 | 7 | none | Hetzner Cloud vServer (plan not recorded; 4 vCPU / 8 GB matches CPX31, inferred) |
| `modal-cpu-8` | Modal cloud CPU (model not recorded) | 8 cores | x86-64 |  | none | Modal container |
| `ryzen-4750u` | AMD Ryzen 7 PRO 4750U (Zen 2) | 8C/16T | AVX2 |  | none used | third-party laptop (transcribe.cpp catalogue) |
| `modal-a10g` | Modal cloud container |  | x86-64 |  | NVIDIA A10G (24 GB) | Modal GPU container |
<!-- results:end -->

## Adding a result

1. Add a row to `data/results.json`, and to `data/machines.json` if the hardware is new.
   - Required: `date`, `model`, `family` (`hebrish` / `stock`), `engine`, `quant`, `machine`,
     `scope`, `source`.
   - Timing: either `audio_s` plus `wall_s`, or `speed_x` when only a ratio was recorded.
   - Optional: `revision`, `threads`, `notes`.
2. `python3 scripts/render.py` regenerates the tables above. Don't edit the tables by hand.
3. Commit the JSON and README together.
