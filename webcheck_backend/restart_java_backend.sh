#!/bin/bash

# 查找并杀死占用5520端口的进程
pid=$(lsof -ti :5520)
if [ -n "$pid" ]; then
    echo "Killing process $pid"
    kill $pid
fi

# 启动java程序
nohup java -jar webcheck-0.1.4.jar > ./log/webcheck-$(date +"%m%d").out &

