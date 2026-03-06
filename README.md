# LaTeXML EPUB Converter

A local web application that converts LaTeX documents into high-fidelity EPUBs.

Unlike generic converters, this tool uses the **LaTeXML** engine (the same powerful engine used by arXiv's **ar5ivist** project). This ensures superior handling of:
* Complex mathematical formulas (exported as accessible MathML).
* Deep semantic structure (macros, theorems, cross-references).
* Academic citation linking.

![Engine](https://img.shields.io/badge/engine-LaTeXML-green.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Docker Required](https://img.shields.io/badge/docker-required-blue.svg)

## Features

* **Engineered for Math:** Uses `latexmlc` to generate native EPUBs with MathML, making equations readable and scalable on e-readers.
* **Project Support:** Upload a `.zip` of your entire LaTeX project; the backend automatically locates the `main.tex` and bundles your figures correctly.
* **Zero-Install Frontend:** Runs via a lightweight Flask server; all heavy processing is isolated in Docker.

---

## Installation

### 1. Clone & Setup
```bash
git clone [https://github.com/kmarulab/latex-epub-converter.git](https://github.com/kmarulab/latex-epub-converter.git)
cd latex-epub-converter
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate on Windows
pip install -r requirements.txt
```

### 2. Pull the LaTeXML Image
We use the official image which includes the EPUB generation tools.
```bash
docker pull latexml/latexml:latest
```

---

## Usage

1.  **Start the Server:**
    ```bash
    python app.py
    ```
2.  **Go to:** `http://127.0.0.1:5000`
3.  **Convert:**
    * Upload your `.tex` file or `.zip` project.
    * Wait for LaTeXML to compile (this mimics a full LaTeX compilation, so it takes a moment).
    * Download your `.epub`.