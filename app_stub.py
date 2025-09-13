# app_stub.py - Aplicación stub para clasificación de imágenes
# Versión simplificada que no requiere dependencias pesadas de ML

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    """
    Endpoint stub que simula clasificación de imágenes
    En un entorno real, aquí iría el modelo de ML
    """
    if 'img' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['img']
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400
    
    # Simulación de clasificación (stub)
    # En lugar del modelo real, devolvemos una respuesta simulada
    prediction = {
        'message': 'Image received and processed (STUB VERSION)',
        'filename': file.filename,
        'predicted_class': 'dog',  # Clasificación simulada
        'confidence': 0.95,
        'note': 'This is a stub version for AKS deployment demonstration'
    }
    
    return jsonify(prediction)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'version': 'stub'})

@app.route('/', methods=['GET'])
def home():
    """Root endpoint"""
    return jsonify({
        'service': 'Image Classifier (Stub)',
        'version': '1.0-stub',
        'endpoints': {
            '/predict': 'POST - Upload image for classification',
            '/health': 'GET - Health check'
        }
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
