# Setup Guide

Complete guide for setting up the Medical Audio SOAP Note Generation repository.

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed ([Download](https://www.python.org/downloads/))
- **Git** installed ([Download](https://git-scm.com/downloads))
- **10GB+ free disk space** (for models and data)
- **GPU with CUDA** (optional but recommended)

## 🚀 Step-by-Step Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/medical-audio-soap-note-generation.git
cd medical-audio-soap-note-generation
```

### 2. Create Virtual Environment

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- PyTorch and transformers
- OpenAI Whisper
- Audio processing libraries
- Jupyter notebooks
- All other dependencies

### 4. Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

### 5. Verify Installation

```bash
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import transformers; print(f'Transformers: {transformers.__version__}')"
python -c "import whisper; print('Whisper: OK')"
```

Expected output:
```
PyTorch: 2.x.x
Transformers: 4.x.x
Whisper: OK
```

### 6. Check GPU Availability (Optional)

```bash
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
```

If `False` and you have a GPU, see [CUDA Installation Guide](#cuda-setup).

## 📚 Getting Started

### Option 1: Run Jupyter Notebooks (Recommended for Learning)

```bash
jupyter notebook
```

Then open:
1. `notebooks/01_Speech_Detection.ipynb`
2. `notebooks/02_Medical_SOAP_Detection.ipynb`
3. `notebooks/03_Model_Training.ipynb`

### Option 2: Use Python API

```python
from src.pipeline import SOAPPipeline

pipeline = SOAPPipeline()
result = pipeline.process("path/to/audio.wav")
print(result)
```

### Option 3: Command Line

```bash
python -m src.pipeline audio_file.wav --output soap_note.txt
```

## 📁 Directory Setup

Create necessary directories:

```bash
mkdir -p data/{raw,processed,transcripts,soap_notes}
mkdir -p models/checkpoints
```

## 🎤 Prepare Sample Data

Since we don't include real medical data, create test data:

### Method 1: Text-to-Speech

```python
from gtts import gTTS

text = "Patient reports chest pain lasting 2 days"
tts = gTTS(text=text, lang='en')
tts.save("data/raw/sample.mp3")
```

### Method 2: Download Public Datasets

- [MedDialog Dataset](https://github.com/UCSD-AI4H/Medical-Dialogue-System)
- Convert text dialogues to audio using TTS

### Method 3: Record Your Own (Non-PHI)

Use any audio recording app to create sample consultations (actors only, no real patient data).

## ⚙️ Configuration

### Environment Variables

Create `.env` file:

```bash
# .env
WHISPER_MODEL_SIZE=base
DEVICE=cuda  # or 'cpu'
BATCH_SIZE=8
MAX_AUDIO_LENGTH=600  # seconds
```

### Model Configuration

Edit `src/config.py` (if created):

```python
WHISPER_MODEL = "base"  # tiny, base, small, medium, large
NER_MODEL = "blaze999/Medical-NER"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
```

## 🧪 Testing Installation

Run a quick test:

```python
# test_installation.py
from transformers import pipeline

# Test NER
ner = pipeline("ner", model="blaze999/Medical-NER")
result = ner("Patient has diabetes and hypertension")
print("NER Test:", result)

# Test Whisper (will download model on first run)
import whisper
model = whisper.load_model("base")
print("Whisper Test: Model loaded successfully")
```

Run:
```bash
python test_installation.py
```

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'torch'`

**Solution:**
```bash
pip install torch torchvision torchaudio
```

### Issue: `OutOfMemoryError` when processing audio

**Solutions:**
1. Use smaller Whisper model: `whisper_model="tiny"`
2. Reduce batch size
3. Process shorter audio segments
4. Use CPU instead of GPU: `device="cpu"`

### Issue: Slow transcription on CPU

**Solution:**
- Use smaller model: `tiny` or `base`
- Or install CUDA and use GPU

### Issue: `ImportError: cannot import name 'Audio'`

**Solution:**
```bash
pip install --upgrade transformers datasets
```

### Issue: spaCy model not found

**Solution:**
```bash
python -m spacy download en_core_web_sm
```

## 💻 CUDA Setup

### Check CUDA Version

```bash
nvidia-smi
```

### Install PyTorch with CUDA

Visit [PyTorch Get Started](https://pytorch.org/get-started/locally/) and select:
- PyTorch Build: Stable
- Your OS
- Package: Pip
- Language: Python
- Compute Platform: CUDA (your version)

Example for CUDA 11.8:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 📊 Performance Optimization

### For Faster Processing

1. **Use GPU**: 10-50x faster than CPU
2. **Smaller models**: `tiny` or `base` Whisper
3. **Batch processing**: Process multiple files at once
4. **Mixed precision**: Enable fp16 if GPU supports it

### For Better Accuracy

1. **Larger models**: `medium` or `large` Whisper
2. **Fine-tune models**: On your specific domain
3. **Ensemble methods**: Combine multiple models

## 🔄 Updating

Keep your installation up to date:

```bash
git pull origin main
pip install --upgrade -r requirements.txt
```

## 📖 Next Steps

After setup:

1. **Read** [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for overview
2. **Try** example notebooks in `notebooks/`
3. **Explore** [EXAMPLES.md](docs/EXAMPLES.md) for use cases
4. **Check** [ROADMAP.md](ROADMAP.md) for upcoming features
5. **Contribute** following [CONTRIBUTING.md](CONTRIBUTING.md)

## 🆘 Getting Help

If you encounter issues:

1. Check this setup guide
2. Search existing [GitHub Issues](https://github.com/yourusername/medical-audio-soap-note-generation/issues)
3. Open a new issue with:
   - Python version
   - OS and version
   - Error message
   - Steps to reproduce

## ✅ Setup Checklist

- [ ] Python 3.8+ installed
- [ ] Repository cloned
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] spaCy model downloaded
- [ ] Installation verified
- [ ] Sample data prepared
- [ ] Notebooks tested

## 🎉 You're Ready!

Your environment is now set up. Start exploring the notebooks or try the examples!

---

**Setup Time**: ~15-30 minutes  
**Disk Space Required**: ~10GB (with models)  
**Last Updated**: February 2025
