import customtkinter as ctk
import os
import threading
from tkinter import filedialog
from image_compressor import compress_image, process_directory

ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class ImageCompressorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Image Compressor")
        self.geometry("700x650")
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        self.lang = "en" # Default language
        
        self.translations = {
            "en": {
                "title": "Image Compressor",
                "input_label": "Input:",
                "input_placeholder": "Select file or directory",
                "output_label": "Output:",
                "output_placeholder": "Select output directory",
                "browse_file": "File",
                "browse_folder": "Folder",
                "browse_output": "Browse",
                "quality_label": "Quality",
                "format_label": "Format:",
                "max_width": "Max Width",
                "max_height": "Max Height",
                "recursive": "Recursive",
                "parallel": "Parallel",
                "rename_check": "Rename:",
                "rename_placeholder": "Pattern (e.g. img_{n})",
                "wm_text_check": "Watermark Text:",
                "wm_text_placeholder": "Watermark Text",
                "wm_img_check": "Watermark Image:",
                "wm_img_placeholder": "Image Path",
                "start_btn": "Start Processing",
                "error_input": "Error: Please select input.",
                "error_output": "Error: Please select output.",
                "log_start": "Starting processing...",
                "log_file_saved": "Compressed file saved to:",
                "log_dir_saved": "Directory processed. Saved to:",
                "log_invalid": "Error: Invalid input path.",
                "log_done": "Done!",
                "lang_switch": "Language / ဘာသာစကား",
                "help_title": "How to Use",
                "help_text": """How to Use:

1. Input: Select an image file or a folder containing images.
2. Output: Select a destination folder (Optional).
3. Quality: Adjust compression quality (1-100). Lower means smaller size.
4. Format: Convert to JPEG, PNG, or WEBP (WEBP is recommended for web).
5. Advanced:
   - Rename: Batch rename files (e.g. photo_{n}).
   - Watermark: Add text or logo to your images.
6. Click 'Start Processing'.

Tips:
- Enable 'Parallel' for faster batch processing.
- 'Recursive' scan includes subfolders."""
            },
            "mm": {
                "title": "ပုံများကို ချုံ့သည့် ဆော့ဝဲ",
                "input_label": "ထည့်သွင်းမည့် ဖိုင်/ဖိုင်တွဲ:",
                "input_placeholder": "ဖိုင် သို့မဟုတ် ဖိုင်တွဲ ရွေးပါ",
                "output_label": "ထုတ်ယူမည့် နေရာ:",
                "output_placeholder": "သိမ်းဆည်းမည့် နေရာ ရွေးပါ",
                "browse_file": "ဖိုင်",
                "browse_folder": "ဖိုင်တွဲ",
                "browse_output": "ရွေးရန်",
                "quality_label": "အရည်အသွေး",
                "format_label": "ဖိုင်အမျိုးအစား:",
                "max_width": "အကျယ် (အများဆုံး)",
                "max_height": "အမြင့် (အများဆုံး)",
                "recursive": "ဖိုင်တွဲခွဲများပါ ထည့်သွင်းရန်",
                "parallel": "ပြိုင်တူ လုပ်ဆောင်ရန်",
                "rename_check": "အမည်ပြောင်းရန်:",
                "rename_placeholder": "ပုံစံ (ဥပမာ - img_{n})",
                "wm_text_check": "စာသား ရေစာ:",
                "wm_text_placeholder": "ရေစာ စာသား",
                "wm_img_check": "ပုံ ရေစာ:",
                "wm_img_placeholder": "ပုံ လမ်းကြောင်း",
                "start_btn": "စတင် လုပ်ဆောင်မည်",
                "error_input": "မှားယွင်းမှု - ထည့်သွင်းမည့် ဖိုင်/ဖိုင်တွဲ ရွေးပေးပါ။",
                "error_output": "မှားယွင်းမှု - သိမ်းဆည်းမည့် နေရာ ရွေးပေးပါ။",
                "log_start": "လုပ်ဆောင်နေပါပြီ...",
                "log_file_saved": "ဖိုင် သိမ်းဆည်းလိုက်ပါပြီ:",
                "log_dir_saved": "ဖိုင်တွဲကို လုပ်ဆောင်ပြီးပါပြီ။ သိမ်းဆည်းလိုက်ပါပြီ:",
                "log_invalid": "မှားယွင်းမှု - လမ်းကြောင်း မမှန်ကန်ပါ။",
                "log_done": "ပြီးဆုံးပါပြီ!",
                "lang_switch": "Language / ဘာသာစကား",
                "help_title": "အသုံးပြုနည်း",
                "help_text": """အသုံးပြုနည်း -

၁။ ထည့်သွင်းမည့် ဖိုင် သို့မဟုတ် ဖိုင်တွဲကို ရွေးပါ။
၂။ သိမ်းဆည်းမည့် နေရာကို ရွေးပါ (မရွေးလည်း ရသည်)။
၃။ အရည်အသွေး ချိန်ညှိပါ (၁-၁၀၀)။ နံပါတ်နည်းလေ ဖိုင်ဆိုဒ်သေးလေ ဖြစ်သည်။
၄။ ဖိုင်အမျိုးအစား ရွေးပါ (JPEG, PNG, WEBP)။ WEBP သည် ဖိုင်ဆိုဒ် အသေးဆုံးဖြစ်သည်။
၅။ အခြား လုပ်ဆောင်ချက်များ -
   - အမည်ပြောင်းရန် - ဖိုင်များကို တပြိုင်နက် နာမည်ပြောင်းနိုင်သည်။ (ဥပမာ photo_{n})
   - ရေစာ - ပုံများပေါ်တွင် စာသား သို့မဟုတ် တံဆိပ် ထည့်နိုင်သည်။
၆။ "စတင် လုပ်ဆောင်မည်" ကို နှိပ်ပါ။

အကြံပြုချက် -
- ပုံများစွာ လုပ်ဆောင်လျှင် 'ပြိုင်တူ လုပ်ဆောင်ရန်' ကို အမှန်ခြစ်ထားပါ။
- ဖိုင်တွဲအောက်ရှိ ဖိုင်တွဲခွဲများပါ ပါဝင်စေလိုလျှင် 'ဖိုင်တွဲခွဲများပါ ထည့်သွင်းရန်' ကို ရွေးပါ။"""
            }
        }

        # Language Switcher Frame (Top Right)
        self.lang_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.lang_frame.grid(row=0, column=0, padx=20, pady=(10, 0), sticky="e")
        
        self.help_btn = ctk.CTkButton(self.lang_frame, text="?", width=30, command=self.show_help)
        self.help_btn.pack(side="left", padx=5)

        self.lang_var = ctk.StringVar(value="ENG")
        self.lang_switch = ctk.CTkSegmentedButton(self.lang_frame, values=["ENG", "MM"], command=self.change_language, variable=self.lang_var)
        self.lang_switch.pack(side="left")

        # Input Selection
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, padx=20, pady=5, sticky="ew")
        self.input_frame.grid_columnconfigure(1, weight=1)

        self.input_label = ctk.CTkLabel(self.input_frame, text=self.t("input_label"))
        self.input_label.grid(row=0, column=0, padx=10, pady=10)

        self.input_entry = ctk.CTkEntry(self.input_frame, placeholder_text=self.t("input_placeholder"))
        self.input_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.browse_file_btn = ctk.CTkButton(self.input_frame, text=self.t("browse_file"), width=60, command=self.browse_file)
        self.browse_file_btn.grid(row=0, column=2, padx=5, pady=10)
        
        self.browse_dir_btn = ctk.CTkButton(self.input_frame, text=self.t("browse_folder"), width=60, command=self.browse_folder)
        self.browse_dir_btn.grid(row=0, column=3, padx=5, pady=10)

        # Output Selection
        self.output_frame = ctk.CTkFrame(self)
        self.output_frame.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        self.output_frame.grid_columnconfigure(1, weight=1)

        self.output_label = ctk.CTkLabel(self.output_frame, text=self.t("output_label"))
        self.output_label.grid(row=0, column=0, padx=10, pady=10)

        self.output_entry = ctk.CTkEntry(self.output_frame, placeholder_text=self.t("output_placeholder"))
        self.output_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.browse_out_btn = ctk.CTkButton(self.output_frame, text=self.t("browse_output"), width=80, command=self.browse_output)
        self.browse_out_btn.grid(row=0, column=2, padx=10, pady=10)

        # Settings
        self.settings_frame = ctk.CTkFrame(self)
        self.settings_frame.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        self.settings_frame.grid_columnconfigure((1, 3), weight=1)

        self.quality_label = ctk.CTkLabel(self.settings_frame, text=f"{self.t('quality_label')} (85):")
        self.quality_label.grid(row=0, column=0, padx=10, pady=5)
        
        self.quality_slider = ctk.CTkSlider(self.settings_frame, from_=1, to=100, number_of_steps=99, command=self.update_quality_label)
        self.quality_slider.set(85)
        self.quality_slider.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        
        self.format_label = ctk.CTkLabel(self.settings_frame, text=self.t("format_label"))
        self.format_label.grid(row=0, column=2, padx=10, pady=5)
        
        self.format_var = ctk.StringVar(value="Original")
        self.format_menu = ctk.CTkOptionMenu(self.settings_frame, values=["Original", "JPEG", "PNG", "WEBP"], variable=self.format_var)
        self.format_menu.grid(row=0, column=3, padx=10, pady=5)

        self.width_entry = ctk.CTkEntry(self.settings_frame, placeholder_text=self.t("max_width"))
        self.width_entry.grid(row=1, column=0, padx=10, pady=5)

        self.height_entry = ctk.CTkEntry(self.settings_frame, placeholder_text=self.t("max_height"))
        self.height_entry.grid(row=1, column=1, padx=10, pady=5)
        
        self.recursive_var = ctk.BooleanVar(value=False)
        self.recursive_check = ctk.CTkCheckBox(self.settings_frame, text=self.t("recursive"), variable=self.recursive_var)
        self.recursive_check.grid(row=1, column=2, padx=10, pady=5)

        self.parallel_var = ctk.BooleanVar(value=True)
        self.parallel_check = ctk.CTkCheckBox(self.settings_frame, text=self.t("parallel"), variable=self.parallel_var)
        self.parallel_check.grid(row=1, column=3, padx=10, pady=5)

        # Advanced Features (Key/Watermark/Rename)
        self.adv_frame = ctk.CTkFrame(self)
        self.adv_frame.grid(row=4, column=0, padx=20, pady=5, sticky="ew")
        self.adv_frame.grid_columnconfigure(1, weight=1)

        # Rename
        self.rename_var = ctk.BooleanVar(value=False)
        self.rename_check = ctk.CTkCheckBox(self.adv_frame, text=self.t("rename_check"), variable=self.rename_var, command=self.toggle_rename)
        self.rename_check.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        self.rename_entry = ctk.CTkEntry(self.adv_frame, placeholder_text=self.t("rename_placeholder"))
        self.rename_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        self.rename_entry.configure(state="disabled")

        # Watermark Text
        self.wm_text_var = ctk.BooleanVar(value=False)
        self.wm_text_check = ctk.CTkCheckBox(self.adv_frame, text=self.t("wm_text_check"), variable=self.wm_text_var, command=self.toggle_wm_text)
        self.wm_text_check.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        
        self.wm_text_entry = ctk.CTkEntry(self.adv_frame, placeholder_text=self.t("wm_text_placeholder"))
        self.wm_text_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.wm_text_entry.configure(state="disabled")
        
        # Watermark Image
        self.wm_img_var = ctk.BooleanVar(value=False)
        self.wm_img_check = ctk.CTkCheckBox(self.adv_frame, text=self.t("wm_img_check"), variable=self.wm_img_var, command=self.toggle_wm_img)
        self.wm_img_check.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        
        self.wm_img_entry = ctk.CTkEntry(self.adv_frame, placeholder_text=self.t("wm_img_placeholder"))
        self.wm_img_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        self.wm_img_entry.configure(state="disabled")
        
        self.wm_img_btn = ctk.CTkButton(self.adv_frame, text=self.t("browse_output"), width=60, command=self.browse_wm_image)
        self.wm_img_btn.grid(row=2, column=2, padx=5, pady=5)
        self.wm_img_btn.configure(state="disabled")
        

        # Actions
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        
        self.start_btn = ctk.CTkButton(self.action_frame, text=self.t("start_btn"), command=self.start_compression_thread, height=40, font=("Arial", 16, "bold"))
        self.start_btn.pack(fill="x")

        # Progress
        self.progress_bar = ctk.CTkProgressBar(self)
        self.progress_bar.grid(row=6, column=0, padx=20, pady=10, sticky="ew")
        self.progress_bar.set(0)

        # Log
        self.log_textbox = ctk.CTkTextbox(self)
        self.log_textbox.grid(row=7, column=0, padx=20, pady=10, sticky="nsew")

    def t(self, key):
        """Translate key based on current language."""
        return self.translations.get(self.lang, {}).get(key, key)

    def change_language(self, value):
        self.lang = "en" if value == "ENG" else "mm"
        self.update_ui_text()

    def show_help(self):
        help_window = ctk.CTkToplevel(self)
        help_window.title(self.t("help_title"))
        help_window.geometry("500x400")
        
        textbox = ctk.CTkTextbox(help_window, wrap="word")
        textbox.pack(fill="both", expand=True, padx=20, pady=20)
        textbox.insert("0.0", self.t("help_text"))
        textbox.configure(state="disabled") # Read-only
        
        help_window.lift() # Bring to front
        help_window.focus()

    def update_ui_text(self):
        self.title(self.t("title"))
        self.input_label.configure(text=self.t("input_label"))
        self.input_entry.configure(placeholder_text=self.t("input_placeholder"))
        self.browse_file_btn.configure(text=self.t("browse_file"))
        self.browse_dir_btn.configure(text=self.t("browse_folder"))
        self.output_label.configure(text=self.t("output_label"))
        self.output_entry.configure(placeholder_text=self.t("output_placeholder"))
        self.browse_out_btn.configure(text=self.t("browse_output"))
        self.quality_label.configure(text=f"{self.t('quality_label')} ({int(self.quality_slider.get())}):")
        self.format_label.configure(text=self.t("format_label"))
        self.width_entry.configure(placeholder_text=self.t("max_width"))
        self.height_entry.configure(placeholder_text=self.t("max_height"))
        self.recursive_check.configure(text=self.t("recursive"))
        self.parallel_check.configure(text=self.t("parallel"))
        self.rename_check.configure(text=self.t("rename_check"))
        self.rename_entry.configure(placeholder_text=self.t("rename_placeholder"))
        self.wm_text_check.configure(text=self.t("wm_text_check"))
        self.wm_text_entry.configure(placeholder_text=self.t("wm_text_placeholder"))
        self.wm_img_check.configure(text=self.t("wm_img_check"))
        self.wm_img_entry.configure(placeholder_text=self.t("wm_img_placeholder"))
        self.wm_img_btn.configure(text=self.t("browse_output"))
        self.start_btn.configure(text=self.t("start_btn"))

    def toggle_rename(self):
        state = "normal" if self.rename_var.get() else "disabled"
        self.rename_entry.configure(state=state)

    def toggle_wm_text(self):
        state = "normal" if self.wm_text_var.get() else "disabled"
        self.wm_text_entry.configure(state=state)
        # Disable image if text enabled? Optional, but keeping both allows both.
        
    def toggle_wm_img(self):
        state = "normal" if self.wm_img_var.get() else "disabled"
        self.wm_img_entry.configure(state=state)
        self.wm_img_btn.configure(state=state)

    def browse_wm_image(self):
        filename = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        if filename:
            self.wm_img_entry.delete(0, "end")
            self.wm_img_entry.insert(0, filename)

    def update_quality_label(self, value):
        self.quality_label.configure(text=f"{self.t('quality_label')} ({int(value)}):")
        
    def browse_file(self):
        filename = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.webp;*.bmp")])
        if filename:
            self.input_entry.delete(0, "end")
            self.input_entry.insert(0, filename)
            # Auto-suggest output name
            base, ext = os.path.splitext(filename)
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, base + "_compressed" + ext)

    def browse_folder(self):
        foldername = filedialog.askdirectory()
        if foldername:
            self.input_entry.delete(0, "end")
            self.input_entry.insert(0, foldername)
            # Auto-suggest output folder
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, foldername + "_compressed")

    def browse_output(self):
        # Determine if we are picking a file or folder based on input
        inp = self.input_entry.get()
        if os.path.isfile(inp):
             filename = filedialog.asksaveasfilename(defaultextension=".jpg")
             if filename:
                 self.output_entry.delete(0, "end")
                 self.output_entry.insert(0, filename)
        else:
            foldername = filedialog.askdirectory()
            if foldername:
                self.output_entry.delete(0, "end")
                self.output_entry.insert(0, foldername)

    def log(self, message):
        self.log_textbox.insert("end", message + "\n")
        self.log_textbox.see("end")

    def start_compression_thread(self):
        threading.Thread(target=self.start_compression, daemon=True).start()

    def start_compression(self):
        input_path = self.input_entry.get()
        output_path = self.output_entry.get()
        quality = int(self.quality_slider.get())
        
        width_str = self.width_entry.get()
        height_str = self.height_entry.get()
        
        width = int(width_str) if width_str.isdigit() else None
        height = int(height_str) if height_str.isdigit() else None
        
        recursive = self.recursive_var.get()
        parallel = self.parallel_var.get()
        
        output_format = self.format_var.get()
        
        watermark_text = self.wm_text_entry.get() if self.wm_text_var.get() else None
        watermark_image = self.wm_img_entry.get() if self.wm_img_var.get() else None
        
        rename_pattern = self.rename_entry.get() if self.rename_var.get() else None

        if not input_path:
            self.log(self.t("error_input"))
            return

        if not output_path:
            self.log(self.t("error_output"))
            return

        self.start_btn.configure(state="disabled")
        self.progress_bar.set(0)
        self.progress_bar.start()

        try:
            self.log(self.t("log_start"))
            if os.path.isfile(input_path):
                compress_image(input_path, output_path, quality, width, height, output_format, watermark_text, watermark_image)
                self.log(f"{self.t('log_file_saved')} {output_path}")
            elif os.path.isdir(input_path):
                process_directory(input_path, output_path, quality, width, height, recursive, output_format, watermark_text, watermark_image, rename_pattern, parallel)
                self.log(f"{self.t('log_dir_saved')} {output_path}")
            else:
                self.log(self.t("log_invalid"))
                
            self.log(self.t("log_done"))
        except Exception as e:
            self.log(f"Error: {e}")
        finally:
            self.progress_bar.stop()
            self.progress_bar.set(1)
            self.start_btn.configure(state="normal")


if __name__ == "__main__":
    app = ImageCompressorApp()
    app.mainloop()
