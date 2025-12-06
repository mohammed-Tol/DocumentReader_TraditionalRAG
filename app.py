from flask import Flask, request, jsonify, render_template
import os
from werkzeug.utils import secure_filename
from Data_loader import Load_document
from vector_store import VectorStore
from search import RAGSearch

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx', 'csv', 'json'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    files = [f for f in os.listdir(UPLOAD_FOLDER) if os.path.isfile(os.path.join(UPLOAD_FOLDER, f))]
    if file.filename in files:
        return jsonify({'error': 'File already exists'}), 400
    

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        documents = Load_document(filepath)
        vector_store = VectorStore(persist_directory="faiss_store", embedding_model="all-MiniLM-L6-v2", chunk_size=2000, chunk_overlap=500)
        vector_store.build_document(documents)
        return jsonify({'message': 'File uploaded successfully1', 'filename': filename}), 200
    
    else:
        return jsonify({'error': 'File type not allowed'}), 400
    
@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    search_engine = RAGSearch(persist_directory="faiss_store", embedding_model="all-MiniLM-L6-v2", chunk_size=2000, chunk_overlap=500)
    response = search_engine.search_and_summarize(user_message, top_k=5)
    return jsonify({'response': f"You said: {user_message}. Here is the response: {response}"}), 200

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)