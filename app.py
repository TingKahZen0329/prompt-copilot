# app.py
import customtkinter as ctk
from tkinter import ttk, PhotoImage
from pathlib import Path
from queue import Queue

# 匯入我們自己的模組
import ui_handlers
import core_logic
import utils

class App(ctk.CTk):
    def __init__(self):
        """
        應用程式的建構函式。
        負責初始化視窗、所有 UI 元件、變數，並將事件與處理函式綁定。
        """
        super().__init__()
        self.title("Prompt Copilot")
        self.geometry("1000x700")

        # --- 核心狀態變數 ---
        self.selected_folder_path = ""
        self.prompt_queue = Queue()
        self.placeholder_text = ""
        self.binary_extensions = {
            '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.webp', '.svg',
            '.mp3', '.wav', '.ogg', '.flac', '.aac',
            '.mp4', '.mov', '.avi', '.mkv', '.webm',
            '.zip', '.rar', '.7z', '.tar', '.gz',
            '.exe', '.dll', '.so', '.o', '.a', '.lib',
            '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
            '.db', '.sqlite3', '.ttf', '.otf', '.woff', '.woff2'
        }

        # --- 載入資源 ---
        self.checked_img = PhotoImage(file="assets/checked.png")
        self.unchecked_img = PhotoImage(file="assets/unchecked.png")
        self.disabled_img = PhotoImage(file="assets/disabled.png")

        # --- 網格佈局設定 ---
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(1, weight=1)

        # --- 建立 UI 元件 ---
        self.instruction_textbox = ctk.CTkTextbox(self, height=120)
        self.instruction_textbox.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        self.instruction_textbox.insert("1.0", self.placeholder_text)

        self.tree_frame = ctk.CTkFrame(self)
        self.tree_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        
        self.tree = ttk.Treeview(self.tree_frame, show="tree")
        self.tree.pack(expand=True, fill="both")
        
        self.preview_textbox = ctk.CTkTextbox(self, state="disabled")
        self.preview_textbox.grid(row=1, column=1, padx=(0, 10), pady=(0, 10), sticky="nsew")

        self.folder_path_label = ctk.CTkLabel(self, text="尚未選擇專案資料夾", anchor="w")
        self.folder_path_label.grid(row=2, column=0, columnspan=2, padx=10, pady=(0, 5), sticky="ew")

        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        self.button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.select_folder_button = ctk.CTkButton(self.button_frame, text="選擇資料夾")
        self.select_folder_button.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        
        self.generate_prompt_button = ctk.CTkButton(self.button_frame, text="生成 Prompt")
        self.generate_prompt_button.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        self.copy_button = ctk.CTkButton(self.button_frame, text="複製結果")
        self.copy_button.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        # --- 綁定事件與命令 ---
        # 使用 lambda 匿名函式，將 self (App 實例) 傳遞給外部的處理函式
        self.select_folder_button.configure(command=lambda: ui_handlers.select_folder(self))
        self.generate_prompt_button.configure(command=lambda: ui_handlers.on_generate_button_click(self))
        self.copy_button.configure(command=lambda: ui_handlers.copy_to_clipboard(self))
        self.tree.bind('<Button-1>', lambda event: ui_handlers.on_tree_click(self, event))

        # --- 設定 Treeview 標籤 ---
        self.tree.tag_configure('checked', image=self.checked_img)
        self.tree.tag_configure('unchecked', image=self.unchecked_img)
        self.tree.tag_configure('disabled', image=self.disabled_img)

    def populate_tree(self, start_path: Path):
        """
        清空 Treeview 並啟動填充過程。
        這是由 App 類別管理的高階 API。
        :param start_path: 使用者選擇的資料夾路徑 (Path 物件)。
        """
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        # 為了簡化，我們在 populate_tree_recursive 中直接使用 app 的屬性
        # 一個更嚴格的設計是將 binary_extensions 也作為參數傳遞
        # 但目前這樣更易於理解
        self._populate_tree_recursive("", start_path)

    def _populate_tree_recursive(self, parent_node, directory: Path):
        """
        遞迴地掃描資料夾並填充 Treeview。
        這個版本與 utils.py 中的版本稍有不同，它能直接存取 self。
        """
        # 使用 .iterdir() 迭代目錄內容
        for item in sorted(directory.iterdir(), key=lambda f: (f.is_file(), f.name.lower())):
            # 簡單過濾常見的無用檔案和資料夾
            if item.name.startswith('.') or item.name in ['__pycache__', 'node_modules', 'venv']:
                continue

            if item.is_dir():
                # 如果是資料夾，插入並設定為 'checked' 狀態，然後遞迴進入下一層
                child_node = self.tree.insert(parent_node, 'end', text=f"📁 {item.name}", tags=('checked',), open=False)
                self._populate_tree_recursive(child_node, item)
            else:
                # 如果是檔案，根據副檔名判斷其狀態
                if item.suffix.lower() in self.binary_extensions:
                    self.tree.insert(parent_node, 'end', text=f"📄 {item.name}", tags=('disabled',))
                else:
                    self.tree.insert(parent_node, 'end', text=f"📄 {item.name}", tags=('checked',))