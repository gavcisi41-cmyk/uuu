from flask import Flask, render_template, request, redirect, send_from_directory
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

catalogs = []

@app.route('/')
def index():
    grouped = {}
    for cat in catalogs:
        firm = cat['firm']
        if firm not in grouped:
            grouped[firm] = []
        grouped[firm].append(cat)
    return render_template('index.html', grouped=grouped)

@app.route('/upload', methods=['POST'])
def upload():
    firm = request.form['firm']
    files = request.files.getlist('files')
    links = request.form.get('links', '').splitlines()

    for file in files:
        if file and file.filename:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            url = f"/uploads/{file.filename}"
            catalogs.append({'firm': firm, 'url': url, 'type': 'file', 'name': file.filename})

    for link in links:
        if link.strip():
            catalogs.append({'firm': firm, 'url': link.strip(), 'type': 'link', 'name': link.strip()})

    return redirect('/')

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)