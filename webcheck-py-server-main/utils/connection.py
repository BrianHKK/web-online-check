
import redis
import mysql
import sys
import os
# 获取当前文件的路径
current_file_path = os.path.abspath(__file__)
# 获取父级目录的路径
parent_directory_path = os.path.dirname(os.path.dirname(current_file_path))
sys.path.append(parent_directory_path)
# autopep8: noqa
from config import *  # NOQA: E402

# 连接MySQL数据库


def connect_mysql():
    cnx = mysql.connector.connect(user=mysql_config.user, password=mysql_config.password,
                                  host=base_host, database=mysql_config.database)
    return cnx


# 连接Redis
def connect_redis():
    redis_pool = redis.ConnectionPool(
        host=redis_config.host, port=redis_config.port, db=redis_config.db, password=redis_config.password)
    r = redis.Redis(connection_pool=redis_pool)
    return r


# 断开连接
def disconnect_redis(redis_conn):
    redis_conn.connection_pool.disconnect()
