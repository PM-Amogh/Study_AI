#!/usr/bin/env python3
import subprocess
import sys

def download_ollama_models():
    print("Downloading Ollama models...")
    models = ["llama2", "mistral"]
    
    for model in models:
        print(f"Downloading {model}...")
        try:
            subprocess.run(["ollama", "pull", model], check=True)
            print(f"{model} downloaded successfully")
        except subprocess.CalledProcessError as e:
            print(f"Error downloading {model}: {e}")
        except FileNotFoundError:
            print("Ollama not found. Please install Ollama first.")
            sys.exit(1)

def download_embedding_models():
    print("Embedding models are downloaded automatically on first use.")
    print("For sentence-transformers, it will be downloaded when first query is made.")

if __name__ == "__main__":
    download_ollama_models()
    download_embedding_models()
    print("All models ready!")