# Traditional RAG ChatBot 🤖

An AI-powered file assistant that enables users to upload documents and ask questions about their content using Retrieval-Augmented Generation (RAG) with Flask, LangChain, and Groq's LLM.

## Features

✨ **Document Processing**
- Support for multiple file formats: PDF, TXT, DOC, DOCX, CSV, JSON
- Automatic document loading and parsing
- Intelligent chunking with configurable overlap

🔍 **Vector Search & Embeddings**
- FAISS (Facebook AI Similarity Search) for efficient vector storage
- SentenceTransformer embeddings (`all-MiniLM-L6-v2`)
- Persistent vector index storage

🤖 **AI-Powered Responses**
- Groq LLM (`llama-3.1-8b-instant`) for context-aware answers
- Retrieval-augmented generation for accurate information
- Source-based summarization

💻 **User-Friendly Interface**
- Flask web application
- Drag-and-drop file upload
- Real-time chat interface
- Responsive design with separated CSS/JS

## Project Structure

```
TraditionalRagChatBot/
├── app.py                    # Flask application entry point
├── Data_loader.py            # Document loading utilities
├── vector_store.py           # FAISS vector store management
├── search.py                 # RAG search and summarization
├── embedding.py              # Embedding generation
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (GROQ_API_KEY)
├── static/
│   ├── css/
│   │   └── index.css         # Application styling
│   └── js/
│       └── index.js          # Frontend logic
├── templates/
│   └── index.html            # Main HTML template
├── uploads/                  # User uploaded files
├── faiss_store/              # Vector store persistence
│   ├── faiss.index
│   └── metadata.pk1
└── data/                     # Sample data directory
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Setup Steps

1. **Clone or navigate to the project directory**
```bash
cd TraditionalRagChatBot
```

2. **Create a virtual environment**
```bash
python -m venv venv
```

3. **Activate the virtual environment**

On Windows:
```bash
.\venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Set up environment variables**
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get your Groq API key from [Groq Console](https://console.groq.com)

## Usage

### Running the Application

1. **Start the Flask server**
```bash
python app.py
```

2. **Open your browser**
Navigate to `http://127.0.0.1:5000`

3. **Upload a document**
- Click or drag-and-drop a file onto the drop zone
- Supported formats: PDF, TXT, DOC, DOCX, CSV, JSON
- Click "Upload File" to process

4. **Ask questions**
- Type your question in the chat input
- Click "Send" or press Enter
- Get AI-powered answers based on your document

## API Endpoints

### `GET /`
Returns the main HTML interface

### `POST /upload`
Uploads and processes a document
- **Request**: `multipart/form-data` with file
- **Response**: 
  ```json
  {
    "message": "File uploaded successfully",
    "filename": "document.pdf"
  }
  ```

### `POST /chat`
Sends a query and receives an AI response
- **Request**:
  ```json
  {
    "message": "What is this document about?"
  }
  ```
- **Response**:
  ```json
  {
    "response": "Based on the document..."
  }
  ```

## Configuration

### Document Processing
Modify these parameters in `app.py`:
- `chunk_size`: Size of document chunks (default: 2000)
- `chunk_overlap`: Overlap between chunks (default: 500)
- `embedding_model`: Model for embeddings (default: `all-MiniLM-L6-v2`)

### Search Parameters
Modify `top_k` parameter in `app.py` line 57:
- `top_k`: Number of relevant chunks to retrieve (default: 5)

### Groq Model
Change the model in `search.py` line 21:
- Current: `llama-3.1-8b-instant`
- Available models: Check Groq documentation

## Dependencies

| Package | Purpose |
|---------|---------|
| Flask | Web framework |
| LangChain | LLM orchestration |
| Groq | LLM API |
| FAISS | Vector search |
| SentenceTransformers | Embeddings |
| PyPDF | PDF processing |
| python-dotenv | Environment variables |
| Werkzeug | Security utilities |

For complete list, see `requirements.txt`

## Troubleshooting

### "FAISS index not found"
- This is normal on first run. Upload a document to build the index.

### "No module named 'werkzeug'"
```bash
pip install werkzeug
```

### "GROQ_API_KEY not found"
- Ensure `.env` file exists in the project root
- Verify the key is correctly set

### File upload fails
- Check file format is in allowed extensions
- Ensure uploads folder has write permissions
- Verify file is not corrupted

### Chat returns generic response
- Ensure a document has been uploaded first
- Check that the FAISS vector store was created successfully
- Verify your Groq API key is valid

## Performance Tips

1. **Chunk Size**: Larger chunks (2000-3000) for context, smaller (500-1000) for precision
2. **Overlap**: Higher overlap improves continuity but increases processing time
3. **top_k**: Lower values (3-5) are faster, higher values (10+) more thorough
4. **Embeddings**: `all-MiniLM-L6-v2` is fast; use `all-mpnet-base-v2` for better quality

## Security Notes

- Never commit `.env` file with API keys
- Validate file uploads on both client and server
- Use `secure_filename()` for uploaded files
- Implement rate limiting for production use
- Consider adding authentication for multi-user scenarios

## Future Enhancements

- [ ] Support for more document formats (XLSX, PPTX, HTML)
- [ ] Multi-document querying
- [ ] Chat history persistence
- [ ] User authentication
- [ ] Document preview
- [ ] Advanced search filters
- [ ] Citation tracking
- [ ] Batch processing

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review error messages in the terminal
3. Verify all dependencies are installed
4. Ensure `.env` file is properly configured

---

**Made with ❤️ for AI-powered document Q&A**
