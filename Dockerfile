# Use PyTorch base image with CUDA support
FROM pytorch/pytorch:2.4.0-cuda12.1-cudnn9-devel

# Set environment variables to avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    ffmpeg \
    libgl1 \
    ninja-build \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Set CUDA architecture list for building extensions
ENV TORCH_CUDA_ARCH_LIST="8.0;8.6;8.9;9.0"

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
# Install flash_attn separately or ensure it's compatible with the base image's CUDA version
# The base image has torch 2.4.0, so we install dependencies compatible with it.
# Pre-install numpy to ensure it's available for build scripts
RUN pip install --no-cache-dir numpy>=1.23.5,<2
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir huggingface_hub


# Copy the rest of the application code
COPY . .

# Set the entrypoint to run the wrapper script
RUN ["python", "download_models.py"]
ENTRYPOINT ["python", "run_wan.py"]
