from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image
import torch

# تحميل النموذج
processor = TrOCRProcessor.from_pretrained("anuashok/ocr-captcha-v3")
model = VisionEncoderDecoderModel.from_pretrained("anuashok/ocr-captcha-v3")

def solve_captcha(image_path: str) -> str:
    """
    Input: path to captcha image
    Output: string of captcha text
    """
    image = Image.open(image_path).convert("RGB")
    pixel_values = processor(images=image, return_tensors="pt").pixel_values
    output_ids = model.generate(pixel_values)
    text = processor.batch_decode(output_ids, skip_special_tokens=True)[0]
    return text