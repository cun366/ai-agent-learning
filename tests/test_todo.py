import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.todo.models import Todo
from src.todo.manager import TodoManager

def test_todo_workflow():
    # 1. 测试添加
    manager = TodoManager()
    # 由于管理器启动会加载现有数据，为了测试干净，我们清空它
    manager.todos.clear() 
    
    manager.add_todo("测试任务")
    assert len(manager.todos) == 1
    
    # 2. 测试完成
    manager.complete_todo(1)
    assert manager.todos[0].completed == True
    
    # 3. 测试删除
    manager.delete_todo(1)
    assert len(manager.todos) == 0
    
    print("✅ 所有测试通过！")

if __name__ == "__main__":
    test_todo_workflow()