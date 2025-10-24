base_host = "172.31.233.204"
base_port = "5520"
base_url = "http://" + base_host + ":" + base_port


class MysqlConfig:
    user = 'web'
    password = "web123"
    database = "web"


class RedisConfig:
    host = base_host
    port = 6379
    db = 0
    password = "yy_redis"


class PicShotServerConfig:
    host = base_host
    port = "5530"
    url = "http://" + host + ":" + port


mysql_config = MysqlConfig()
redis_config = RedisConfig()
pic_server_config = PicShotServerConfig()
