# Local Code Generator GUI (`AiCoder.py`)

Description
- A Tkinter GUI that uses a local Hugging Face text-generation model to generate code from a prompt and optionally execute it.

Files
- `AiCoder.py` – GUI app for prompt → code → run.

Dependencies
- `transformers` – model pipeline.
- `torch` – PyTorch backend for model inference.
- `tkinter` – standard Python GUI (usually included on Windows).

Setup
1. Create and activate a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements_AiCoder.txt
```

2. The first run may download the `Salesforce/codegen-350M-mono` model and its weights; ensure enough disk space and a working internet connection.

Run

```bash
python AiCoder.py
```

Security & Safety
- The app executes generated Python code directly with `exec()`. Only run it with trusted prompts and inspect generated code before execution.

Notes
- For better performance with larger models, consider installing CUDA-enabled `torch` or use smaller models.
