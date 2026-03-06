import os
import subprocess
import tempfile
import zipfile
import shutil
from flask import Flask, render_template, request, send_file, jsonify

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max upload

def run_latexml_epub(work_dir, input_file, output_file="output.epub"):
    """
    Runs the latexml/ar5ivist container but overrides the entrypoint
    to generate an EPUB instead of HTML5.
    """
    command = [
        "docker", "run", "--rm",
        "--entrypoint", "latexmlc",                   # Bypass the hardcoded HTML5 entrypoint
        "-v", f"{os.path.abspath(work_dir)}:/docdir", 
        "-w", "/docdir",
        "--user", f"{os.getuid()}:{os.getgid()}",     
        "latexml/ar5ivist:2509.16",                   
        "--dest", output_file,                        # Define output filename
        "--format", "epub",                           # Explicitly request EPUB format
        input_file                                    # Target TeX file
    ]
    
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr + "\n" + e.stdout

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert/single', methods=['POST'])
def convert_single():
    if 'tex_file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['tex_file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if not file.filename.endswith('.tex'):
        return jsonify({"error": "Must be a .tex file"}), 400

    temp_dir = tempfile.mkdtemp()
    input_path = os.path.join(temp_dir, "main.tex")
    file.save(input_path)

    success, msg = run_latexml_epub(temp_dir, "main.tex")

    if success:
        epub_path = os.path.join(temp_dir, "output.epub")
        if os.path.exists(epub_path):
            return send_file(epub_path, as_attachment=True, download_name="document.epub")
    
    shutil.rmtree(temp_dir, ignore_errors=True)
    return jsonify({"error": "Conversion failed", "details": msg}), 500

@app.route('/convert/project', methods=['POST'])
def convert_project():
    if 'project_zip' not in request.files:
        return jsonify({"error": "No zip file uploaded"}), 400
    
    file = request.files['project_zip']
    if not file.filename.endswith('.zip'):
        return jsonify({"error": "Must be a .zip file"}), 400

    temp_dir = tempfile.mkdtemp()
    zip_path = os.path.join(temp_dir, "project.zip")
    file.save(zip_path)

    extract_dir = os.path.join(temp_dir, "extracted")
    os.makedirs(extract_dir, exist_ok=True)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

    main_tex = None
    work_dir = extract_dir
    
    for root, dirs, files in os.walk(extract_dir):
        for f in files:
            if f.endswith('.tex'):
                p = os.path.join(root, f)
                with open(p, 'r', encoding='utf-8', errors='ignore') as t:
                    if r'\documentclass' in t.read():
                        main_tex = f
                        work_dir = root
                        break
        if main_tex:
            break

    if not main_tex:
        shutil.rmtree(temp_dir)
        return jsonify({"error": "Could not find a main .tex file with \\documentclass."}), 400

    success, msg = run_latexml_epub(work_dir, main_tex)

    if success:
        epub_path = os.path.join(work_dir, "output.epub")
        if os.path.exists(epub_path):
            return send_file(epub_path, as_attachment=True, download_name="project.epub")
    
    shutil.rmtree(temp_dir, ignore_errors=True)
    return jsonify({"error": "Conversion failed", "details": msg}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)