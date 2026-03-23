# 🖼️ BLIP Image AI

A multimodal AI web application that performs image captioning and visual question answering using Salesforce's BLIP model, powered by HuggingFace Transformers and Gradio.

---

## 🚀 What It Does

**Image Captioning** — Upload any image and AI generates a natural language description:

```
Input:  [photo of a coffee maker]
Output: "a coffee maker sitting on a kitchen counter"
```

**Visual Question Answering** — Upload an image and ask questions about it:

```
Input:  [photo of a coffee maker] + "What is this?"
Output: "coffee maker"
```

---

## 🏗️ Architecture

```
Image + Question
      │
      ▼
BLIP Processor (tokenizes image + text)
      │
      ├──→ BlipForConditionalGeneration  (captioning)
      │
      └──→ BlipForQuestionAnswering      (VQA)
      │
      ▼
Gradio Web UI
```

---

## 🛠️ Tech Stack

- **Python 3.11**
- **HuggingFace Transformers** — BLIP model
- **PyTorch** — deep learning backend
- **Gradio** — web UI
- **Salesforce/blip-image-captioning-base** — captioning model
- **Salesforce/blip-vqa-base** — VQA model

---

## ⚙️ Installation

```bash
# Clone the repo
git clone git@github.com:cloudrishi/blip-image-ai.git
cd blip-image-ai

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🎯 Usage

```bash
python app.py
```

Open your browser at:

```
http://127.0.0.1:7860
```

### Image Captioning

1. Click the **Image Captioning** tab
2. Upload any image
3. Click **Generate Caption 🚀**

### Visual Question Answering

1. Click the **Visual Question Answering** tab
2. Upload an image
3. Type a question about the image
4. Click **Get Answer 🔍**

---

## 📁 Project Structure

```
blip-image-ai/
  ├── app.py            # Main application
  ├── requirements.txt  # Dependencies
  └── README.md
```

---

## 🔮 Roadmap

- [ ] Add image-to-text translation
- [ ] Support batch image processing
- [ ] Deploy to HuggingFace Spaces
- [ ] Add confidence scores to answers

---

## 👨‍💻 Author

**Rishi Pherwani**
Senior Technical Architect | Full Stack Engineer | AI/ML Enthusiast
[LinkedIn](https://linkedin.com/in/rishipherwani) • [GitHub](https://github.com/cloudrishi)
