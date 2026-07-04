import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

class LanguageTranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Language Translation Tool")
        self.root.geometry("600x450")
        self.root.configure(bg="#f4f4f9")
        
        # Initialize Translator
        self.translator = Translator()
        
        # UI Header
        header = tk.Label(root, text="Language Translation Tool", font=("Arial", 16, "bold"), bg="#f4f4f9", fg="#333")
        header.pack(pady=10)
        
        # --- Language Selection Framework ---
        frame_lang = tk.Frame(root, bg="#f4f4f9")
        frame_lang.pack(pady=10)
        
        # Source Language Dropdown
        tk.Label(frame_lang, text="Source:", bg="#f4f4f9", font=("Arial", 10)).grid(row=0, column=0, padx=5)
        self.src_lang_combo = ttk.Combobox(frame_lang, values=["auto-detect"] + list(LANGUAGES.values()), width=20, state="readonly")
        self.src_lang_combo.set("auto-detect")
        self.src_lang_combo.grid(row=0, column=1, padx=5)
        
        # Target Language Dropdown
        tk.Label(frame_lang, text="Target:", bg="#f4f4f9", font=("Arial", 10)).grid(row=0, column=2, padx=5)
        self.dest_lang_combo = ttk.Combobox(frame_lang, values=list(LANGUAGES.values()), width=20, state="readonly")
        self.dest_lang_combo.set("spanish")  # Default target
        self.dest_lang_combo.grid(row=0, column=3, padx=5)
        
        # --- Text Input Area ---
        tk.Label(root, text="Enter Text:", bg="#f4f4f9", font=("Arial", 11, "bold")).pack(anchor="w", padx=40, pady=(10,0))
        self.input_text = tk.Text(root, height=5, width=65, font=("Arial", 10))
        self.input_text.pack(padx=40, pady=5)
        
        # --- Translate Button ---
        self.translate_btn = tk.Button(root, text="Translate", command=self.translate_text, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), padx=20, pady=5, cursor="hand2")
        self.translate_btn.pack(pady=10)
        
        # --- Text Output Area ---
        tk.Label(root, text="Translation:", bg="#f4f4f9", font=("Arial", 11, "bold")).pack(anchor="w", padx=40, pady=(10,0))
        self.output_text = tk.Text(root, height=5, width=65, font=("Arial", 10), bg="#eef2f7", state="disabled")
        self.output_text.pack(padx=40, pady=5)

    def translate_text(self):
        # 1. Get user input
        text_to_translate = self.input_text.get("1.0", tk.END).strip()
        
        if not text_to_translate:
            messagebox.showwarning("Warning", "Please enter some text to translate.")
            return
            
        # 2. Map language names back to their ISO codes required by Google API
        lang_keys = list(LANGUAGES.keys())
        lang_values = list(LANGUAGES.values())
        
        src_lang = self.src_lang_combo.get()
        dest_lang = self.dest_lang_combo.get()
        
        # Resolve source language code
        if src_lang == "auto-detect":
            src_code = "auto"
        else:
            src_code = lang_keys[lang_values.index(src_lang)]
            
        # Resolve target language code
        dest_code = lang_keys[lang_values.index(dest_lang)]
        
        try:
            # 3. Call the Translation API
            translated = self.translator.translate(text_to_translate, src=src_code, dest=dest_code)
            
            # 4. Display the translated response
            self.output_text.config(state="normal") # Unlock temporarily to edit text
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, translated.text)
            self.output_text.config(state="disabled") # Lock again
            
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed. Exception: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LanguageTranslatorApp(root)
    root.mainloop()