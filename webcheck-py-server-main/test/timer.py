import sched
import time

# 定义全局变量 times，表示当前是第几次调用
global times
times = 0


def my_function():
    # 声明全局变量 times
    global times

    # 每次调用增加 times 的值
    times += 1

    print(time.localtime())
    # 输出调用信息
    print("第 %d 次调用" % times)


# 设置定时器
def set_timer(scheduler):
    # 每周一下午 5:00 调用一次 my_function()
    # scheduler.enterabs(time.mktime(time.strptime('Friday 00:19:00', '%A %H:%M:%S')), 1, my_function, ())
    scheduler.enterabs(time.mktime(start_time ), 1, my_function, ())

    # 每周一下午 5:20 调用一次 my_function()
    scheduler.enterabs(time.mktime(start_time ), 1, my_function, ())

    # 每周一下午 7:00 调用一次 my_function()
    scheduler.enterabs(time.mktime(start_time ), 1, my_function, ())

    # 循环执行定时器
    scheduler.run()

start_time = time.localtime()
# 启动定时器
scheduler = sched.scheduler(time.time, time.sleep)
set_timer(scheduler)
