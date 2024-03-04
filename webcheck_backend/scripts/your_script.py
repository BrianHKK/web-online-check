import os
import sys

# 获取传入的参数
if len(sys.argv) != 3:
    print("Usage: python script.py userId questionId")
    sys.exit(1)

userId = sys.argv[1]
questionId = sys.argv[2]

# 创建log文件夹（如果不存在）
log_folder = "log"
os.makedirs(log_folder, exist_ok=True)

# 定义log文件路径
log_file = os.path.join(log_folder, "output.log")

# 打开log文件以追加模式写入
with open(log_file, "a") as log:
    log.write(f"UserId: {userId}, QuestionId: {questionId}\n")

# 同时在控制台输出
print(f"UserId: {userId}, QuestionId: {questionId}")
