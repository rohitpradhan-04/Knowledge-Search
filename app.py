# test_setup.py
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    print("🔧 Testing imports...")
    try:
        from langchain_community.document_loaders import PyPDFLoader
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        from langchain_community.embeddings import HuggingFaceEmbeddings
        from langchain_community.vectorstores import Qdrant
        from langchain_google_genai import GoogleGenerativeAI
        from langchain_classic.chains.retrieval_qa.base import RetrievalQA
        import google.generativeai as genai
        print("✅ All imports successful!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_environment():
    print("\n🔑 Testing environment...")
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('GEMINI_API_KEY')
    if api_key:
        print("✅ GEMINI_API_KEY found")
        return True
    else:
        print("❌ GEMINI_API_KEY not found in .env file")
        return False

def test_pdf():
    print("\n📄 Testing PDF...")
    pdf_path = "data/document.pdf"
    if os.path.exists(pdf_path):
        print(f"✅ PDF found: {pdf_path}")
        return True
    else:
        print(f"❌ PDF not found: {pdf_path}")
        print("💡 Please add your PDF file to the 'data' directory")
        return False

if __name__ == "__main__":
    print("🚀 Running setup tests...")
    imports_ok = test_imports()
    env_ok = test_environment()
    pdf_ok = test_pdf()
    
    if all([imports_ok, env_ok, pdf_ok]):
        print("\n🎉 All tests passed! You can run: python app.py")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")