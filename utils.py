# 輔助函式與遞迴邏輯模組

# utils.py
from pathlib import Path

# --- Treeview 填充邏輯 ---
def populate_tree(app):
    """
    清空 Treeview 並從使用者選擇的路徑開始，遞迴地填充所有項目。
    :param app: App 類別的實例。
    """
    for i in app.tree.get_children():
        app.tree.delete(i)
    _populate_tree_recursive(app, "", Path(app.selected_folder_path))

def _populate_tree_recursive(app, parent_node, directory):
    """為 populate_tree 服務的遞迴函式。"""
    for item in sorted(directory.iterdir(), key=lambda f: (f.is_file(), f.name.lower())):
        if item.name.startswith('.') or item.name in ['__pycache__', 'node_modules', 'venv', '.git']:
            continue

        if item.is_dir():
            child_node = app.tree.insert(parent_node, 'end', text=f"📁 {item.name}", tags=('checked',), open=False)
            _populate_tree_recursive(app, child_node, item)
        else:
            if item.suffix.lower() in app.binary_extensions:
                app.tree.insert(parent_node, 'end', text=f"📄 {item.name}", tags=('disabled',))
            else:
                app.tree.insert(parent_node, 'end', text=f"📄 {item.name}", tags=('checked',))

def toggle_children(tree, parent_id, tag):
    """遞迴地切換所有子項目的勾選狀態。"""
    children = tree.get_children(parent_id)
    for child_id in children:
        child_tags = tree.item(child_id, 'tags')
        if child_tags and 'disabled' not in child_tags:
            tree.item(child_id, tags=(tag,))
            toggle_children(tree, child_id, tag)

# --- Prompt 內容建構邏輯 ---
def build_structure_map(app):
    """
    【新增的包裝函式】
    建立完整的專案結構文字地圖。
    """
    lines = []
    _build_structure_recursive(app, "", 0, lines)
    return lines

def _build_structure_recursive(app, parent_id, indent_level, lines):
    """為 build_structure_map 服務的遞迴函式。"""
    children = app.tree.get_children(parent_id)
    for i, item_id in enumerate(children):
        item_text = app.tree.item(item_id, 'text').strip()
        tags = app.tree.item(item_id, 'tags')
        
        prefix = "│   " * indent_level
        connector = "├── " if i < len(children) - 1 else "└── "
        
        suffix = ""
        if tags:
            if 'unchecked' in tags:
                suffix = " (未包含內容)"
            elif 'disabled' in tags:
                suffix = " (二進位檔)"

        lines.append(f"{prefix}{connector}{item_text}{suffix}\n")
        
        if app.tree.get_children(item_id):
            _build_structure_recursive(app, item_id, indent_level + 1, lines)

def get_checked_files_content(app):
    """
    【新增的包裝函式】
    只獲取被勾選檔案的內容。
    """
    parts = ["\n--- 檔案內容 ---\n"]
    if app.selected_folder_path:
        _get_content_recursive(app, Path(app.selected_folder_path), "", parts)
    return parts

def _get_content_recursive(app, current_path, parent_id, parts):
    """為 get_checked_files_content 服務的遞迴函式。"""
    for item_id in app.tree.get_children(parent_id):
        tags = app.tree.item(item_id, 'tags')
        if tags and 'checked' in tags:
            item_text = app.tree.item(item_id, 'text').strip()
            item_name = item_text[2:]
            item_path = current_path / item_name

            if item_path.is_file():
                relative_path = item_path.relative_to(Path(app.selected_folder_path)).as_posix()
                parts.append(f"\n--- `{relative_path}` ---\n")
                parts.append("```\n")
                try:
                    parts.append(item_path.read_text(encoding='utf-8'))
                except Exception as e:
                    parts.append(f"*** 無法讀取檔案: {e} ***")
                parts.append("\n```\n")
            
            elif item_path.is_dir():
                _get_content_recursive(app, item_path, item_id, parts)