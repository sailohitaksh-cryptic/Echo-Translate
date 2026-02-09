# Notebooks

This directory contains Jupyter notebooks demonstrating the complete SOAP note generation pipeline.

## Notebooks Overview

### 01_Speech_Detection.ipynb
**Speech Detection and Transcription**

Demonstrates the audio preprocessing and speech-to-text conversion workflow:
- Audio format conversion and normalization
- Noise reduction and audio enhancement
- Intelligent audio segmentation
- Whisper-based transcription
- Transcript cleaning and post-processing

**Key Outputs**: Denoised audio files, high-quality transcriptions

---

### 02_Medical_SOAP_Detection.ipynb
**Medical Entity Recognition and SOAP Classification**

Shows the NLP pipeline for structuring medical text:
- Medical Named Entity Recognition (NER)
- SOAP category classification
- Entity-to-category mapping
- Structured data aggregation

**Models Used**:
- `blaze999/Medical-NER` - Medical entity extraction
- `Falconsai/medical_summarization` - Clinical text summarization

**Key Outputs**: SOAP-categorized entities (S_entities.csv, O_entities.csv, A_entities.csv, P_entities.csv)

---

### 03_Model_Training.ipynb
**Model Fine-tuning and Evaluation**

Demonstrates fine-tuning transformer models for medical NLP tasks:
- Dataset preparation and tokenization
- Training configuration and hyperparameters
- Model evaluation with precision, recall, F1
- Model saving and deployment

**Key Outputs**: Fine-tuned models, evaluation metrics

---

## Running the Notebooks

```bash
# Start Jupyter
jupyter notebook

# Or use JupyterLab
jupyter lab
```

Then navigate to the desired notebook and run cells sequentially.

## Prerequisites

Ensure you have installed all dependencies:
```bash
pip install -r ../requirements.txt
python -m spacy download en_core_web_sm
```

## Data Requirements

The notebooks expect audio data in standard formats (WAV, MP3, FLAC). Due to privacy regulations:
- Sample data is NOT included in this repository
- Use your own medical audio datasets
- Ensure compliance with HIPAA and local regulations

## GPU Recommendations

For optimal performance:
- **Speech Detection**: GPU recommended for faster Whisper inference
- **SOAP Classification**: GPU beneficial but not required
- **Model Training**: GPU strongly recommended

## Notebook Execution Order

For first-time users, execute notebooks in order:
1. Start with 01_Speech_Detection.ipynb to understand audio processing
2. Move to 02_Medical_SOAP_Detection.ipynb for entity extraction
3. Explore 03_Model_Training.ipynb for model customization

## Expected Runtime

On a modern GPU:
- Speech Detection: ~30 seconds per minute of audio
- SOAP Classification: ~5 seconds per transcript
- Model Training: Varies (30 min - 2 hours depending on dataset)

## Troubleshooting

**Out of Memory Errors**: 
- Reduce batch sizes in training
- Use smaller Whisper model ('tiny' or 'base')

**Slow Transcription**:
- Ensure CUDA is properly installed
- Check GPU availability: `torch.cuda.is_available()`

**Import Errors**:
- Verify all dependencies are installed
- Check Python version (3.8+)

## Further Reading

- [OpenAI Whisper Documentation](https://github.com/openai/whisper)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Medical NER Models](https://huggingface.co/blaze999/Medical-NER)
