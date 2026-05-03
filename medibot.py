import os
import fitz                          # PyMuPDF
import faiss                         # Vector DB
import numpy as np
import threading
from google import genai            # New Gemini SDK
import gradio as gr
from sentence_transformers import SentenceTransformer

# ============================================================
# CONFIGURATION
# ============================================================

# API Key - Using your provided key directly for simplicity
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyAMZHR64v0-LwuBhkseWj0NkC8BKS_ZEV8")

# Initialize Gemini Client
client = None
if GEMINI_API_KEY and GEMINI_API_KEY != "YOUR_GEMINI_API_KEY_HERE":
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        print("✅ Chatbot: Gemini AI initialized.")
    except Exception as e:
        print(f"❌ Chatbot: Failed to initialize Gemini: {e}")

# Load Embedding Model
print("⏳ Chatbot: Loading embedding model...")
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
print("✅ Chatbot: Embedding model ready.")

# Global state
vector_store = {"index": None, "chunks": [], "doc_name": ""}

# ============================================================
# CORE LOGIC
# ============================================================

def process_pdf(pdf_path):
    global vector_store
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    
    if not text.strip():
        return "❌ Error: Could not extract text."

    # Chunking
    paragraphs = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 20]
    chunks = paragraphs # Simple chunking for now
    
    # Embedding
    embeddings = embedding_model.encode(chunks, normalize_embeddings=True)
    embeddings = np.array(embeddings, dtype="float32")
    
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    
    vector_store["index"] = index
    vector_store["chunks"] = chunks
    vector_store["doc_name"] = os.path.basename(pdf_path)
    
    return f"✅ Success! Indexed {len(chunks)} sections from {vector_store['doc_name']}."

def generate_answer(query):
    if vector_store["index"] is None:
        return "⚠️ Please upload a PDF first."
    
    # Retrieve
    query_vec = embedding_model.encode([query], normalize_embeddings=True).astype("float32")
    scores, indices = vector_store["index"].search(query_vec, k=3)
    
    context = ""
    for idx in indices[0]:
        if idx != -1:
            context += f"\n---\n{vector_store['chunks'][idx]}"
    
    if not context:
        return "❌ No relevant information found."

    prompt = f"Answer strictly based on context:\n\nCONTEXT:{context}\n\nQUESTION: {query}\n\nANSWER:"
    
    try:
        response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
        return response.text
    except Exception as e:
        return f"❌ AI Error: {e}"

# ============================================================
# UI FUNCTIONS
# ============================================================

def chat_interface(message, history):
    # Gradio 4+ uses a list of dicts for history
    if vector_store["index"] is None:
        history.append({"role": "user", "content": message})
        history.append({"role": "assistant", "content": "⚠️ Please upload a PDF first!"})
        return history, ""

    history.append({"role": "user", "content": message})
    # Add a temporary placeholder
    history.append({"role": "assistant", "content": "Searching..."})
    
    # Generate answer
    ans = generate_answer(message)
    
    # Update the last message
    history[-1]["content"] = ans
    return history, ""

def upload_interface(file):
    if file is None:
        return "⚠️ No file uploaded."
    return process_pdf(file.name)

# ============================================================
# MODERN UI (GRADIO 6.0 COMPATIBLE)
# ============================================================

theme = gr.themes.Soft(
    primary_hue="indigo",
    secondary_hue="slate",
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
)

with gr.Blocks(title="ChatBot AI") as demo:
    gr.Markdown("# 🤖 ChatBot: Intelligent PDF Assistant")
    
    with gr.Row():
        with gr.Column(scale=1):
            file_input = gr.File(label="Step 1: Upload Any PDF", file_types=[".pdf"])
            upload_btn = gr.Button("Analyze PDF", variant="primary")
            status = gr.Textbox(label="Status", interactive=False)
            
        with gr.Column(scale=2):
            chatbot = gr.Chatbot(label="Step 2: Ask Questions", height=500)
            with gr.Row():
                msg = gr.Textbox(placeholder="Ask about the document...", scale=4, container=False)
                send = gr.Button("Ask", variant="primary", scale=1)
            clear = gr.Button("Clear Chat")

    # Bindings
    upload_btn.click(upload_interface, inputs=[file_input], outputs=[status])
    send.click(chat_interface, inputs=[msg, chatbot], outputs=[chatbot, msg])
    msg.submit(chat_interface, inputs=[msg, chatbot], outputs=[chatbot, msg])
    clear.click(lambda: [], None, chatbot)

if __name__ == "__main__":
    demo.launch(share=True, theme=theme)
