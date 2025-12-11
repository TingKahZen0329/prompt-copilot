# Prompt Copilot 

**讓 AI 瞬間理解你的整個程式碼專案。**

![Prompt Copilot 軟體執行畫面預覽](assets/preview.png)


## 📖 專案簡介 (Introduction)

在現代的 AI 輔助開發流程中，我們經常需要將大量的程式碼上下文（Context）提供給 LLM（如 ChatGPT, Claude, Gemini）。手動一個一個檔案複製貼上不僅耗時，還容易遺漏專案的結構資訊。

**Prompt Copilot** 是一個基於 Python 與 CustomTkinter 開發的桌面應用程式。它可以一鍵掃描你的專案資料夾，生成包含「專案結構樹」與「選定檔案內容」的完整 Prompt。這讓 AI 能夠像資深工程師一樣，先看懂架構，再看細節，進而提供更精準的程式碼建議。

## ✨ 核心功能 (Features)

* **視覺化檔案樹**：清晰展示專案結構，支援勾選/取消勾選特定檔案或資料夾。
* **一鍵生成 Prompt**：自動組合「使用者指令」、「專案結構圖」與「程式碼內容」。
* **智能過濾**：
    * 自動忽略 `.git`, `__pycache__`, `node_modules` 等無關目錄。
    * 自動識別並排除圖片、執行檔等二進位檔案（Binary Files），避免產生亂碼。
* **模組化設計**：程式碼結構清晰（UI、邏輯、工具分離），易於維護與擴充。
* **剪貼簿整合**：生成結果一鍵複製，直接貼給 AI。

## 🛠️ 安裝方式 (Installation)

1.  **複製專案 (Clone)**
    ```bash
    git clone [https://github.com/TingKahZen0329/prompt-copilot.git](https://github.com/TingKahZen0329/prompt-copilot.git)
    cd prompt-copilot
    ```

2.  **安裝依賴套件 (Requirements)**
    本專案使用 `customtkinter` 製作現代化 UI。
    ```bash
    pip install customtkinter
    ```
    *(如果是 Windows 系統，且尚未安裝 Python，請先至官網下載)*

## 🚀 使用教學 (Usage)

1.  **啟動程式**
    在終端機執行：
    ```bash
    python main.py
    ```

2.  **操作步驟**
    * 點擊 **「選擇資料夾」**：選取你正在開發的專案根目錄。
    * **輸入指令**（選填）：在上方文字框輸入你想問 AI 的問題（例如：「幫我重構這段程式碼」）。
    * **選擇檔案**：在左側樹狀圖中，勾選你需要 AI 讀取的程式碼檔案（預設會排除二進位檔）。
    * 點擊 **「生成 Prompt」**：程式會自動打包資訊。
    * 點擊 **「複製結果」**：將完整的 Prompt 貼到 ChatGPT/Gemini 對話框中。

## 📂 專案結構 (Project Structure)

本工具自身的程式碼結構如下，這也是它呈現給 AI 的格式範例：

```text
prompt-copilot
├── 📁 assets             # 存放 UI icon (checked, unchecked, disabled)
├── app.py               # UI 介面建構與佈局 (View)
├── core_logic.py        # 核心業務邏輯與多執行緒處理 (Controller)
├── main.py              # 程式進入點
├── ui_handlers.py       # 事件處理函式
└── utils.py             # 遞迴掃描與字串處理工具 (Model/Utils)