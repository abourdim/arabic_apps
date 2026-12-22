#!/usr/bin/env bash
set -euo pipefail

mkdir -p models/ar

echo "Downloading Piper Arabic model + config (ar_JO-kareem-medium)..."
wget -O models/ar/ar_JO-kareem-medium.onnx   "https://huggingface.co/rhasspy/piper-voices/resolve/main/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx"

wget -O models/ar/ar_JO-kareem-medium.onnx.json   "https://huggingface.co/rhasspy/piper-voices/resolve/main/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx.json"

echo "Done."
echo "Now run: python3 -m http.server 8000"
