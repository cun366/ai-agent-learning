import json
import os
from .models import Todo

DATA_FILE = "data/todos.json"

def save_todos(todos):
    """把Todo对象列表保存到JSON文件"""
    # 列表推导式：把每个Todo对象转成字典
    data = [todo.to_dict() for todo in todos]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_todos():
    """从JSON文件读取并恢复成Todo对象列表"""
    if not os.path.exists(DATA_FILE):
        return []  # 如果文件不存在，返回空列表
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # 把字典列表转成Todo对象列表
    return [Todo.from_dict(item) for item in data]