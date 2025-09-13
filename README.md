# voice-anonymization  

[![CI](https://img.shields.io/badge/CI-pending-lightgrey)](https://example.com)

Prototype project for speech anonymization experiments. Minimal setup for development and testing.

## Table of Contents
- [Overview](#overview)
- [Quickstart](#quickstart)
- [Theory](#theory)
  - [Pitch](#pitch)
  - [Formants](#formants)
  - [Timbre & Prosody](#timbre--prosody)
- [Technical / Implementation](#technical--implementation)
- [Limitations & Next Steps](#limitations--next-steps)

## Overview
A small prototype demonstrating a simple signal-level approach to voice anonymization. The goal is to provide a reproducible starting point for experiments and demos, not a production-grade privacy solution.

## Quickstart
Requirements:
- Python 3.8+

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run a quick demo (replace paths):

```powershell
python -c "from anonymize_voice import anonymize_voice_pitch; anonymize_voice_pitch('audio/audio_1.wav','audio_anonymized/out.wav', 4.0)"
```

## Theory
This section gives a concise background useful for understanding anonymization effects.

### Pitch
Fundamental frequency (F0) determines the perceived high/low of voice. Shifting pitch changes perceived gender/age cues and some identity markers.

### Formants
Formants are resonant frequencies shaped by the vocal tract. They strongly influence vowel quality and speaker timbre; naive pitch shifts can leave formant relationships intact, limiting anonymization.

### Timbre & Prosody
Timbre (spectral envelope) and prosodic patterns (rhythm, stress, intonation) carry subtle identity information that simple transforms may not remove.

## Technical / Implementation
File: `anonymize_voice.py`

Function: `anonymize_voice_pitch(input_path, output_path, pitch_steps)`
- Loads an audio file, applies `librosa.effects.pitch_shift` by N semitones, writes output via `soundfile`.
- Intended as a lightweight prototype to illustrate a simple anonymization transform and a reproducible workflow.

Usage example:

```python
from anonymize_voice import anonymize_voice_pitch
anonymize_voice_pitch('audio/audio_1.wav','audio_anonymized/voice_shifted.wav', -4.0)
```

Implementation notes:
- Uses `librosa` for pitch shifting and `soundfile` for I/O. Ensure system dependencies (libsndfile, ffmpeg if needed) are installed.
- Input must be readable by `librosa` or `soundfile`; prefer WAV PCM for best compatibility.

## Limitations & Next Steps
- Pitch shifting alone is not a robust anonymization technique.
- Consider formant-preserving transforms, vocoders (WORLD, neural vocoders), or speaker-embedding-based voice conversion.
- Add evaluation: speaker verification (EER), ASR utility (WER), and subjective listening tests.
- Improve pipeline: tests, CI, packaging, example datasets (VoxCeleb/LibriSpeech), Colab demo.
