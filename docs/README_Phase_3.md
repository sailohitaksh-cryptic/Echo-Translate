# README: Phase 3 - Model Training and Fine-tuning

## Overview

This phase focuses on fine-tuning pre-trained transformer models for medical NLP tasks, including text summarization, classification, and sequence-to-sequence generation. The workflow demonstrates best practices for training, evaluation, and deployment of custom medical language models.

---

## Objectives

1. **Model Selection**: Choose appropriate pre-trained models for medical domain tasks
2. **Data Preparation**: Tokenize and prepare datasets for transformer training
3. **Training Configuration**: Set up training arguments, optimizers, and schedulers
4. **Model Fine-tuning**: Train models on domain-specific medical data
5. **Evaluation**: Assess model performance using relevant metrics
6. **Model Persistence**: Save and version trained models for deployment

---

## Workflow

### 1. Model Initialization

Select and load pre-trained models from Hugging Face:

```python
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("t5-base")
model = AutoModelForSeq2SeqLM.from_pretrained("t5-base")
```

**Recommended Models for Medical Tasks**:
- **Summarization**: `Falconsai/medical_summarization`, `t5-base`
- **Classification**: `bert-base-uncased`, `BioBERT`
- **Entity Recognition**: `blaze999/Medical-NER`

### 2. Data Preprocessing

Prepare datasets with proper tokenization:

```python
def preprocess_function(examples):
    inputs = tokenizer(
        examples["input"],
        max_length=512,
        truncation=True,
        padding="max_length"
    )
    
    targets = tokenizer(
        examples["output"],
        max_length=128,
        truncation=True,
        padding="max_length"
    )
    
    inputs["labels"] = targets["input_ids"]
    return inputs

# Apply preprocessing
tokenized_datasets = dataset.map(preprocess_function, batched=True)
```

### 3. Training Configuration

Configure training parameters using `TrainingArguments`:

```python
from transformers import TrainingArguments

training_args = TrainingArguments(
    output_dir="./models/medical-t5",
    evaluation_strategy="epoch",
    learning_rate=5e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    num_train_epochs=3,
    weight_decay=0.01,
    save_total_limit=2,
    logging_dir="./logs",
    logging_steps=100,
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    fp16=True,  # Mixed precision training
    gradient_accumulation_steps=2
)
```

**Key Parameters**:
- `learning_rate`: Controls training speed (typical: 1e-5 to 5e-5)
- `batch_size`: Depends on GPU memory (8-32 typical)
- `num_train_epochs`: Usually 3-5 for fine-tuning
- `fp16`: Enable for faster training on modern GPUs

### 4. Custom Metrics

Define evaluation metrics for model performance:

```python
from sklearn.metrics import precision_recall_fscore_support, accuracy_score
import numpy as np

def compute_metrics(pred):
    """Calculate precision, recall, F1, and accuracy."""
    logits = pred.predictions
    labels = pred.label_ids
    
    # Get predicted class
    predictions = np.argmax(logits, axis=-1)
    
    # Flatten if needed
    predictions = predictions.flatten()
    labels = labels.flatten()
    
    # Remove padding tokens (-100)
    mask = labels != -100
    predictions = predictions[mask]
    labels = labels[mask]
    
    # Calculate metrics
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, predictions, average="weighted"
    )
    accuracy = accuracy_score(labels, predictions)
    
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "accuracy": accuracy
    }
```

### 5. Training Execution

Train the model using the `Trainer` class:

```python
from transformers import Trainer

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"],
    eval_dataset=tokenized_datasets["validation"],
    tokenizer=tokenizer,
    compute_metrics=compute_metrics
)

# Start training
trainer.train()

# Evaluate on test set
results = trainer.evaluate(tokenized_datasets["test"])
print(f"Test Results: {results}")
```

### 6. Model Saving and Versioning

Save trained models for deployment:

```python
# Save model and tokenizer
model.save_pretrained("./models/medical-soap-classifier")
tokenizer.save_pretrained("./models/medical-soap-classifier")

# Load later for inference
from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="./models/medical-soap-classifier"
)
```

---

## Evaluation Metrics

### For Classification Tasks:
- **Precision**: Proportion of correct positive predictions
- **Recall**: Proportion of actual positives correctly identified
- **F1 Score**: Harmonic mean of precision and recall
- **Accuracy**: Overall correct predictions

