# Models Directory

This directory stores trained and fine-tuned models for the SOAP note generation pipeline.

## Directory Structure

```
models/
├── whisper/              # Cached Whisper models
├── medical-ner/          # Medical Named Entity Recognition models
├── soap-classifier/      # SOAP category classification models
└── checkpoints/          # Training checkpoints
```

## Pre-trained Models Used

### 1. OpenAI Whisper (Speech-to-Text)

**Model Variants**:
- `tiny`: 39M params, fastest, lowest accuracy
- `base`: 74M params, good balance (recommended for testing)
- `small`: 244M params, better accuracy
- `medium`: 769M params, high accuracy
- `large`: 1550M params, best accuracy, slowest

**Download**: Models are automatically downloaded on first use

```python
import whisper
model = whisper.load_model("base")  # Downloads if not cached
```

**Cache Location**: `~/.cache/whisper/`

### 2. Medical NER (Named Entity Recognition)

**Model**: `blaze999/Medical-NER`
- **Task**: Extract medical entities (symptoms, diagnoses, treatments, etc.)
- **Framework**: Hugging Face Transformers
- **Architecture**: BERT-based
- **Size**: ~420MB

**Usage**:
```python
from transformers import pipeline

ner = pipeline("ner", model="blaze999/Medical-NER")
entities = ner("Patient reports chest pain and nausea")
```

### 3. Medical Summarization

**Model**: `Falconsai/medical_summarization`
- **Task**: Summarize medical text
- **Framework**: Hugging Face Transformers
- **Architecture**: T5-based

## Custom Trained Models

After training custom models (see `notebooks/03_Model_Training.ipynb`), save them here:

### Saving a Model

```python
# After training
model.save_pretrained("./models/soap-classifier")
tokenizer.save_pretrained("./models/soap-classifier")
```

### Loading a Saved Model

```python
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model = AutoModelForSequenceClassification.from_pretrained("./models/soap-classifier")
tokenizer = AutoTokenizer.from_pretrained("./models/soap-classifier")
```

## Model Versioning

Use descriptive names for different versions:

```
models/
├── soap-classifier-v1.0/
├── soap-classifier-v1.1-improved/
└── soap-classifier-v2.0-multilabel/
```

## Model Files

Typical saved model structure:

```
soap-classifier/
├── config.json              # Model configuration
├── pytorch_model.bin        # Model weights
├── tokenizer_config.json    # Tokenizer configuration
├── vocab.txt               # Vocabulary
└── training_args.bin       # Training arguments
```

## Storage Considerations

- **Whisper models**: 39MB - 3GB depending on size
- **BERT-based NER**: ~400MB
- **Custom fine-tuned**: 200MB - 1GB typically
- **Checkpoints**: Can accumulate quickly

### Cleanup

Remove old checkpoints to save space:

```bash
# Keep only the 2 best checkpoints
rm -rf models/soap-classifier/checkpoint-*
```

## Model Performance

Document model performance in a `MODELS.md` file:

```markdown
| Model | Task | F1 Score | Precision | Recall | Date |
|-------|------|----------|-----------|--------|------|
| SOAP Classifier v1.0 | Multi-label | 0.87 | 0.89 | 0.85 | 2024-01 |
| SOAP Classifier v1.1 | Multi-label | 0.91 | 0.92 | 0.90 | 2024-02 |
```

## Deployment

For production deployment:

1. **Optimize for Inference**:
```python
# Convert to ONNX for faster inference
from transformers.onnx import export

export(
    preprocessor=tokenizer,
    model=model,
    config=config,
    opset=13,
    output=Path("models/soap-classifier.onnx")
)
```

2. **Model Quantization**:
```python
# 8-bit quantization
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(load_in_8bit=True)
model = AutoModelForSequenceClassification.from_pretrained(
    "models/soap-classifier",
    quantization_config=quantization_config
)
```

## Model Cards

Create a model card for each custom model:

```markdown
# Model Card: SOAP Classifier v1.0

## Model Description
- **Task**: Multi-label classification of medical text into SOAP categories
- **Architecture**: BERT-base fine-tuned
- **Training Data**: 10,000 medical consultations
- **Languages**: English

## Performance
- F1 Score: 0.87
- Precision: 0.89
- Recall: 0.85

## Limitations
- Trained on general medicine, may underperform on specialized domains
- English only
- Requires clean, structured input

## Usage
See EXAMPLES.md for usage instructions

## Citation
If you use this model, please cite: [paper reference]
```

## Hugging Face Hub

Optionally, upload models to Hugging Face:

```python
from huggingface_hub import HfApi

api = HfApi()
api.upload_folder(
    folder_path="models/soap-classifier",
    repo_id="yourusername/soap-classifier",
    repo_type="model"
)
```

## Notes

- This directory is excluded from git by default (models are large)
- Use Git LFS if you must version models
- Consider cloud storage (S3, GCS) for team sharing
- Document all model versions thoroughly

## Questions?

For model-related questions, open an issue on GitHub.
