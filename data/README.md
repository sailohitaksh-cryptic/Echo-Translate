# Data Directory

This directory is intended for storing audio files and datasets used in the SOAP note generation pipeline.

## Directory Structure

```
data/
├── raw/              # Original, unprocessed audio files
├── processed/        # Preprocessed and segmented audio
├── transcripts/      # Generated transcriptions
└── soap_notes/       # Final SOAP note outputs
```

## Data Requirements

### Audio Files

**Supported Formats**:
- WAV (recommended)
- MP3
- FLAC
- M4A

**Recommended Specifications**:
- Sample rate: 16 kHz (Whisper optimal)
- Channels: Mono
- Bit depth: 16-bit
- Duration: Any (will be segmented automatically)

### Expected Directory Layout

```
data/
├── raw/
│   ├── consultation_001.wav
│   ├── consultation_002.wav
│   └── ...
├── processed/
│   ├── consultation_001_denoised.wav
│   ├── consultation_001_segment_001.wav
│   └── ...
├── transcripts/
│   ├── consultation_001.txt
│   └── ...
└── soap_notes/
    ├── consultation_001_soap.json
    └── ...
```

## Privacy and Compliance

⚠️ **IMPORTANT**: This repository does NOT include any medical data.

### Guidelines for Using Your Own Data

1. **HIPAA Compliance** (US):
   - Ensure all audio files are de-identified
   - Remove patient names, dates of birth, addresses
   - Do not include unique identifiers

2. **GDPR Compliance** (EU):
   - Obtain proper consent for data processing
   - Implement data minimization principles
   - Ensure right to erasure capabilities

3. **General Best Practices**:
   - Store data locally, not in version control
   - Use encryption for sensitive files
   - Implement access controls
   - Maintain audit logs

### .gitignore Configuration

The `.gitignore` file is configured to exclude:
- All audio files (*.wav, *.mp3, *.flac, etc.)
- Generated transcripts and notes
- CSV and JSON data files

This ensures no sensitive data is accidentally committed.

## Sample Data

For testing purposes, you can use:

1. **Synthetic Medical Conversations**:
   - Generate using text-to-speech tools
   - Use publicly available medical dialogue datasets
   - Create role-play recordings (non-real patient data)

2. **Public Datasets** (check licenses):
   - MedDialog: https://github.com/UCSD-AI4H/Medical-Dialogue-System
   - MTS-Dialog: Medical dialogue corpus
   - Note: Convert text to audio if needed

## Creating Test Data

Quick script to generate synthetic audio:

```python
from gtts import gTTS

# Sample medical dialogue
text = """
Doctor: Good morning. What brings you in today?
Patient: I've been experiencing chest pain and shortness of breath for the past two days.
Doctor: Can you describe the pain? Is it sharp or dull?
Patient: It's more of a dull, constant pressure in the center of my chest.
"""

# Generate audio
tts = gTTS(text=text, lang='en', slow=False)
tts.save("data/raw/sample_consultation.mp3")
```

## Data Processing Workflow

1. **Place audio files** in `data/raw/`
2. **Run preprocessing** (notebooks/01_Speech_Detection.ipynb)
3. **Processed files** saved to `data/processed/`
4. **Transcripts** generated in `data/transcripts/`
5. **SOAP notes** output to `data/soap_notes/`

## Notes

- This directory is excluded from git by default
- Large audio files may require significant storage
- Consider using external storage for production datasets
- Always backup your data before processing

## Questions?

For data-related questions, please open an issue on GitHub.