### For Generation Tasks:
- **BLEU Score**: N-gram overlap between generated and reference text
- **ROUGE Score**: Recall-oriented metric for summarization
- **Perplexity**: Model's uncertainty in predictions (lower is better)

---

## Training Best Practices

### 1. Learning Rate Scheduling
Use learning rate warmup and decay:
```python
from transformers import get_linear_schedule_with_warmup

scheduler = get_linear_schedule_with_warmup(
    optimizer,
    num_warmup_steps=500,
    num_training_steps=total_steps
)
```

### 2. Gradient Accumulation
For effective larger batch sizes on limited GPU:
```python
gradient_accumulation_steps=4  # Effective batch = 8 * 4 = 32
```

### 3. Mixed Precision Training
Faster training with minimal accuracy loss:
```python
fp16=True  # Requires CUDA-capable GPU
```

### 4. Early Stopping
Prevent overfitting:
```python
from transformers import EarlyStoppingCallback

trainer = Trainer(
    # ... other args
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)]
)
```

---

## Hyperparameter Tuning

Use Optuna or Ray Tune for automated hyperparameter search:

```python
def model_init():
    return AutoModelForSeq2SeqLM.from_pretrained("t5-base")

# Define hyperparameter search space
def hp_space(trial):
    return {
        "learning_rate": trial.suggest_float("learning_rate", 1e-5, 5e-5, log=True),
        "num_train_epochs": trial.suggest_int("num_train_epochs", 3, 5),
        "per_device_train_batch_size": trial.suggest_categorical("per_device_train_batch_size", [4, 8, 16])
    }

# Run hyperparameter search
best_trial = trainer.hyperparameter_search(
    hp_space=hp_space,
    n_trials=10,
    direction="maximize"
)
```

---

## Common Issues and Solutions

### Out of Memory (OOM)
**Solutions**:
- Reduce batch size
- Enable gradient accumulation
- Use gradient checkpointing
- Switch to smaller model

### Slow Training
**Solutions**:
- Enable fp16 mixed precision
- Reduce sequence length
- Use DataLoader with multiple workers
- Utilize distributed training

### Poor Performance
**Solutions**:
- Increase training epochs
- Adjust learning rate
- Try different model architectures
- Collect more training data
- Use data augmentation

---

## Advanced Techniques

### 1. Distributed Training
For multi-GPU setups:
```python
# Run with: python -m torch.distributed.launch --nproc_per_node=4 train.py
training_args = TrainingArguments(
    # ... other args
    local_rank=-1,  # Set automatically
)
```

### 2. Model Quantization
Reduce model size for deployment:
```python
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_8bit=True,
    llm_int8_threshold=6.0
)
```

### 3. LoRA Fine-tuning
Parameter-efficient fine-tuning:
```python
from peft import get_peft_model, LoraConfig

lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q", "v"],
    lora_dropout=0.05
)

model = get_peft_model(model, lora_config)
```

---

## Outputs

1. **Trained Models**: Fine-tuned checkpoints in `./models/`
2. **Training Logs**: TensorBoard logs in `./logs/`
3. **Evaluation Metrics**: JSON files with performance metrics
4. **Model Cards**: Documentation for model usage

---

## Model Deployment

### Local Inference
```python
from transformers import pipeline

pipe = pipeline("summarization", model="./models/medical-soap-classifier")
result = pipe("Patient reports chest pain and shortness of breath...")
print(result)
```

### API Deployment
Use FastAPI or Flask to serve models:
```python
from fastapi import FastAPI
from transformers import pipeline

app = FastAPI()
classifier = pipeline("text-classification", model="./models/medical-soap-classifier")

@app.post("/classify")
def classify_text(text: str):
    return classifier(text)
```

---

## Future Enhancements

- [ ] Implement curriculum learning strategies
- [ ] Add multi-task learning for SOAP classification
- [ ] Integrate active learning for data efficiency
- [ ] Deploy models with ONNX for faster inference
- [ ] Implement model versioning with MLflow

---

## Summary

This phase provides a comprehensive framework for training and fine-tuning medical NLP models. It covers data preparation, training configuration, evaluation, and deployment, enabling researchers to build high-quality, domain-specific language models for healthcare applications.
