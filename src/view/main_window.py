import customtkinter as ctk
from tkinter import filedialog
import os
import json

# Импортируем окно настроек из соседнего файла.
from settings_window import SettingsWindow

SETTINGS_FILE = "settings.json"

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


# Загружает настройки из JSON. Создает файл, если его нет.
def load_settings():
    default_settings = {"theme": "System", "font_size": 14}
    if not os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(default_settings, f, ensure_ascii=False, indent=4)
        return default_settings
    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default_settings


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        settings = load_settings()
        ctk.set_appearance_mode(settings["theme"])
        self.current_font_size = settings["font_size"]

        self.title("CompressApp - Сжатие файлов")
        self.geometry("1200x600+25+25")
        self.minsize(1000, 500)
        self.selected_file = None

        self.setup_ui()

    def setup_ui(self):
        # ----- Левая панель -----
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.pack(side="left", fill="y", padx=10, pady=10)

        self.lbl_title = ctk.CTkLabel(self.sidebar, text="Панель управления")
        self.lbl_title.pack(pady=(20, 15), padx=20)

        self.btn_select_file = ctk.CTkButton(self.sidebar, text="Выбрать файл", command=self.on_select_file)
        self.btn_select_file.pack(pady=10, padx=20)

        self.combo_algo = ctk.CTkComboBox(self.sidebar, values=["RLE", "Huffman", "LZW", "Deflate"])
        self.combo_algo.pack(pady=(25, 15), padx=20)

        self.btn_compress = ctk.CTkButton(self.sidebar, text="Сжать", fg_color="green", hover_color="darkgreen")
        self.btn_compress.pack(pady=5, padx=20)

        self.btn_decompress = ctk.CTkButton(self.sidebar, text="Распаковать", fg_color="blue", hover_color="darkblue")
        self.btn_decompress.pack(pady=5, padx=20)

        self.btn_compare = ctk.CTkButton(self.sidebar, text="Сравнить все", fg_color="purple", hover_color="indigo")
        self.btn_compare.pack(pady=5, padx=20)

        self.btn_settings = ctk.CTkButton(self.sidebar, text="⚙ Настройки", fg_color="gray", hover_color="darkgray",
                                          command=self.open_settings)
        self.btn_settings.pack(side="bottom", pady=20, padx=20)

        # ----- Правая панель (вкладки) -----
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.tabview = ctk.CTkTabview(self.main_frame)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)

        self.tabview.add("Предпросмотр")
        self.tabview.add("Информация о файле")

        # --- Вкладка 1: Предпросмотр ---
        self.tab_preview = self.tabview.tab("Предпросмотр")
        self.textbox = ctk.CTkTextbox(self.tab_preview)
        self.textbox.pack(fill="both", expand=True, padx=5, pady=5)
        self.textbox.bind("<Key>", lambda e: "break")  # Запрет на ввод
        self.textbox.insert("end", "Выберите файл для предпросмотра...")
        self.textbox.configure(state="disabled")

        # --- Вкладка 2: Информация о файле ---
        self.tab_info = self.tabview.tab("Информация о файле")
        self.lbl_info_name = ctk.CTkLabel(self.tab_info, text="Файл не выбран", font=ctk.CTkFont(weight="bold"))
        self.lbl_info_name.pack(anchor="w", padx=10, pady=(10, 0))

        self.lbl_info_path = ctk.CTkLabel(self.tab_info, text="Путь: -", wraplength=500)
        self.lbl_info_path.pack(anchor="w", padx=10, pady=5)

        self.lbl_info_size = ctk.CTkLabel(self.tab_info, text="Размер: -")
        self.lbl_info_size.pack(anchor="w", padx=10, pady=5)

        self.lbl_info_type = ctk.CTkLabel(self.tab_info, text="Тип: -")
        self.lbl_info_type.pack(anchor="w", padx=10, pady=5)

        self.apply_font_to_all()

    # Применяет текущий размер шрифта ко всем элементам интерфейса.
    def apply_font_to_all(self):
        widgets_to_update = [
            (self.lbl_title, 20, "bold"),
            (self.combo_algo, self.current_font_size, "normal"),
            (self.btn_select_file, self.current_font_size, "normal"),
            (self.btn_compress, self.current_font_size, "normal"),
            (self.btn_decompress, self.current_font_size, "normal"),
            (self.btn_compare, self.current_font_size, "normal"),
            (self.btn_settings, self.current_font_size, "normal"),
            (self.lbl_info_name, self.current_font_size, "bold"),
            (self.lbl_info_path, self.current_font_size - 2, "normal"),
            (self.lbl_info_size, self.current_font_size - 2, "normal"),
            (self.lbl_info_type, self.current_font_size - 2, "normal"),
        ]
        for widget, size, weight in widgets_to_update:
            widget.configure(font=ctk.CTkFont(size=size, weight=weight))
        self.textbox.configure(font=ctk.CTkFont(family="Courier", size=self.current_font_size))

    def open_settings(self):
        SettingsWindow(self)

    # Обрабатывает выбор файла и обновляет информацию о нем.
    def on_select_file(self):
        filepath = filedialog.askopenfilename()
        if not filepath:
            return

        self.selected_file = filepath
        filename = os.path.basename(filepath)
        file_size = os.path.getsize(filepath)

        # Обновляем вкладку "Информация".
        self.lbl_info_name.configure(text=f"Файл: {filename}")
        self.lbl_info_path.configure(text=f"Путь: {filepath}")
        self.lbl_info_size.configure(text=f"Размер: {file_size} байт")

        ext = os.path.splitext(filename)[1].lower()
        if ext in ['.txt', '.csv', '.json']:
            file_type = "Текстовый"
        elif ext in ['.bmp', '.png', '.jpg', '.jpeg']:
            file_type = "Графический"
        else:
            file_type = "Бинарный / Неизвестный"
        self.lbl_info_type.configure(text=f"Тип: {file_type}")

        # Обновляем вкладку "Предпросмотр"
        self.textbox.configure(state="normal")
        self.textbox.delete("0.0", "end")

        if file_type == "Текстовый":
            try:
                with open(filepath, 'r', encoding='utf-8') as file:
                    content = file.read(2000)
                    self.textbox.insert("end", content)
                    if file_size > 2000:
                        self.textbox.insert("end", "\n\n... [текст обрезан] ...")
            except Exception as e:
                self.textbox.insert("end", f"Ошибка при чтении текста: {e}")
        else:
            # Для картинок и бинарников просто пишем, что предпросмотр недоступен
            self.textbox.insert("end", f"Предпросмотр недоступен для этого типа файла.\n\n")
            self.textbox.insert("end", f"Имя: {filename}\n")
            self.textbox.insert("end", f"Размер: {file_size} байт\n")
            self.textbox.insert("end", f"Тип: {file_type}\n\n")
            self.textbox.insert("end", "Файл готов к сжатию.")

        self.textbox.configure(state="disabled")
        self.textbox.see("0.0")


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
