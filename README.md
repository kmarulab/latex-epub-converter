# LaTeX to EPUB Converter

A local web application that converts LaTeX documents into high-fidelity EPUBs.

This tool uses the **ar5ivist** Docker image, overriding its default HTML5 output to generate standard EPUB files via the underlying `latexmlc` engine. This ensures superior handling of complex mathematical formulas (exported as accessible MathML) and deep semantic structure. It also automatically bundles all required images and assets directly into the `.epub` container.

![Engine](https://img.shields.io/badge/engine-LaTeXML-green.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Docker Required](https://img.shields.io/badge/docker-required-blue.svg)

## Features

* **Engineered for Math:** Generates native EPUBs with MathML, making equations readable and scalable on e-readers.
* **Project Support:** Upload a `.zip` of your entire LaTeX project; the backend automatically locates the `main.tex` and lets LaTeXML bundle your figures natively.
* **Smart CSS Injection:** Automatically injects custom CSS into the EPUB generation process to handle responsive image sizing and readable typography.
* **Zero-Install Frontend:** Runs via a lightweight Flask server; all heavy processing is isolated in Docker.

---

## Prerequisites

1.  **Git & Python 3.8+**
2.  **Docker Desktop** (must be running)
3.  **Docker Image:** You must have the `latexml/ar5ivist:2509.16` image available locally (it will pull automatically if not, but you can pull it manually via `docker pull latexml/ar5ivist:2509.16`).

---

## Installation

```bash
git clone [https://github.com/YOUR_USERNAME/latex-epub-converter.git](https://github.com/YOUR_USERNAME/latex-epub-converter.git)
cd latex-epub-converter
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate on Windows
pip install -r requirements.txt
```

---

## Usage

1.  **Start the Server:**
    ```bash
    python app.py
    ```
2.  **Go to:** `http://127.0.0.1:5000`
3.  **Convert:** Upload your `.tex` file or `.zip` project and wait for the compilation to finish.
