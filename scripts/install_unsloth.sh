#!/usr/bin/env bash
set -euo pipefail

python -m pip install -U pip

# Unsloth (install from GitHub)
pip install "unsloth @ git+https://github.com/unslothai/unsloth.git"

# Training stack
pip install -r requirements.txt

# Optional: Jupyter kernel
python -m ipykernel install --user --name godot-unsloth --display-name "Python (godot-unsloth)"

echo "Install done. If you are in Jupyter, restart the kernel."
