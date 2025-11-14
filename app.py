from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
import os
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'webp'}

# Pastikan direktori uploads ada
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('static/results', exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file yang diupload'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'File tidak dipilih'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Baca gambar
            with open(filepath, 'rb') as input_file:
                input_data = input_file.read()
            
            # Hapus background menggunakan rembg
            output_data = remove(input_data)
            
            # Simpan hasil
            result_filename = 'result_' + filename.rsplit('.', 1)[0] + '.png'
            result_path = os.path.join('static/results', result_filename)
            
            with open(result_path, 'wb') as output_file:
                output_file.write(output_data)
            
            return jsonify({
                'success': True,
                'original': f'/static/uploads/{filename}',
                'result': f'/static/results/{result_filename}',
                'message': 'Background berhasil dihapus!'
            })
        
        except Exception as e:
            return jsonify({'error': f'Error saat memproses gambar: {str(e)}'}), 500
    
    return jsonify({'error': 'Format file tidak didukung. Gunakan PNG, JPG, atau JPEG'}), 400

@app.route('/download/<filename>')
def download_file(filename):
    try:
        return send_file(f'static/results/{filename}', as_attachment=True)
    except Exception as e:
        return jsonify({'error': f'File tidak ditemukan: {str(e)}'}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


