import os
import shutil
from PIL import Image
import subprocess
import sys

def create_dummy_image(path, size=(800, 600), color='red'):
    img = Image.new('RGB', size, color=color)
    img.save(path)

def test_single_file_compression():
    print("Testing single file compression...")
    input_file = "test_input.jpg"
    output_file = "test_output.jpg"
    
    create_dummy_image(input_file)
    
    # Run compressor
    cmd = [sys.executable, "image_compressor.py", input_file, "-o", output_file, "-q", "50", "-w", "400"]
    subprocess.check_call(cmd)
    
    if not os.path.exists(output_file):
        raise Exception("Output file not created")
        
    with Image.open(output_file) as img:
        print(f"Output size: {img.size}")
        if img.size[0] > 400:
             raise Exception("Image width not resized correctly")
             
    original_size = os.path.getsize(input_file)
    compressed_size = os.path.getsize(output_file)
    print(f"Original size: {original_size}, Compressed: {compressed_size}")
    
    if compressed_size >= original_size:
        print("Warning: Compressed size is not smaller (might happen for simple solid color images)")
    
    # Cleanup
    if os.path.exists(input_file): os.remove(input_file)
    if os.path.exists(output_file): os.remove(output_file)
    print("Single file test passed.")

def test_directory_processing():
    print("Testing directory processing...")
    input_dir = "test_input_dir"
    output_dir = "test_output_dir"
    
    if os.path.exists(input_dir): shutil.rmtree(input_dir)
    if os.path.exists(output_dir): shutil.rmtree(output_dir)
    
    os.makedirs(input_dir)
    os.makedirs(os.path.join(input_dir, "subdir"))
    
    create_dummy_image(os.path.join(input_dir, "img1.jpg"))
    create_dummy_image(os.path.join(input_dir, "subdir", "img2.jpg"))
    
    # Run compressor recursive
    cmd = [sys.executable, "image_compressor.py", input_dir, "-o", output_dir, "-r", "-q", "60"]
    subprocess.check_call(cmd)
    
    if not os.path.exists(os.path.join(output_dir, "img1.jpg")):
        raise Exception("Root image not processed")
        
    if not os.path.exists(os.path.join(output_dir, "subdir", "img2.jpg")):
        raise Exception("Subdir image not processed")
        
    print("Directory test passed.")
    
    # Cleanup
    shutil.rmtree(input_dir)
    shutil.rmtree(output_dir)

if __name__ == "__main__":
    try:
        test_single_file_compression()
        test_directory_processing()
        print("All tests passed!")
    except Exception as e:
        print(f"Test failed: {e}")
        sys.exit(1)
