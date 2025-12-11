# main.py
from app import App

if __name__ == "__main__":
    """
    程式的主入口。
    Python 的 `if __name__ == "__main__"` 是一個慣例，
    它確保只有當這個檔案被使用者直接執行時，下面的程式碼才會被觸發。
    如果這個檔案被其他檔案匯入(import)，則不會執行。
    """
    app = App()      # 建立我們 App 類別的一個實例
    app.mainloop()   # 啟動 Tkinter 的事件迴圈，讓視窗保持開啟並回應使用者操作