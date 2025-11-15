#!/bin/bash

echo "[INFO] Updating system packages..."
sudo apt update
sudo apt upgrade -y

echo "[INFO] Installing Python and dependencies..."
sudo apt install -y \
    python3 python3-pip python3-venv python3-dev \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev \
    libjpeg-dev libpng-dev libfreetype6-dev


echo "[INFO] Creating Python virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

echo "[INFO] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[SUCCESS] Setup complete!"
echo "Run the example with: ./run.sh"
