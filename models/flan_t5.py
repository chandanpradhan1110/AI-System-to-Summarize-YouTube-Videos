import torch 
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Check if a GPU is available to speed the things up and if not, use the CPU
device = "cuda" if torch.cuda.is_available() else "cpu"

model = "google/flan-t5-base"

# Load the tokenizer and model from Hugging Face's Transformers library
tokenizer = AutoTokenizer.from_pretrained(model)
# Load the model and move it to the appropriate device (GPU or CPU)
model = AutoModelForSeq2SeqLM.from_pretrained(model).to(device)
