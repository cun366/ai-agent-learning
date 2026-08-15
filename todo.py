import logging
logging.basicConfig(level=logging.INFO)

# 把名字统一改为 todos（复数），方便理解
todos = [12, 1333, 11, 111]

def delete_todo():
    try:
        index = int(input("请输入任务编号："))
        # 执行真正的删除逻辑（pop 会移除并返回该位置的元素）
        removed_item = todos.pop(index)
        logging.info(f"Successfully deleted todo '{removed_item}' at index {index}")
    except ValueError:
        logging.warning("User entered non-numeric ID when deleting")
        print("编号必须是数字")
        return
    except IndexError:
        # 注意：这里的 index 只有 int() 转换成功后才存在，所以可以放心用
        logging.error(f"User tried to delete index {index} but list length is {len(todos)}")
        print("编号超出范围")
        return

if __name__=="__main__":
    delete_todo()
    