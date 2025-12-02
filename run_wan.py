import os
import sys
import subprocess
def main():
    # 1. Read Prompt
    prompt_file = "prompt.txt"
    if not os.path.exists(prompt_file):
        print(f"Error: {prompt_file} not found.")
        sys.exit(1)
    
    with open(prompt_file, "r", encoding="utf-8") as f:
        prompt = f.read().strip()
    
    if not prompt:
        print("Error: Prompt is empty.")
        sys.exit(1)
    
    print(f"Read prompt: {prompt}")

    # 2. Check Model
    # Allow overriding model dir via env var, default to local directory
    local_dir = os.getenv("WAN_MODEL_DIR", "Wan2.2-TI2V-5B")
    
    if not os.path.exists(local_dir) or not os.listdir(local_dir):
        print(f"Error: Model directory '{local_dir}' not found or empty.")
        print("Please mount the model directory to this path inside the container.")
        sys.exit(1)
    else:
        print(f"Model found in {local_dir}.")

    # 3. Run Generation
    # Using settings for 5B model on consumer GPU (e.g., RTX 3090)
    # --task ti2v-5B
    # --size 1280*704 (Standard for 5B model)
    # --offload_model True (Save VRAM)
    # --convert_model_dtype (Save VRAM/Performance)
    # --t5_cpu (Save VRAM)
    
    cmd = [
        sys.executable, "generate.py",
        "--task", "ti2v-5B",
        "--size", "1280*704",
        "--ckpt_dir", local_dir,
        "--offload_model", "True",
        "--convert_model_dtype",
        "--t5_cpu",
        "--prompt", prompt
    ]
    
    print("Starting generation...")
    print("Running command:", " ".join(cmd))
    
    try:
        subprocess.run(cmd, check=True)
        print("Generation complete!")
    except subprocess.CalledProcessError as e:
        print(f"Generation failed with error code {e.returncode}")
        sys.exit(e.returncode)

if __name__ == "__main__":
    main()
