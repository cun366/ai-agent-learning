import logging
from .models import Todo
from .storage import save_todos, load_todos

logging.basicConfig(level=logging.INFO)

class TodoManager:
    def __init__(self):
        self.todos = load_todos()  # 启动时加载
        self.next_id = max([t.id for t in self.todos], default=0) + 1

    def list_todos(self):
        if not self.todos:
            print("🎉 恭喜！目前没有待办事项。")
            return
        print("\n📋 你的任务列表：")
        for t in self.todos:
            status = "✅" if t.completed else "❌"
            print(f"  {t.id}. {status} {t.title}")

    def add_todo(self, title):
        new_todo = Todo(self.next_id, title)
        self.todos.append(new_todo)
        self.next_id += 1
        save_todos(self.todos)  # 立即保存
        logging.info(f"添加任务成功: {title}")
        print(f"✅ 已添加任务: {title}")

    def complete_todo(self, todo_id):
        for t in self.todos:
            if t.id == todo_id:
                t.completed = True
                save_todos(self.todos)
                logging.info(f"完成任务: {t.title}")
                print(f"🎉 任务 '{t.title}' 已完成！")
                return
        print("❌ 未找到该编号的任务")

    def delete_todo(self, todo_id):
        for i, t in enumerate(self.todos):
            if t.id == todo_id:
                removed = self.todos.pop(i)
                save_todos(self.todos)
                logging.info(f"删除任务: {removed.title}")
                print(f"🗑️ 已删除任务: {removed.title}")
                return
        print("❌ 未找到该编号的任务")