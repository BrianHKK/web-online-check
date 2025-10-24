#!/bin/bash

# 查找并杀死占用5540端口的进程
pid=$(lsof -ti :5540)
if [ -n "$pid" ]; then
    echo "Killing process $pid"
    kill $pid
fi

# 启动python程序
TMPDIR=/home/lihengzhi/Youyi/tmp  TMP=/home/lihengzhi/Youyi/tmp TEMP=/home/lihengzhi/Youyi/tmp nohup python -u check_server.py > ../log/check_server-$(date +"%m%d").out &
