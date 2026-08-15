class Todo:
    def __init__(self, todo_id, title):
        self.id = todo_id
        self.title = title
        self.completed = False

    # 把对象变成字典（方便存JSON）
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    # 从字典恢复成对象（方便读JSON）
    @staticmethod
    def from_dict(data):
        todo = Todo(data["id"], data["title"])
        todo.completed = data["completed"]
        return todo