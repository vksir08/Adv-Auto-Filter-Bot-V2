[27-06-2026 21:32] 𝐕 𝐊: name: Publish to Hugging Face Space
on:
  push:
    branches: [main]

jobs:
  publish:
    runs-on: ubuntu-latest
    permissions:
      id-token: write # Required so the job can request an OIDC token from GitHub
      contents: read
    steps:
      - uses: actions/checkout@v4
      
      - name: Install the Hugging Face CLI
        run: curl -LsSf https://hf.co/cli/install.sh | sh
        
      - name: Push Code to Space
        env:
          # Replace YOUR_HF_USERNAME and YOUR_SPACE_NAME with your actual details
          HF_OIDC_RESOURCE: spaces/YOUR_HF_USERNAME/YOUR_SPACE_NAME
        run: hf upload spaces/YOUR_HF_USERNAME/YOUR_SPACE_NAME . --commit-message "Automated publish from GitHub Actions"
[27-06-2026 21:45] 𝐕 𝐊: from flask import Flask
from threading import Thread
import os

app = Flask('')

@app.route('/')
def home():
    return "Bot is running perfectly."

def run():
    # Hugging Face strictly requires port 7860
    app.run(host='0.0.0.0', port=7860)

def keep_alive():
    t = Thread(target=run)
    t.start()
