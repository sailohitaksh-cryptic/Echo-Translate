# Medical Audio SOAP Note Generation

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Transformers](https://img.shields.io/badge/🤗-Transformers-orange.svg)](https://huggingface.co/docs/transformers/index)
[![OpenAI](https://img.shields.io/badge/OpenAI-Whisper-412991.svg)](https://github.com/openai/whisper)

An end-to-end NLP pipeline for processing medical audio recordings and automatically generating structured SOAP (Subjective, Objective, Assessment, Plan) notes using speech recognition and medical entity extraction.

## 🎯 Overview

This project combines speech processing, natural language understanding, and medical entity recognition to transform doctor-patient audio conversations into structured clinical documentation. The system automates the labor-intensive process of creating SOAP notes, which are the standard format for medical record-keeping.

### Key Features

- **🎤 Audio Preprocessing**: Denoising, format conversion, and intelligent segmentation
- **📝 Speech-to-Text**: High-accuracy transcription using OpenAI Whisper
- **🏥 Medical Entity Recognition**: Automatic extraction of symptoms, diagnoses, and treatments
- **📋 SOAP Classification**: Intelligent categorization into clinical note sections
- **🔧 Fine-tunable Models**: Customizable transformer models for domain-specific tasks

## 🏗️ Architecture

```
Audio Input → Preprocessing → Whisper Transcription → NER Extraction → SOAP Classification → Structured Output
```

The pipeline consists of three main phases:

1. **Phase 1: Speech Detection & Transcription** ([Details](docs/README_Phase_1.md))
   - Audio preprocessing (denoising, segmentation)
   - Whisper-based speech-to-text conversion
   - Transcript cleaning and normalization

2. **Phase 2: Medical SOAP Classification** ([Details](docs/README_Phase_2.md))
   - Named Entity Recognition (NER) for medical entities
   - SOAP category classification
   - Entity aggregation and structured output

3. **Phase 3: Model Training** ([Details](docs/README_Phase_3.md))
   - Fine-tuning transformer models
   - Custom metric evaluation
   - Model optimization and persistence

## 📊 Results

- **Transcription Quality**: Near-human accuracy with OpenAI Whisper
- **Entity Recognition**: Medical NER using specialized healthcare models
- **SOAP Classification**: Multi-label classification with contextual awareness

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8+
CUDA-capable GPU (recommended)
```

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/medical-audio-soap-note-generation.git
cd medical-audio-soap-note-generation

# Install dependencies
pip install -r requirements.txt

# Download required models
python -m spacy download en_core_web_sm
```

### Basic Usage

```python
from src.pipeline import SOAPPipeline

# Initialize the pipeline
pipeline = SOAPPipeline()

# Process an audio file
result = pipeline.process("path/to/medical_audio.wav")

# Access SOAP components
print(result['subjective'])
print(result['objective'])
print(result['assessment'])
print(result['plan'])
```

## 📁 Project Structure

```
medical-audio-soap-note-generation/
│
├── notebooks/
│   ├── 01_Speech_Detection.ipynb          # Audio preprocessing & transcription
│   ├── 02_Medical_SOAP_Detection.ipynb    # NER and SOAP classification
│   └── 03_Model_Training.ipynb            # Model fine-tuning workflows
│
├── src/
│   ├── audio/                              # Audio processing utilities
│   ├── transcription/                      # Speech-to-text modules
│   ├── ner/                                # Named entity recognition
│   └── classification/                     # SOAP categorization
│
├── docs/
│   ├── README_Phase_1.md                   # Speech detection documentation
│   ├── README_Phase_2.md                   # SOAP classification documentation
│   └── workflow_diagram.svg                # Visual architecture diagram
│
├── data/                                   # Sample datasets (not included)
├── models/                                 # Saved model checkpoints
├── requirements.txt                        # Python dependencies
└── README.md                               # This file
```

## 🛠️ Technologies Used

- **Speech Processing**: OpenAI Whisper, PyDub
- **NLP & Transformers**: Hugging Face Transformers, spaCy
- **Medical NER**: `blaze999/Medical-NER`
- **Summarization**: `Falconsai/medical_summarization`
- **ML Framework**: PyTorch
- **Data Processing**: Pandas, NumPy

## 📈 Future Improvements

- [ ] Real-time audio processing support
- [ ] Multi-language transcription
- [ ] Integration with EHR systems
- [ ] Confidence scoring for classifications
- [ ] Web-based demo interface
- [ ] Support for telehealth audio formats

## 🔬 Research

This project builds upon research in clinical NLP and medical documentation automation. For detailed methodology and experimental results, see our [research paper](docs/Research_Paper.pdf).

## 📝 Use Cases

- **Clinical Documentation**: Reduce physician documentation burden
- **Medical Training**: Generate training datasets from recorded consultations
- **Quality Assurance**: Analyze consultation completeness
- **Research**: Extract structured data from audio medical records

## ⚠️ Disclaimer

This tool is designed for research and educational purposes. It should not be used as the sole basis for clinical decision-making. Always verify automated outputs with qualified healthcare professionals.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 📧 Contact

For questions or collaboration opportunities, please open an issue on GitHub.

## 🙏 Acknowledgments

- OpenAI for the Whisper speech recognition model
- Hugging Face for transformer architectures and pre-trained models
- The medical NLP community for domain-specific models

---

**Note**: This repository contains notebooks and documentation. Sample data is not included due to privacy concerns. Please use your own medical audio datasets in compliance with HIPAA and local regulations.
