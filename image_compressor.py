import os
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps
import concurrent.futures

def add_watermark(img, text=None, image_path=None, position='bottom-right', opacity=128):
    """Adds a watermark (text or image) to the given image."""
    base_width, base_height = img.size
    
    watermark_layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(watermark_layer)
    
    if text:
        # Simple text watermark
        try:
            # Try to use a standard font, fallback to default
            font_size = int(base_height * 0.05) # 5% of height
            font = ImageFont.truetype("arial.ttf", font_size)
        except IOError:
            font = ImageFont.load_default()
            
        # Calculate text size using getbbox
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Position
        margin = 20
        x = base_width - text_width - margin
        y = base_height - text_height - margin
        
        if position == 'bottom-left':
            x = margin
        elif position == 'top-left':
            x = margin
            y = margin
        elif position == 'top-right':
            x = base_width - text_width - margin
            y = margin
        elif position == 'center':
            x = (base_width - text_width) // 2
            y = (base_height - text_height) // 2
            
        # Draw text
        draw.text((x, y), text, font=font, fill=(255, 255, 255, opacity))

    elif image_path:
        try:
            wm_img = Image.open(image_path).convert("RGBA")
            # Resize watermark to reasonable size (e.g., 20% of base image)
            wm_width = int(base_width * 0.20)
            aspect_ratio = wm_img.width / wm_img.height
            wm_height = int(wm_width / aspect_ratio)
            wm_img = wm_img.resize((wm_width, wm_height), Image.Resampling.LANCZOS)
            
            # Position
            margin = 20
            x = base_width - wm_width - margin
            y = base_height - wm_height - margin
            
            if position == 'bottom-left':
                x = margin
            elif position == 'top-left':
                x = margin
                y = margin
            elif position == 'top-right':
                x = base_width - wm_width - margin
                y = margin
            elif position == 'center':
                x = (base_width - wm_width) // 2
                y = (base_height - wm_height) // 2
            
            # Adjust opacity
            if opacity < 255:
                # This is a bit complex for RGBA, simpler to just paste with mask if possible
                # But creating a transparent layer is safer
                 # Helper to adjust alpha
                r, g, b, alpha = wm_img.split()
                alpha = alpha.point(lambda p: p * (opacity / 255))
                wm_img = Image.merge("RGBA", (r, g, b, alpha))

            watermark_layer.paste(wm_img, (x, y), wm_img)
            
        except Exception as e:
            print(f"Error loading watermark image: {e}")

    return Image.alpha_composite(img.convert('RGBA'), watermark_layer).convert('RGB') # Convert back to RGB for saving (usually)

def compress_image(input_path, output_path, quality, max_width=None, max_height=None, output_format=None, watermark_text=None, watermark_image_path=None):
    try:
        with Image.open(input_path) as img:
            # Handle orientation for mobile photos
            img = ImageOps.exif_transpose(img)
            
            # Resize if needed
            if max_width or max_height:
                img.thumbnail((max_width if max_width else img.width, max_height if max_height else img.height))
            
            # Apply Watermark
            if watermark_text or watermark_image_path:
                img = add_watermark(img, text=watermark_text, image_path=watermark_image_path)
            
            # Determine output format
            if output_format and output_format != "Original":
                save_format = output_format
            else:
                save_format = img.format if img.format else 'JPEG'
            
            # Fix extension if format changed
            root, ext = os.path.splitext(output_path)
            if save_format == 'JPEG' and ext.lower() not in ['.jpg', '.jpeg']:
                output_path = root + ".jpg"
            elif save_format == 'PNG' and ext.lower() != '.png':
                output_path = root + ".png"
            elif save_format == 'WEBP' and ext.lower() != '.webp':
                output_path = root + ".webp"

            # Save
            if save_format == 'JPEG':
                img = img.convert("RGB") # JPEG doesn't support alpha
                img.save(output_path, quality=quality, optimize=True)
            elif save_format == 'PNG':
                img.save(output_path, optimize=True)
            elif save_format == 'WEBP':
                img.save(output_path, quality=quality, method=6)
            else:
                 img.save(output_path, quality=quality)
                 
            print(f"Processed: {input_path} -> {output_path}")
            
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

def process_directory(input_dir, output_dir, quality, width, height, recursive, output_format=None, watermark_text=None, watermark_image_path=None, rename_format=None, parallel=True):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    abs_output_dir = os.path.abspath(output_dir)
    tasks = []
    
    file_counter = 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=4 if parallel else 1) as executor:
        for root, dirs, files in os.walk(input_dir):
            if not recursive and root != input_dir:
                continue
                
            # Skip output dir if inside input
            if os.path.abspath(root).startswith(abs_output_dir):
                 continue

            rel_path = os.path.relpath(root, input_dir)
            current_output_dir = os.path.join(output_dir, rel_path)
            
            if not os.path.exists(current_output_dir):
                os.makedirs(current_output_dir)
                
            for file in files:
                if file.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp', '.tiff')):
                    input_path = os.path.join(root, file)
                    
                    # Determine Output Filename
                    if rename_format:
                        name, ext = os.path.splitext(file)
                        # Basic templating: {n} -> numbering, {name} -> original name
                        new_name = rename_format.replace("{n}", f"{file_counter:03d}").replace("{name}", name)
                        output_filename = new_name + ext # Keep extension (will be fixed in compress_image if format changes)
                        file_counter += 1
                    else:
                        output_filename = file

                    output_path = os.path.join(current_output_dir, output_filename)
                    
                    tasks.append(executor.submit(compress_image, input_path, output_path, quality, width, height, output_format, watermark_text, watermark_image_path))

        # Wait for all
        for task in concurrent.futures.as_completed(tasks):
            pass # exceptions are printed in compress_image

def main():
    parser = argparse.ArgumentParser(description="Image Compression Tool")
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("-o", "--output", help="Output file or directory")
    parser.add_argument("-q", "--quality", type=int, default=85, help="Quality (1-100)")
    parser.add_argument("-w", "--width", type=int, help="Max width")
    parser.add_argument("-ht", "--height", type=int, help="Max height")
    parser.add_argument("-r", "--recursive", action="store_true", help="Recursive")
    parser.add_argument("-f", "--format", choices=["Original", "JPEG", "PNG", "WEBP"], default="Original", help="Output format")
    parser.add_argument("-wt", "--watermark_text", help="Watermark Text")
    parser.add_argument("-wi", "--watermark_image", help="Watermark Image Path")
    parser.add_argument("-rf", "--rename_format", help="Rename format (e.g., 'img_{n}')")
    parser.add_argument("-np", "--no_parallel", action="store_true", help="Disable parallel processing")

    args = parser.parse_args()

    if os.path.isfile(args.input):
        output = args.output if args.output else "compressed_" + os.path.basename(args.input)
        compress_image(args.input, output, args.quality, args.width, args.height, args.format, args.watermark_text, args.watermark_image)
    elif os.path.isdir(args.input):
        output = args.output if args.output else os.path.join(args.input, "compressed")
        process_directory(args.input, output, args.quality, args.width, args.height, args.recursive, args.format, args.watermark_text, args.watermark_image, args.rename_format, not args.no_parallel)
    else:
        print("Invalid input path")

if __name__ == "__main__":
    main()
