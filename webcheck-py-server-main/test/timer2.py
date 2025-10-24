import datetime
import sched
import time
from dateutil.relativedelta import relativedelta
def test():
    # 获取当前时间
    now = datetime.datetime.now()
    print("第{}次调用，当前时间：{}".format(test.count, now.strftime("%!!(MISSING)!(MISSING)Y(MISSING)-%!!(MISSING)!(MISSING)m(MISSING)-%!!(MISSING)!(MISSING)d(MISSING) %!!(MISSING)!(MISSING)H(MISSING):%!!(MISSING)!(MISSING)M(MISSING):%!!(MISSING)!(MISSING)S(MISSING)")))
    test.count += 1
# 设置计数器初始值为1
test.count = 1
# 初始化调度器
scheduler = sched.scheduler(time.time, time.sleep)
# 添加3个定时任务，每周一下午5:00、5:20、7:00执行
weekday = 4  # 0表示周一
scheduler.enterabs((datetime.datetime.now() + relativedelta(weekday=weekday, hour=18, minute=31, second=30)).timestamp(), 1, test, ())
scheduler.enterabs((datetime.datetime.now() + relativedelta(weekday=weekday, hour=17, minute=20, second=0)).timestamp(), 2, test, ())
scheduler.enterabs((datetime.datetime.now() + relativedelta(weekday=weekday, hour=19, minute=0, second=0)).timestamp(), 3, test, ())
# 启动调度器
scheduler.run()