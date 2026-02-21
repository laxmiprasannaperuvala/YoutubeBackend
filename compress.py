from PIL import Image
import os

def compress_image(input_path, output_path, max_size_kb=200):
    max_size_bytes = max_size_kb * 1024
    
    img = Image.open(input_path)
    
    # Convert PNG to JPEG if needed (JPEG compresses better)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    
    quality = 95  # Start high
    img.save(output_path, format="JPEG", quality=quality)
    
    # Reduce quality until file size is below limit
    while os.path.getsize(output_path) > max_size_bytes and quality > 10:
        quality -= 5
        img.save(output_path, format="JPEG", quality=quality)
    
    final_size = os.path.getsize(output_path) / 1024
    print(f"Compressed successfully!")
    print(f"Final size: {final_size:.2f} KB")
    print(f"Final quality: {quality}")

# Example usage
compress_image("12.jpeg", "compressed.jpg", 50)