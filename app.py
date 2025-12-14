import os
import uuid
import torch
import torchaudio
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from flasgger import Swagger
from werkzeug.utils import secure_filename
from pathlib import Path

from fireredtts2.fireredtts2 import FireRedTTS2
from gpu_manager import gpu_manager

app = Flask(__name__)
CORS(app)
swagger = Swagger(app)

UPLOAD_FOLDER = Path('outputs/uploads')
OUTPUT_FOLDER = Path('outputs/generated')
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

PRETRAINED_DIR = os.getenv('PRETRAINED_DIR', './pretrained_models/FireRedTTS2')
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'

def load_model():
    return FireRedTTS2(
        pretrained_dir=PRETRAINED_DIR,
        gen_type="dialogue",
        device=DEVICE,
        use_bf16=True
    )

@app.route('/health', methods=['GET'])
def health():
    """Health check
    ---
    tags:
      - System
    responses:
      200:
        description: Service is healthy
    """
    return jsonify({'status': 'ok', 'gpu': torch.cuda.is_available()})

@app.route('/api/gpu/status', methods=['GET'])
def gpu_status():
    """Get GPU status
    ---
    tags:
      - GPU
    responses:
      200:
        description: GPU status
    """
    return jsonify(gpu_manager.get_status())

@app.route('/api/gpu/offload', methods=['POST'])
def gpu_offload():
    """Force offload GPU
    ---
    tags:
      - GPU
    responses:
      200:
        description: GPU offloaded
    """
    gpu_manager.force_offload()
    return jsonify({'status': 'offloaded'})

@app.route('/api/generate/monologue', methods=['POST'])
def generate_monologue():
    """Generate monologue
    ---
    tags:
      - Generation
    parameters:
      - name: text
        in: formData
        type: string
        required: true
      - name: prompt_wav
        in: formData
        type: file
        required: false
      - name: prompt_text
        in: formData
        type: string
        required: false
      - name: temperature
        in: formData
        type: number
        default: 0.9
      - name: topk
        in: formData
        type: integer
        default: 30
    responses:
      200:
        description: Audio generated
    """
    try:
        text = request.form.get('text')
        temperature = float(request.form.get('temperature', 0.9))
        topk = int(request.form.get('topk', 30))
        
        model = gpu_manager.get_model(load_model)
        
        kwargs = {'text': text, 'temperature': temperature, 'topk': topk}
        
        if 'prompt_wav' in request.files:
            prompt_file = request.files['prompt_wav']
            prompt_path = UPLOAD_FOLDER / secure_filename(prompt_file.filename)
            prompt_file.save(prompt_path)
            kwargs['prompt_wav'] = str(prompt_path)
            kwargs['prompt_text'] = request.form.get('prompt_text', '')
        
        audio = model.generate_monologue(**kwargs)
        
        output_path = OUTPUT_FOLDER / f"{uuid.uuid4()}.wav"
        torchaudio.save(str(output_path), audio.cpu(), 24000)
        
        return send_file(output_path, mimetype='audio/wav')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate/dialogue', methods=['POST'])
def generate_dialogue():
    """Generate dialogue
    ---
    tags:
      - Generation
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            text_list:
              type: array
              items:
                type: string
            prompt_wav_list:
              type: array
              items:
                type: string
            prompt_text_list:
              type: array
              items:
                type: string
            temperature:
              type: number
              default: 0.9
            topk:
              type: integer
              default: 30
    responses:
      200:
        description: Audio generated
    """
    try:
        data = request.json
        text_list = data.get('text_list', [])
        prompt_wav_list = data.get('prompt_wav_list', [])
        prompt_text_list = data.get('prompt_text_list', [])
        temperature = data.get('temperature', 0.9)
        topk = data.get('topk', 30)
        
        model = gpu_manager.get_model(load_model)
        
        audio = model.generate_dialogue(
            text_list=text_list,
            prompt_wav_list=prompt_wav_list,
            prompt_text_list=prompt_text_list,
            temperature=temperature,
            topk=topk
        )
        
        output_path = OUTPUT_FOLDER / f"{uuid.uuid4()}.wav"
        torchaudio.save(str(output_path), audio, 24000)
        
        return send_file(output_path, mimetype='audio/wav')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    return jsonify({
        'service': 'FireRedTTS2',
        'version': '2.0',
        'endpoints': {
            'api_docs': '/apidocs',
            'health': '/health',
            'gpu_status': '/api/gpu/status'
        }
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 7860))
    print(f"🔥 FireRedTTS2 API 服务已启动")
    print(f"📚 API 文档: http://0.0.0.0:{port}/apidocs")
    app.run(host='0.0.0.0', port=port, debug=False)
