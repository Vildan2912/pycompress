import customtkinter as ctk
import json

SETTINGS_FILE = "settings.json"


def save_settings(theme: str, font_size: int):
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump({"theme": theme, "font_size": font_size}, f, ensure_ascii=False, indent=4)


class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Настройки")
        self.geometry("400x200+75+75")
        self.resizable(False, False)
        self.grab_set()  # Делаем окно модальным.

        # Запоминаем текущие настройки для отката при закрытии.
        self.original_theme = ctk.get_appearance_mode()
        self.original_font_size = self.parent.current_font_size

        self.setup_ui()

        # Привязываем крестик к откату настроек.
        self.protocol("WM_DELETE_WINDOW", self.on_close_without_saving)

    def setup_ui(self):
        self.lbl_theme = ctk.CTkLabel(self, text="Тема оформления:", font=ctk.CTkFont(weight="bold"))
        self.lbl_theme.pack(pady=(20, 5), padx=20, anchor="w")

        self.combo_theme = ctk.CTkComboBox(self, values=["Системная", "Светлая", "Темная"],
                                           command=self.on_theme_change)
        current_theme = ctk.get_appearance_mode()
        theme_map = {"System": "Системная", "Light": "Светлая", "Dark": "Темная"}
        self.combo_theme.set(theme_map.get(current_theme, "Системная"))
        self.combo_theme.pack(pady=5, padx=20, fill="x")

        # --- Размер шрифта ---
        self.font_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.font_frame.pack(pady=(20, 5), padx=20, fill="x")

        self.lbl_font = ctk.CTkLabel(self.font_frame, text="Размер шрифта:", font=ctk.CTkFont(weight="bold"))
        self.lbl_font.pack(side="left")

        self.lbl_font_value = ctk.CTkLabel(self.font_frame, text=str(self.parent.current_font_size),
                                           font=ctk.CTkFont(weight="bold"))
        self.lbl_font_value.pack(side="right")

        self.slider_font = ctk.CTkSlider(self, from_=8, to=20, number_of_steps=12, command=self.on_font_change)
        self.slider_font.set(self.parent.current_font_size)
        self.slider_font.pack(pady=5, padx=20, fill="x")

        self.btn_apply = ctk.CTkButton(self, text="Применить", command=self.apply_and_save)
        self.btn_apply.pack(pady=30)

        # Применяем размер шрифта сразу после создания всех элементов.
        self.update_fonts_in_settings(self.parent.current_font_size)

    # Динамически меняет тему при выборе в списке.
    def on_theme_change(self, selected_theme_ru):
        theme_map = {"Системная": "System", "Светлая": "Light", "Темная": "Dark"}
        ctk.set_appearance_mode(theme_map.get(selected_theme_ru, "System"))
        self.update_fonts_in_settings(self.parent.current_font_size)

    def on_font_change(self, value):
        new_size = int(value)
        self.lbl_font_value.configure(text=str(new_size))
        self.apply_font_changes(new_size)

    # Применяет шрифт ко всему приложению.
    def apply_font_changes(self, new_size):
        self.parent.current_font_size = new_size
        self.parent.apply_font_to_all()
        self.update_fonts_in_settings(new_size)

    # Обновляет шрифт для элементов внутри окна настроек.
    def update_fonts_in_settings(self, size):
        self.lbl_theme.configure(font=ctk.CTkFont(size=size, weight="bold"))
        self.combo_theme.configure(font=ctk.CTkFont(size=size))
        self.lbl_font.configure(font=ctk.CTkFont(size=size, weight="bold"))
        self.lbl_font_value.configure(font=ctk.CTkFont(size=size, weight="bold"))
        self.btn_apply.configure(font=ctk.CTkFont(size=size))

    # Сохраняет настройки в JSON и закрывает окно.
    def apply_and_save(self):
        theme_map = {"Системная": "System", "Светлая": "Light", "Темная": "Dark"}
        selected_theme = theme_map.get(self.combo_theme.get(), "System")
        save_settings(selected_theme, int(self.slider_font.get()))
        self.destroy()

    # Откатывает настройки к исходным при закрытии окна крестиком.
    def on_close_without_saving(self):
        ctk.set_appearance_mode(self.original_theme)
        self.parent.current_font_size = self.original_font_size
        self.parent.apply_font_to_all()
        self.destroy()