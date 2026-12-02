## Hi, I'm Khanh 👋

**AI Engineer at AHT (ArrowHiTech) · Computer Science student at Hanoi University of Industry · Hanoi, Vietnam**

I build AI systems that have to work on messy real data. Right now that means **document AI** (OCR for typed and handwritten Arabic, VLM fine-tuning), **speech** (diarization and speech-to-text), and **quantitative research** for crypto markets. I care about measuring things properly: fixed test sets, reproducible runs, and numbers that hold up out of sample.

---

### Featured work

| Project | What it is | Highlights |
|---|---|---|
| **[Arabic Document OCR](https://github.com/khanhkhmt/arabic-doc-ocr)** | OCR for typed and handwritten 1970s Arabic legal documents, built at AHT | LoRA-fine-tuned VLM reads handwriting at **93–95 %** character accuracy. A two-reader cross-check flags the words that need review. DOCX/HTML/JSON output. |
| **[QuantCard](https://quantcardlab.com)** | Alpha research platform for Binance USDT-M perpetuals (co-built) | Genetic search over formula alphas, cost- and funding-aware backtests, Deflated Sharpe / PBO validation, paper trader and exchange bot, live web product |
| **[OCR Bench](https://github.com/khanhkhmt/ocr-bench)** | Runs many OCR models on one test set with one scoring method | One process per model, GPU sharding, resumable runs, locked holdout. Used to choose the models for the OCR pipeline. |
| **[Speaker-Attributed STT](https://github.com/khanhkhmt/speaker-attributed-stt)** | "Who said what, and when", near real time | pyannote · faster-whisper · MossFormer2 · CAM++ voice registry; 300+ tests |
| **[HoaPhat RAG Chatbot](https://github.com/khanhkhmt/hoaphat-rag-chatbot)** | Q&A over steel products and financial reports | Hybrid BM25 + vector search, Vietnamese bi-encoder, cross-encoder reranking, query router; **92 %** on financial Q&A tests |
| **[FaceDetectAI](https://github.com/khanhkhmt/facedetect-ai)** | Face-recognition check-in with anti-spoofing | MTCNN · ArcFace · Silent-FAS, real-time WebSocket attendance |
| **[Voxora](https://github.com/khanhkhmt/voxora-tts)** | Text-to-speech platform built on VoxCPM (2B) | Voice design and cloning, Next.js + FastAPI, [live demo](https://voxora-1.vercel.app) |

🤗 Fine-tuned handwriting adapters: [khanh99/htr-baseer-nakba-ft](https://huggingface.co/khanh99/htr-baseer-nakba-ft)

### Tech I use

- **ML / AI:** PyTorch · Hugging Face Transformers · PEFT / LoRA · vision-language models · OCR / HTR · pyannote · Whisper · RAG · LangChain / LangGraph
- **Engineering:** Python · FastAPI · Docker · Linux / GPU servers · Kaggle / cloud GPUs · Git / CI · pytest
- **Data:** pandas · NumPy · Parquet · PostgreSQL · SQL Server

### Elsewhere

📫 nguyenquockhanh0909200513579@gmail.com
