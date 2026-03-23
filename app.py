import gradio as gr
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration, BlipForQuestionAnswering
from PIL import Image

print("Loading BLIP models...")

# Captioning model
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
caption_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

# VQA model
vqa_processor = BlipProcessor.from_pretrained("Salesforce/blip-vqa-base")
vqa_model = BlipForQuestionAnswering.from_pretrained("Salesforce/blip-vqa-base")

print("Models ready")

def caption_image(image):
    if image is None:
        return "⚠️ Please upload an image first!"
    inputs = processor(image, return_tensors="pt")
    output = caption_model.generate(**inputs, max_new_tokens=50)
    return processor.decode(output[0], skip_special_tokens=True)

def answer_question(image, question):
    if image is None:
        return "⚠️ Please upload an image first!"
    if not question or question.strip() == "":
        return "⚠️ Please enter a question!"
    inputs = vqa_processor(image, question, return_tensors="pt")
    with torch.no_grad():
        output = vqa_model.generate(**inputs, max_new_tokens=50)
    return vqa_processor.decode(output[0], skip_special_tokens=True)

with gr.Blocks(title="🏞️ BLIP Image AI") as demo:
    gr.Markdown("# 🏞️ BLIP Image AI")
    gr.Markdown("Upload an image to generate a caption or ask questions about it!")

    with gr.Tab("📝 Image Captioning"):
        with gr.Row():
            caption_input = gr.Image(type="pil", label="Upload Image")
            caption_output = gr.Textbox(label="Generated Caption")
        caption_btn = gr.Button("Generate Caption 🚀")
        caption_btn.click(caption_image, inputs=caption_input, outputs=caption_output)

    with gr.Tab("❓ Visual Question Answering"):
        with gr.Row():
            vqa_image = gr.Image(type="pil", label="Upload Image")
            with gr.Column():
                vqa_question = gr.Textbox(label="Ask a question about the image")
                vqa_answer = gr.Textbox(label="Answer")
        vqa_btn = gr.Button("Get Answer 🔍")
        vqa_btn.click(answer_question, inputs=[vqa_image, vqa_question], outputs=vqa_answer)

demo.launch()