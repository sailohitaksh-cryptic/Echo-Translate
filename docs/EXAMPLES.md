# Example Usage

This guide provides practical examples of using the Medical Audio SOAP Note Generation system.

## Quick Start Example

```python
from src.pipeline import SOAPPipeline

# Initialize the pipeline
pipeline = SOAPPipeline(whisper_model="base")

# Process a medical audio file
result = pipeline.process("consultation_audio.wav")

# Access the SOAP note components
print("Subjective:", result['subjective'])
print("Objective:", result['objective'])
print("Assessment:", result['assessment'])
print("Plan:", result['plan'])
```

## Command Line Usage

```bash
# Basic usage
python -m src.pipeline consultation_audio.wav

# Specify output file
python -m src.pipeline consultation_audio.wav --output soap_note.txt

# Use larger Whisper model for better accuracy
python -m src.pipeline consultation_audio.wav --model large
```

## Step-by-Step Workflow

### 1. Audio Preprocessing

```python
from pydub import AudioSegment

# Load and convert audio
audio = AudioSegment.from_file("consultation.mp3")
audio = audio.set_frame_rate(16000)  # Whisper expects 16kHz
audio.export("consultation_processed.wav", format="wav")
```

### 2. Transcription

```python
import whisper

# Load Whisper model
model = whisper.load_model("base")

# Transcribe audio
result = model.transcribe("consultation_processed.wav")
transcript = result["text"]

print(f"Transcript: {transcript}")
```

### 3. Entity Extraction

```python
from transformers import pipeline

# Load medical NER pipeline
ner_pipeline = pipeline(
    "ner",
    model="blaze999/Medical-NER",
    aggregation_strategy="simple"
)

# Extract entities
entities = ner_pipeline(transcript)

for entity in entities:
    print(f"{entity['word']}: {entity['entity_group']} ({entity['score']:.2f})")
```

### 4. SOAP Classification

```python
# Example classification logic (simplified)
soap_mapping = {
    'SYMPTOM': 'subjective',
    'SIGN': 'objective',
    'DIAGNOSIS': 'assessment',
    'TREATMENT': 'plan'
}

soap_note = {
    'subjective': [],
    'objective': [],
    'assessment': [],
    'plan': []
}

for entity in entities:
    category = soap_mapping.get(entity['entity_group'])
    if category:
        soap_note[category].append(entity['word'])

# Format output
for section, items in soap_note.items():
    print(f"\n{section.upper()}:")
    print(", ".join(items))
```

## Batch Processing

Process multiple audio files:

```python
import os
from pathlib import Path

pipeline = SOAPPipeline()

# Directory containing audio files
audio_dir = Path("./consultations")
output_dir = Path("./soap_notes")
output_dir.mkdir(exist_ok=True)

# Process all WAV files
for audio_file in audio_dir.glob("*.wav"):
    print(f"Processing {audio_file.name}...")
    
    result = pipeline.process(str(audio_file))
    
    # Save SOAP note
    output_file = output_dir / f"{audio_file.stem}_soap.txt"
    with open(output_file, 'w') as f:
        f.write(f"SUBJECTIVE:\n{result['subjective']}\n\n")
        f.write(f"OBJECTIVE:\n{result['objective']}\n\n")
        f.write(f"ASSESSMENT:\n{result['assessment']}\n\n")
        f.write(f"PLAN:\n{result['plan']}\n")
    
    print(f"Saved to {output_file}")
```

## Custom Model Training

Fine-tune for your specific medical domain:

```python
from transformers import Trainer, TrainingArguments
from datasets import load_dataset

# Load your custom dataset
dataset = load_dataset("your_dataset")

# Configure training
training_args = TrainingArguments(
    output_dir="./custom_model",
    evaluation_strategy="epoch",
    learning_rate=5e-5,
    per_device_train_batch_size=8,
    num_train_epochs=3,
)

# Initialize trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset["train"],
    eval_dataset=dataset["validation"],
)

# Train the model
trainer.train()

# Save for later use
trainer.save_model("./models/custom_soap_classifier")
```

## Integration with EHR Systems

Example Flask API for EHR integration:

```python
from flask import Flask, request, jsonify
from src.pipeline import SOAPPipeline

app = Flask(__name__)
pipeline = SOAPPipeline()

@app.route('/process_audio', methods=['POST'])
def process_audio():
    """API endpoint for processing medical audio."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    audio_file = request.files['file']
    
    # Save temporarily
    temp_path = f"/tmp/{audio_file.filename}"
    audio_file.save(temp_path)
    
    # Process
    try:
        result = pipeline.process(temp_path)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        os.remove(temp_path)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

## Real-time Processing

Stream audio for real-time transcription:

```python
import pyaudio
import whisper
import numpy as np

# Initialize audio stream
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000

p = pyaudio.PyAudio()
stream = p.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

model = whisper.load_model("base")

print("Recording... Press Ctrl+C to stop")

try:
    frames = []
    while True:
        data = stream.read(CHUNK)
        frames.append(np.frombuffer(data, dtype=np.int16))
        
        # Process every 5 seconds
        if len(frames) >= 5 * RATE / CHUNK:
            audio_data = np.concatenate(frames).astype(np.float32) / 32768.0
            result = model.transcribe(audio_data)
            print(f"Transcription: {result['text']}")
            frames = []
            
except KeyboardInterrupt:
    print("\nStopping...")
    stream.stop_stream()
    stream.close()
    p.terminate()
```

## Performance Optimization

Tips for faster processing:

```python
# 1. Use GPU acceleration
pipeline = SOAPPipeline(device="cuda")

# 2. Use smaller Whisper model for speed
pipeline = SOAPPipeline(whisper_model="tiny")  # Faster but less accurate

# 3. Process in batches
results = []
for audio_batch in batches:
    batch_results = [pipeline.process(audio) for audio in audio_batch]
    results.extend(batch_results)

# 4. Enable mixed precision
import torch
with torch.cuda.amp.autocast():
    result = pipeline.process("audio.wav")
```

## Error Handling

Robust error handling example:

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_process(audio_path):
    """Process audio with comprehensive error handling."""
    try:
        pipeline = SOAPPipeline()
        result = pipeline.process(audio_path)
        return result
    
    except FileNotFoundError:
        logger.error(f"Audio file not found: {audio_path}")
        return None
    
    except RuntimeError as e:
        logger.error(f"Model error: {e}")
        return None
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return None

# Usage
result = safe_process("consultation.wav")
if result:
    print("Processing successful!")
else:
    print("Processing failed. Check logs.")
```

## Export Formats

Export SOAP notes in various formats:

```python
import json
import csv

def export_json(result, output_path):
    """Export SOAP note as JSON."""
    with open(output_path, 'w') as f:
        json.dump(result, f, indent=2)

def export_csv(result, output_path):
    """Export SOAP note as CSV."""
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Section', 'Content'])
        for section in ['subjective', 'objective', 'assessment', 'plan']:
            writer.writerow([section.upper(), result[section]])

def export_markdown(result, output_path):
    """Export SOAP note as Markdown."""
    with open(output_path, 'w') as f:
        f.write("# SOAP Note\n\n")
        for section in ['subjective', 'objective', 'assessment', 'plan']:
            f.write(f"## {section.capitalize()}\n\n")
            f.write(f"{result[section]}\n\n")

# Usage
result = pipeline.process("audio.wav")
export_json(result, "soap_note.json")
export_csv(result, "soap_note.csv")
export_markdown(result, "soap_note.md")
```

## Additional Resources

- See `notebooks/` for detailed workflow demonstrations
- Check `docs/` for in-depth documentation
- Refer to `tests/` for unit test examples
