## webcheck online auto judge by python

### 说明

web校验平台自动化评分脚本：使用python中的第三方库selenium，驱动chromeDriver作页面校验。

流程：
1. 修改问题id、校验时间等数据，启动check-timer.py
2. 根据问题id导入不同的校验脚本，如exp1-1
3. 根据问题id获取该问题下的学生答案html
4. 通过chromeDriver启动无头浏览器，注入学生的html，再执行校验脚本，如检测页面标题等，判定并返回errs数组（错误信息）
5. 根据errs数组存储到校验结果的数据库，并给该答案评分。


### 依赖

- html-server
  - schedule
  - mysql-connector-python
  - selenium
  - redis

pip install mysql-connector-python

pip install selenium

pip install redis

pip install schedule

pip install opencv-python  

pip install opencv-contrib-python 

pip install Pillow

pip install matplotlib


pip install flask

pip install flask_cors

- check-server


### 项目说明

- `exp`：存储不同实验的校验脚本。
- `checkmodule`: 提取不同实验中相同的校验操作，并提炼成工具库
- `comparemodule`: 提供图片操作相关的工具函数：图片获取，截图，比较等。
- `check-timer.py`: 启动校验的脚本：可以自定义校验的时间、问题id等。
- `html_server.py`: 当服务器端，提供截图、图像比较的API接口。
- `data.json`
    - key：questionId
    - value：校验对应的脚本模块名

### TODO

- 文本比对
- 兼容性校验
- JS校验库


### 代码相关 说明


~~~python
# schedule.every(10).seconds.do(job)  # 每10秒执行一次
# schedule.every(10).minutes.do(job)  # 每10分钟执行一次
# schedule.every().hour.do(job)  # 每小时执行一次
# schedule.every().day.at("10:30").do(job)  # 每天十点半执行
# schedule.every(5).to(10).minutes.do(job)  # 每5-10分钟随机执行一次
# schedule.every().monday.do(job)  # 每周一执行
# schedule.every().friday.at("23:30").do(job)  # 每周三13点15执行
# schedule.every().minute.at(":17").do(job)  # 每个小时的17分执行一次
~~~


#### 执行
python 有个-u参数，使得python不启用缓冲。

```
nohup python -u check-timer.py > record/4-17-check.out &
nohup python -u check-timer35.py > record/check-0410-35.out &
nohup python -u check-timer36.py > record/check-0410-36.out &
nohup python -u html_server.py > record/server-0410.out &

conda activate py311
nohup python -u html_server.py > ../log/html_server-0914.out &
nohup python -u check_server.py > ../log/check_server-0914-2.out &


nohup python -u check_server.py > ../log/check_server-0920-2.out &

```

#### 删除进程

```
ps aux | grep check
ps aux | grep check-timer.py
ps aux | grep html_server.py
```
```
kill PID
```

