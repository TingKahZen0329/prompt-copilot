# UI 事件處理模組

# ui_handlers.py
from tkinter import filedialog
from pathlib import Path
import threading
import core_logic
import utils

def on_generate_button_click(app):
    """
    處理「生成 Prompt」按鈕的點擊事件。
    它會禁用按鈕，然後啟動一個背景執行緒去處理核心邏輯。
    :param app: App 類別的實例。
    """
    app.generate_prompt_button.configure(state="disabled", text="生成中...")
    thread = threading.Thread(target=lambda: core_logic.worker_generate_prompt(app))
    thread.daemon = True
    thread.start()
    app.after(100, lambda: core_logic.check_prompt_queue(app))

def select_folder(app):
    """
    處理「選擇資料夾」按鈕的點擊事件。
    :param app: App 類別的實例。
    """
    folder_path = filedialog.askdirectory()
    if folder_path:
        app.selected_folder_path = folder_path
        
        display_path = folder_path
        if len(display_path) > 100:
            display_path = "..." + display_path[-97:]
        app.folder_path_label.configure(text=f"專案路徑：{display_path}")
        
        # <-- 修改：呼叫 utils 模組中的 populate_tree 函式 -->
        utils.populate_tree(app)


def on_tree_click(app, event):
    """
    處理在 Treeview 上的點擊事件，以切換勾選狀態。
    :param app: App 類別的實例。
    :param event: Tkinter 事件物件。
    """
    item_id = app.tree.identify_row(event.y)
    if not item_id: return

    tags = app.tree.item(item_id, 'tags')
    if not tags or 'disabled' in tags: return

    current_tag = 'unchecked' if 'checked' in tags else 'checked'
    app.tree.item(item_id, tags=(current_tag,))
    
    # 連動更新所有子項目
    utils.toggle_children(app.tree, item_id, current_tag)

def copy_to_clipboard(app):
    """
    處理「複製結果」按鈕的點擊事件。
    :param app: App 類別的實例。
    """
    try:
        content = app.preview_textbox.get("1.0", "end-1c")
        if content.strip():
            app.clipboard_clear()
            app.clipboard_append(content)
            
            original_text = "複製結果"
            app.copy_button.configure(text="已複製！", state="disabled")
            app.after(2000, lambda: app.copy_button.configure(text=original_text, state="normal"))
    except Exception as e:
        print(f"複製時發生錯誤: {e}")