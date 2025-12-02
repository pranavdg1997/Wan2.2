import os
import sys
from huggingface_hub import snapshot_download

def main():
    model_id = "Wan-AI/Wan2.2-TI2V-5B"
    local_dir = "Wan2.2-TI2V-5B"
    
    print(f"Checking for model in {local_dir}...")
    if os.path.exists(local_dir) and os.listdir(local_dir):
        print(f"Model found in {local_dir}. Skipping download.")
        return

    print(f"Model not found. Downloading model {model_id} to {local_dir}...")
    try:
        snapshot_download(repo_id=model_id, local_dir=local_dir)
        print("Model download complete.")
    except Exception as e:
        print(f"Failed to download model: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
