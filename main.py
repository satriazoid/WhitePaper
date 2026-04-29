from flask import Flask, render_template_string, request, send_file
from utils.cleaner import clean_text
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
import io

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>White Paper System | Satria AR</title>
    <style>
        body { background-color: #ffffff; color: #000000; font-family: 'Inter', sans-serif; margin: 0; padding: 60px; }
        .wrapper { max-width: 800px; margin: auto; }
        
        h1 { font-size: 28px; font-weight: 700; border-bottom: 2px solid #000; padding-bottom: 10px; margin-bottom: 40px; text-transform: uppercase; }
        
        .field { margin-bottom: 25px; }
        label { display: block; font-size: 12px; font-weight: bold; text-transform: uppercase; margin-bottom: 8px; letter-spacing: 1px; }
        
        input[type="text"], textarea {
            width: 100%; border: 1px solid #000; padding: 12px; font-family: inherit; font-size: 15px; box-sizing: border-box; outline: none;
        }

        .section-item { border-left: 2px solid #000; padding-left: 20px; margin-bottom: 30px; position: relative; }
        .remove-btn { color: #ff0000; cursor: pointer; font-size: 11px; text-transform: uppercase; font-weight: bold; border: none; background: none; padding: 0; margin-bottom: 5px; }

        .btn-black { background: #000; color: #fff; border: none; padding: 15px 30px; font-weight: bold; cursor: pointer; text-transform: uppercase; width: 100%; font-size: 14px; transition: 0.2s; }
        .btn-black:hover { background: #333; }
        
        .btn-outline { background: #fff; color: #000; border: 1px solid #000; padding: 10px 20px; font-weight: bold; cursor: pointer; margin-bottom: 20px; font-size: 12px; }
        .btn-outline:hover { background: #f0f0f0; }

        .row { display: flex; gap: 20px; }
        .flex-1 { flex: 1; }
    </style>
</head>
<body>
    <div class="wrapper">
        <h1>White Paper Generator</h1>
        
        <form action="/download" method="POST">
            <div class="field">
                <label>Judul Dokumen</label>
                <input type="text" name="main_title" value="WHITE PAPER - Satria AR" required>
            </div>

            <div class="row">
                <div class="field flex-1">
                    <label>Penulis</label>
                    <input type="text" name="author" value="Satria Alfarizki">
                </div>
                <div class="field flex-1">
                    <label>Versi / Tahun</label>
                    <input type="text" name="version" value="v1.0 (2026)">
                </div>
            </div>

            <div id="sections">
                <div class="section-item">
                    <label>Judul Sub-Bab</label>
                    <input type="text" name="titles[]" value="Eksekutif Ringkasan (Executive Summary)">
                    <label style="margin-top:10px;">Konten</label>
                    <textarea name="contents[]" rows="5" placeholder="Paste konten bab di sini..."></textarea>
                </div>
            </div>

            <button type="button" class="btn-outline" onclick="addSection()">+ Tambah Bab</button>

            <div class="field" style="margin-top: 20px;">
                <label>Glosarium (Contoh: WaaS: Windows as a Service)</label>
                <textarea name="glosarium" rows="3" placeholder="Istilah: Definisi"></textarea>
            </div>

            <button type="submit" class="btn-black">Generate & Download Word (.docx)</button>
        </form>
    </div>

    <script>
        function addSection() {
            const container = document.getElementById('sections');
            const div = document.createElement('div');
            div.className = 'section-item';
            div.innerHTML = `
                <button type="button" class="remove-btn" onclick="this.parentElement.remove()">Hapus Bab</button>
                <label>Judul Sub-Bab</label>
                <input type="text" name="titles[]" placeholder="Contoh: 1. Pendahuluan">
                <label style="margin-top:10px;">Konten</label>
                <textarea name="contents[]" rows="5" placeholder="Paste konten bab di sini..."></textarea>
            `;
            container.appendChild(div);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/download', methods=['POST'])
def download():
    main_title = request.form.get('main_title')
    author = request.form.get('author')
    version = request.form.get('version')
    titles = request.form.getlist('titles[]')
    contents = request.form.getlist('contents[]')
    raw_glosarium = request.form.get('glosarium', '')

    doc = Document()
    
    # Judul Dokumen (Sesuai Struktur White Paper) [cite: 1, 2]
    header = doc.add_heading(main_title.upper(), 0)
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Metadata Penulis [cite: 3, 4, 5]
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta.add_run(f"Penyusun: {author} | Versi: {version}").italic = True

    # Perulangan Bab Dinamis [cite: 10, 19, 30]
    for t, c in zip(titles, contents):
        doc.add_heading(t, level=1)
        doc.add_paragraph(clean_text(c))

    # Glosarium Otomatis [cite: 50, 51]
    if raw_glosarium.strip():
        doc.add_page_break()
        doc.add_heading('GLOSARIUM', level=1)
        for line in raw_glosarium.split('\n'):
            if ':' in line:
                term, definition = line.split(':', 1)
                p = doc.add_paragraph()
                p.add_run(f"{term.strip()}: ").bold = True
                p.add_run(definition.strip())

    f = io.BytesIO()
    doc.save(f)
    f.seek(0)
    
    return send_file(f, as_attachment=True, download_name=f"{main_title.replace(' ', '_')}.docx")

if __name__ == '__main__':
    app.run(debug=True)