# 核心邏輯與執行緒模組

# core_logic.py
from pathlib import Path
from queue import Empty
import utils

def worker_generate_prompt(app):
    """
    【在背景執行緒中執行】
    這是真正執行所有耗時操作的函式，以避免阻塞UI。
    :param app: App 類別的實例，用於存取UI元件和狀態。
    """
    # 1. 獲取使用者指令，並判斷是否為預設提示詞
    current_text = app.instruction_textbox.get("1.0", "end-1c").strip()
    if current_text == app.placeholder_text.strip():
        prompt_instruction = ""
    else:
        prompt_instruction = current_text

    # 2. 呼叫 utils 函式建立完整的結構圖
    structure_lines = utils.build_structure_map(app)
    
    # 3. 呼叫 utils 函式只獲取勾選的檔案內容
    content_parts = utils.get_checked_files_content(app)

    # 4. 組裝最終 Prompt
    final_prompt = (
        f"用戶指令：\n{prompt_instruction}\n\n"
        f"--- 專案結構 ---\n"
        f"{Path(app.selected_folder_path).name}\n"
        f"{''.join(structure_lines)}\n"
        f"{''.join(content_parts)}"
    )
    
    # 5. 將結果放入佇列，準備交給主執行緒
    app.prompt_queue.put(final_prompt)

def check_prompt_queue(app):
    """
    【在主執行緒中執行】
    每 100ms 檢查一次佇列，看背景執行緒是否已完成工作。
    :param app: App 類別的實例。
    """
    try:
        result = app.prompt_queue.get(block=False)
        # 如果成功獲取結果，更新 UI 並恢復按鈕
        app.preview_textbox.configure(state="normal")
        app.preview_textbox.delete("1.0", "end")
        app.preview_textbox.insert("1.0", result)
        app.preview_textbox.configure(state="disabled")
        app.generate_prompt_button.configure(state="normal", text="生成 Prompt")
    except Empty:
        # 如果佇列是空的，100ms 後再來檢查
        app.after(100, lambda: check_prompt_queue(app))