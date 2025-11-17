from flask import Flask, request, jsonify, render_template
import os
import uuid
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from utils.query_handler import setup_qa_system, ask_question
from utils.vector_store import setup_vector_store
from utils.pdf_processor import process_pdf

load_dotenv()

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "data", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Store QA system state so it can be rebuilt per-upload
qa_state = {"system": None, "source": None, "history": [], "collection": None}


def build_qa_system(pdf_path, source_name):
    collection_name = f"kb_{uuid.uuid4().hex}"
    chunks = process_pdf(pdf_path)
    vector_store = setup_vector_store(chunks, collection_name=collection_name)
    qa_state["system"] = setup_qa_system(vector_store)
    qa_state["source"] = source_name
    qa_state["history"] = []
    qa_state["collection"] = collection_name


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/status')
def status():
    return jsonify(
        {
            "initialized": qa_state["system"] is not None,
            "source": qa_state["source"],
            "history_length": len(qa_state["history"]),
            "collection": qa_state["collection"],
        }
    )


@app.route('/upload', methods=['POST'])
def upload_document():
    file = request.files.get("document")
    if file is None or file.filename == "":
        return jsonify({"error": "No file uploaded"}), 400

    filename = secure_filename(file.filename)
    if not filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported"}), 400

    save_path = os.path.join(UPLOAD_DIR, filename)
    file.save(save_path)

    try:
        build_qa_system(save_path, filename)
    except Exception as exc:
        # Reset state if initialization fails
        qa_state["system"] = None
        qa_state["source"] = None
        qa_state["history"] = []
        qa_state["collection"] = None
        app.logger.exception("Failed to process uploaded PDF")
        return jsonify({"error": f"Failed to process PDF: {exc}"}), 500

    return jsonify({"message": "Document processed successfully", "source": filename})

@app.route('/ask', methods=['POST'])
def ask():
    question = request.json.get('question')
    if not question:
        return jsonify({"error": "No question provided"}), 400
    if qa_state["system"] is None:
        return jsonify({"error": "Please upload a PDF before asking questions."}), 400

    history = qa_state["history"]
    answer = ask_question(qa_state["system"], question, history)
    history.append((question, answer))
    return jsonify({"question": question, "answer": answer})

if __name__ == '__main__':
    app.run(debug=True)