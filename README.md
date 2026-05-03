<div align="center">
    <div style="background: linear-gradient(135deg, #6C5CE7 0%, #A29BFE 100%); padding: 40px; border-radius: 20px; margin-bottom: 25px; box-shadow: 0 10px 30px rgba(108, 92, 231, 0.3);">
        <h1 style="color: white; font-family: 'Inter', sans-serif; font-size: 3rem; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);">🤖 ChatBot AI</h1>
        <p style="color: rgba(255,255,255,0.9); font-size: 1.2rem; margin-top: 10px; font-weight: 500;">Next-Gen Intelligent PDF Assistant & RAG System</p>
    </div>
</div>

<div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #2D3436; max-width: 900px; margin: auto;">

<h2 style="border-bottom: 2px solid #6C5CE7; padding-bottom: 10px; color: #6C5CE7;">📝 Project Overview</h2>
<p>
    <b>ChatBot AI</b> is a high-performance Retrieval-Augmented Generation (RAG) system designed to transform how users interact with static PDF documents. By combining local semantic search with advanced Large Language Models, it enables users to have natural, grounded conversations with any PDF file.
</p>

<div style="display: flex; gap: 20px; margin-top: 20px; flex-wrap: wrap;">
    <div style="flex: 1; background: #FFF5F5; padding: 20px; border-radius: 15px; border-left: 5px solid #FF7675; min-width: 280px;">
        <h3 style="color: #D63031; margin-top: 0;">❌ The Problem</h3>
        <p>Traditional PDF reading is time-consuming and inefficient. Searching for specific data in large documents or research papers requires manual scrolling and keyword matching, which often fails to capture context.</p>
    </div>
    <div style="flex: 1; background: #F0FFF4; padding: 20px; border-radius: 15px; border-left: 5px solid #55E6C1; min-width: 280px;">
        <h3 style="color: #20BF6B; margin-top: 0;">✅ The Solution</h3>
        <p>ChatBot AI automates information retrieval. It indexes document contents into a vector space, performs semantic search to find relevant context, and uses Gemini AI to provide precise, human-like answers.</p>
    </div>
</div>

<h2 style="border-bottom: 2px solid #6C5CE7; padding-bottom: 10px; color: #6C5CE7; margin-top: 40px;">🚀 Features in Detail</h2>
<ul style="list-style: none; padding: 0;">
    <li style="background: white; padding: 15px; margin-bottom: 10px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border-left: 4px solid #6C5CE7;">
        ✨ <b>Instant Text Extraction:</b> Uses high-speed PyMuPDF to parse text while maintaining page structure.
    </li>
    <li style="background: white; padding: 15px; margin-bottom: 10px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border-left: 4px solid #6C5CE7;">
        🧠 <b>Semantic Search (RAG):</b> Powered by FAISS and <code>all-MiniLM-L6-v2</code> for context-aware retrieval.
    </li>
    <li style="background: white; padding: 15px; margin-bottom: 10px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border-left: 4px solid #6C5CE7;">
        ⚡ <b>Gemini 3.0 Integration:</b> Leverages the latest <code>gemini-3-flash-preview</code> for ultra-fast and accurate generation.
    </li>
    <li style="background: white; padding: 15px; margin-bottom: 10px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border-left: 4px solid #6C5CE7;">
        🎨 <b>Premium UI:</b> A modern, responsive interface built with Gradio 6.0, featuring custom CSS and smooth animations.
    </li>
</ul>

<h2 style="border-bottom: 2px solid #6C5CE7; padding-bottom: 10px; color: #6C5CE7; margin-top: 40px;">🛠️ Tech Stack</h2>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 15px;">
    <span style="background: #E0E7FF; color: #4338CA; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">Python 3.12</span>
    <span style="background: #FEF3C7; color: #92400E; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">Google Gemini SDK</span>
    <span style="background: #D1FAE5; color: #065F46; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">Gradio 6.0</span>
    <span style="background: #FCE7F3; color: #9D174D; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">FAISS (Vector DB)</span>
    <span style="background: #DBEAFE; color: #1E40AF; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">Sentence-Transformers</span>
    <span style="background: #F3E8FF; color: #6B21A8; padding: 8px 15px; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">PyMuPDF (Fitz)</span>
</div>

<h2 style="border-bottom: 2px solid #6C5CE7; padding-bottom: 10px; color: #6C5CE7; margin-top: 40px;">⚙️ Installation & Usage</h2>
<div style="background: #F8F9FA; padding: 20px; border-radius: 10px; border: 1px solid #E9ECEF;">
    <pre style="margin: 0; color: #2D3436;">
1. Install Dependencies:
   pip install -r requirements.txt

2. Run Application:
   python medibot.py

3. Open UI:
   Visit http://127.0.0.1:7860 in your browser.
    </pre>
</div>

<div style="margin-top: 50px; background: #F1F2F6; padding: 30px; border-radius: 20px; text-align: center;">
    <h3 style="color: #2F3542; margin-top: 0;">👨‍💻 Developer Profile</h3>
    <p style="font-size: 1.2rem; font-weight: 700; color: #6C5CE7; margin-bottom: 5px;">Ayush Verma</p>
    <p style="color: #747D8C; margin-top: 0;">BTech 1st Year | AI & Software Developer</p>
    <div style="margin-top: 15px;">
        <span style="background: white; padding: 10px 20px; border-radius: 30px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); font-weight: 600;">📍 Innovation & Excellence</span>
    </div>
</div>

</div>
