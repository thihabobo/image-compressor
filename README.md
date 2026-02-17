# Image Compressor / ပုံများကို ချုံ့သည့် ဆော့ဝဲ

A powerful and easy-to-use Image Compressor tool for Windows.  
ပုံများကို အရည်အသွေးမကျစေဘဲ ဖိုင်ဆိုဒ်ချုံ့ပေးနိုင်သော ဆော့ဝဲဖြစ်သည်။

## Features / ပါဝင်သော လုပ်ဆောင်ချက်များ
- **Compression**: Reduce image file size while maintaining quality.  
  ပုံအရည်အသွေးမကျဘဲ ဖိုင်ဆိုဒ်ကို လျှော့ချပေးခြင်း။
- **Format Conversion**: Convert images to JPEG, PNG, or WEBP.  
  ပုံများကို JPEG, PNG, WEBP ဖိုင်အမျိုးအစားများသို့ ပြောင်းလဲနိုင်ခြင်း။
- **Watermarking**: Add text or image watermarks to protect your content.  
  စာသား သို့မဟုတ် တံဆိပ် ရေစာ (Watermark) ထည့်သွင်းနိုင်ခြင်း။
- **Batch Processing**: Process multiple files or entire folders at once.  
  ပုံများစွာ သို့မဟုတ် ဖိုင်တွဲလိုက် တပြိုင်နက် လုပ်ဆောင်နိုင်ခြင်း။
- **Recursive Scan**: Automatically find images in subfolders.  
  ဖိုင်တွဲခွဲများထဲရှိ ပုံများကိုပါ ရှာဖွေလုပ်ဆောင်ပေးခြင်း။
- **Parallel Processing**: multi-threaded processing for speed.  
  မြန်ဆန်သွက်လက်စေရန် ပြိုင်တူလုပ်ဆောင်မှုစနစ် ပါဝင်ခြင်း။
- **Bilingual UI**: Switch between English and Myanmar languages.  
  အင်္ဂလိပ် နှင့် မြန်မာ နှစ်ဘာသာ အသုံးပြုနိုင်ခြင်း။

## How to Use / အသုံးပြုနည်း

1.  **Input**: Select an image file or a folder containing images.  
    ထည့်သွင်းမည့် ဖိုင် သို့မဟုတ် ဖိုင်တွဲကို ရွေးပါ။
2.  **Output**: Select a destination folder (Optional).  
    သိမ်းဆည်းမည့် နေရာကို ရွေးပါ (မရွေးလည်း ရသည်)။
3.  **Quality**: Adjust compression quality (1-100).  
    အရည်အသွေး ချိန်ညှိပါ (၁-၁၀၀)။
4.  **Settings**:
    - Choose Output Format (JPEG, PNG, WEBP).  
      ဖိုင်အမျိုးအစား ရွေးပါ (JPEG, PNG, WEBP)။
    - Enable "Recursive" to scan subfolders.  
      ဖိုင်တွဲခွဲများပါ ပါဝင်စေလိုလျှင် 'Recursive' ကို ရွေးပါ။
    - Enable "Parallel" for speed.  
      မြန်ဆန်လိုလျှင် 'Parallel' ကို ရွေးပါ။
5.  **Advanced**:
    - **Rename**: Batch rename files (e.g., `img_{n}`).  
      ဖိုင်အမည်များကို တပြိုင်နက် ပြောင်းလဲနိုင်သည်။
    - **Watermark**: Add text or image watermark.  
      ရေစာ ထည့်သွင်းနိုင်သည်။
6.  **Start**: Click "Start Processing".  
    "Start Processing" ကို နှိပ်၍ စတင်ပါ။

## Requirements / လိုအပ်ချက်များ
- Windows 10/11
- Python 3.x (Only if running from source / Source Code မှ Run လိုလျှင်သာ)

## Installation (Source Code)
1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/image-compressor.git
    cd image-compressor
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the app:
    ```bash
    python image_compressor_ui.py
    ```

## Build Executable / .exe ဖိုင် ထုတ်နည်း
To create a standalone `.exe` file:
`.exe` ဖိုင် ထုတ်လိုပါက -
```bash
build_exe.bat
```
The executable will be in the `dist` folder.  
ရရှိလာသော ဖိုင်သည် `dist` ဖိုင်တွဲထဲတွင် ရှိနေပါမည်။
