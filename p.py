# pip install transformers torch
from transformers import pipeline

llm = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
out = llm("Explain gravity to a 13-year-old.", max_new_tokens=100)
print(out[0]["generated_text"])