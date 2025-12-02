# Docker Setup Instructions for Wan2.2

This guide provides instructions for setting up and running Wan2.2 using Docker.

## Prerequisites

*   **Docker Desktop**: Ensure Docker Desktop is installed and running on your Windows machine.
*   **NVIDIA GPU**: A GPU with CUDA support is required.
*   **NVIDIA Container Toolkit**: Ensure your Docker installation supports NVIDIA GPUs. (Usually included with Docker Desktop for Windows).

## Quick Start (Windows)

We provide batch scripts to simplify the process.

1.  **Download Models**:
    Run the Python script to download the required models to your local machine.
    ```cmd
    python download_models.py
    ```

2.  **Build the Docker Image**:
    Run the build script to create the `wan2.2-container` image.
    ```cmd
    build_container.bat
    ```

3.  **Run the Container**:
    Run the container with GPU support and model mounting.
    ```cmd
    run_with_models.bat
    ```

## Manual Setup

If you prefer to run the commands manually or are on a different OS, follow these steps.

### 1. Download Models

The container expects the models to be available. Download them locally first:

```bash
python download_models.py
```
This will download the `Wan2.2-TI2V-5B` model to the current directory.

### 2. Build the Image

Build the Docker image using the provided `Dockerfile`.

```bash
docker build -t wan2.2-container .
```

### 3. Run the Container

Run the container, mounting the model directory and enabling GPU access.

**Windows (Command Prompt):**
```cmd
docker run --gpus all -v "%cd%\Wan2.2-TI2V-5B:/app/Wan2.2-TI2V-5B" -v "%cd%\prompt.txt:/app/prompt.txt" -it wan2.2-container
```

**Linux/Mac:**
```bash
docker run --gpus all -v "$(pwd)/Wan2.2-TI2V-5B:/app/Wan2.2-TI2V-5B" -v "$(pwd)/prompt.txt:/app/prompt.txt" -it wan2.2-container
```

## Usage

The container is configured to read the prompt from `prompt.txt`.

1.  **Edit Prompt**:
    Modify the `prompt.txt` file in the root directory with your desired text prompt.

2.  **Run**:
    Execute the container.
    *   **Option A (Rebuild)**: If you use `run_with_models.bat`, you must rebuild the image (`build_container.bat`) after changing `prompt.txt` for changes to take effect.
    *   **Option B (Mount)**: Use the manual `docker run` command and add `-v "%cd%\prompt.txt:/app/prompt.txt"` to mount the local prompt file.

## Troubleshooting

*   **GPU not found**: Ensure you passed `--gpus all` to the `docker run` command and that your Docker Desktop is configured to use the WSL 2 backend with GPU support.
*   **Model not found**: Ensure the volume mount (`-v`) correctly points to the directory where you downloaded the models.
