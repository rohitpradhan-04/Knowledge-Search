# Knowledge Search Assistant

A web-based AI-powered document Q&A system that allows you to upload PDF documents and ask questions about their content. Built with Flask, LangChain, Google Gemini, and Qdrant vector database.

## Features

- 📄 **PDF Document Processing**: Upload and process PDF documents
- 🔍 **Semantic Search**: Uses vector embeddings for intelligent document retrieval
- 💬 **Conversational Q&A**: Ask questions in natural language and get context-aware answers
- 🧠 **AI-Powered**: Powered by Google Gemini 2.5 Flash model
- 🎨 **Modern UI**: Clean and intuitive web interface
- ⚡ **Fast Embeddings**: Uses FastEmbed for efficient CPU-based embeddings

## Tech Stack

- **Backend**: Flask (Python)
- **LLM**: Google Gemini 2.5 Flash (via LangChain)
- **Vector Store**: Qdrant (supports in-memory or remote server)
- **Embeddings**: FastEmbed (BAAI/bge-small-en-v1.5)
- **Document Processing**: LangChain (PyPDFLoader, RecursiveCharacterTextSplitter)
- **Frontend**: HTML, CSS, JavaScript

## Prerequisites

- Python 3.10 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))
- (Optional) Qdrant server for persistent storage

## Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd knowledge-search-assistant
   ```

2. **Create a virtual environment** (if not already created):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   
   # Optional: Qdrant configuration (defaults to in-memory)
   # QDRANT_URL=:memory:
   # QDRANT_API_KEY=your_qdrant_api_key
   # QDRANT_TIMEOUT=60
   # QDRANT_BATCH_SIZE=64
   ```

## Usage

1. **Start the Flask application**:
   ```bash
   python web_app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Upload a PDF document**:
   - Click "Select PDF document" and choose your PDF file
   - Click "Upload & Process" to process the document
   - Wait for the processing to complete

4. **Ask questions**:
   - Type your question in the input field
   - Click "Ask Question" or press Enter
   - Get AI-powered answers based on the document content

## Project Structure

```
knowledge-search-assistant/
├── app.py                 # Test/setup script
├── web_app.py            # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create this)
├── data/
│   └── uploads/          # Uploaded documents storage
├── templates/
│   └── index.html        # Web UI template
└── utils/
    ├── pdf_processor.py  # PDF processing utilities
    ├── query_handler.py  # Q&A system setup and handling
    └── vector_store.py   # Vector store configuration
```

## Configuration

The application can be configured via environment variables in `.env`:

- `GEMINI_API_KEY` (required): Your Google Gemini API key
- `QDRANT_URL` (optional): Qdrant server URL (default: `:memory:` for in-memory storage)
- `QDRANT_API_KEY` (optional): Qdrant API key for remote server
- `QDRANT_TIMEOUT` (optional): Request timeout in seconds (default: 60)
- `QDRANT_BATCH_SIZE` (optional): Batch size for vector operations (default: 64)

## How It Works

1. **Document Processing**:
   - PDF is loaded and split into chunks (1000 characters with 200 character overlap)
   - Text is normalized to remove excessive whitespace

2. **Vectorization**:
   - Each chunk is converted to embeddings using FastEmbed
   - Embeddings are stored in Qdrant vector database

3. **Question Answering**:
   - User question is processed through the conversational retrieval chain
   - Relevant document chunks are retrieved using semantic search
   - Google Gemini generates an answer based on the retrieved context
   - Conversation history is maintained for context-aware responses

## API Endpoints

- `GET /`: Main web interface
- `GET /status`: Check system status and loaded document
- `POST /upload`: Upload and process a PDF document
- `POST /ask`: Ask a question about the loaded document

## Testing Setup

Run the test script to verify your installation:

```bash
python app.py
```

This will check:
- ✅ All required imports
- ✅ Environment variables (GEMINI_API_KEY)
- ✅ Sample PDF file availability

## Troubleshooting

**Issue**: "GEMINI_API_KEY not found"
- **Solution**: Make sure you've created a `.env` file with your API key

**Issue**: "Failed to process PDF"
- **Solution**: Ensure the PDF file is valid and not corrupted

**Issue**: Import errors
- **Solution**: Make sure all dependencies are installed: `pip install -r requirements.txt`

**Issue**: Qdrant connection errors
- **Solution**: If using remote Qdrant, check your `QDRANT_URL` and `QDRANT_API_KEY` settings. For local testing, use `:memory:` mode.

## License

This project is open source and available for personal and educational use.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Built with [LangChain](https://www.langchain.com/)
- Powered by [Google Gemini](https://deepmind.google/technologies/gemini/)
- Vector storage by [Qdrant](https://qdrant.tech/)

