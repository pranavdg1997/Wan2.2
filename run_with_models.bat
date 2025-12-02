@echo off
set IMAGE_NAME=wan2.2-container
set MODEL_DIR=%~dp0Wan2.2-TI2V-5B

if not exist "%MODEL_DIR%" (
    echo Model directory not found at %MODEL_DIR%
    echo Please run "python download_models.py" first.
    exit /b 1
)

echo Mounting models from %MODEL_DIR%
docker run --gpus all -v "%MODEL_DIR%:/app/Wan2.2-TI2V-5B" -it %IMAGE_NAME%
