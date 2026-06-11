import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import arabic_reshaper
from bidi.algorithm import get_display

# ==========================================
# دالة سحرية لضبط الحروف العربية
# ==========================================
def format_arabic(text):
    """
    هذه الدالة تأخذ النص العربي، تقوم بربط الحروف ببعضها،
    ثم تعدل اتجاهها من اليمين لليسار لتعمل بشكل سليم في الواجهة.
    """
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)

# ==========================================
# Backend (المنطق البرمجي والتشفير)
# ==========================================
class FileSecurityBackend:
    def __init__(self, key_path="secret.key"):
        self.key_path = key_path
        self.key = None
        self._initialize_key()

    def _initialize_key(self):
        if os.path.exists(self.key_path):
            with open(self.key_path, "rb") as key_file:
                self.key = key_file.read()
        else:
            self.key = Fernet.generate_key()
            with open(self.key_path, "wb") as key_file:
                key_file.write(self.key)
        self.cipher_suite = Fernet(self.key)

    def encrypt_file(self, file_path):
        with open(file_path, "rb") as file:
            file_data = file.read()
        encrypted_data = self.cipher_suite.encrypt(file_data)
        with open(file_path, "wb") as file:
            file.write(encrypted_data)

    def decrypt_file(self, file_path):
        with open(file_path, "rb") as file:
            encrypted_data = file.read()
        decrypted_data = self.cipher_suite.decrypt(encrypted_data)
        with open(file_path, "wb") as file:
            file.write(decrypted_data)

# ==========================================
# Frontend (الواجهة الرسومية)
# ==========================================
class SecureAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("redocode securty file")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.backend = FileSecurityBackend()
        self.selected_file_path = None
        
        self.setup_ui()

    def setup_ui(self):
        # استخدام دالة format_arabic مع كل نص عربي
        self.title_label = ctk.CTkLabel(
            self.root, 
            text=format_arabic("🛡️redocode secury the file "), 
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.title_label.pack(pady=(30, 10))

        self.subtitle_label = ctk.CTkLabel(
            self.root, 
            text=format_arabic("قم بتشفير وفك تشفير ملفاتك الحساسة بضغطة زر"), 
            font=ctk.CTkFont(size=14), text_color="gray"
        )
        self.subtitle_label.pack(pady=(0, 30))

        self.select_btn = ctk.CTkButton(
            self.root, 
            text=format_arabic("📁 اختيار ملف"), 
            command=self.select_file, 
            font=ctk.CTkFont(size=15), height=40
        )
        self.select_btn.pack(pady=10)

        self.file_label = ctk.CTkLabel(
            self.root, 
            text=format_arabic("لم يتم اختيار أي ملف"), 
            font=ctk.CTkFont(size=12), text_color="yellow"
        )
        self.file_label.pack(pady=(0, 20))

        self.buttons_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        self.buttons_frame.pack(pady=10)

        self.encrypt_btn = ctk.CTkButton(
            self.buttons_frame, 
            text=format_arabic("🔒 تشفير الملف"), 
            command=self.encrypt_action, 
            fg_color="#8B0000", hover_color="#5C0000", 
            font=ctk.CTkFont(size=15, weight="bold"), height=40, width=150
        )
        self.encrypt_btn.pack(side="left", padx=10)

        self.decrypt_btn = ctk.CTkButton(
            self.buttons_frame, 
            text=format_arabic("🔓 فك التشفير"), 
            command=self.decrypt_action, 
            fg_color="#006400", hover_color="#004d00", 
            font=ctk.CTkFont(size=15, weight="bold"), height=40, width=150
        )
        self.decrypt_btn.pack(side="right", padx=10)

    def select_file(self):
        # السماح باختيار أي نوع من الملفات
        file_path = filedialog.askopenfilename(
            title="اختر ملفاً للتشفير",
            filetypes=[("All Files", "*.*")] 
        )
        if file_path:
            self.selected_file_path = file_path
            file_name = os.path.basename(file_path)
            # تحديث الواجهة (مع دالة التشكيل العربي)
            self.file_label.configure(text=format_arabic(f"الملف الحالي: {file_name}"))

    def encrypt_action(self):
        if not self.selected_file_path: 
            messagebox.showwarning("تنبيه", "الرجاء اختيار ملف أولاً!")
            return
        try:
            self.backend.encrypt_file(self.selected_file_path)
            messagebox.showinfo("نجاح", "تم التشفير بنجاح! 🔒")
        except Exception as e: 
            messagebox.showerror("خطأ", f"حدث خطأ:\n{str(e)}")

    def decrypt_action(self):
        if not self.selected_file_path: 
            messagebox.showwarning("تنبيه", "الرجاء اختيار ملف أولاً!")
            return
        try:
            self.backend.decrypt_file(self.selected_file_path)
            messagebox.showinfo("نجاح", "تم فك التشفير بنجاح! 🔓")
        except Exception: 
            messagebox.showerror("خطأ", "فشل فك التشفير!")

if __name__ == "__main__":
    app = ctk.CTk()
    gui = SecureAppGUI(app)
    app.mainloop()
