import logging
from .manager import TodoManager

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    manager = TodoManager()
    logging.info("AI Agent Learning Todo 程序启动")
    
    while True:
        print("\n===== 🤖 AI Agent Learning Todo =====")
        print("1. 📖 查看任务")
        print("2. ➕ 添加任务")
        print("3. ✔️ 完成任务")
        print("4. 🗑️ 删除任务")
        print("5. 🚪 退出")
        
        choice = input("请选择操作 (1-5): ")
        
        if choice == '1':
            manager.list_todos()
        elif choice == '2':
            title = input("请输入任务标题: ").strip()
            if title:
                manager.add_todo(title)
            else:
                print("⚠️ 标题不能为空！")
        elif choice == '3':
            try:
                tid = int(input("请输入要完成的任务编号: "))
                manager.complete_todo(tid)
            except ValueError:
                print("❌ 编号必须是数字！")
        elif choice == '4':
            try:
                tid = int(input("请输入要删除的任务编号: "))
                manager.delete_todo(tid)
            except ValueError:
                print("❌ 编号必须是数字！")
        elif choice == '5':
            logging.info("用户选择退出程序")
            print("👋 再见！")
            break
        else:
            print("⚠️ 无效选项，请重新输入！")

if __name__ == "__main__":
    main()