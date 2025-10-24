from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 设置 ChromeDriver 路径
# chromedriver_path = '/path/to/chromedriver'

# 创建一个 ChromeDriver 实例
driver = webdriver.Chrome()

# 访问百度首页
driver.get("https://www.baidu.com")

# 找到搜索框
search_box = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, 'wd'))
)
# 在搜索框中输入关键词“猫”，并按回车键
search_box.send_keys('猫')
search_box.send_keys(Keys.RETURN)

# 获取搜索结果
# search_results = WebDriverWait(driver, 10).until(
#     EC.presence_of_element_located((By.TAG_NAME, 'h3'))
# )
search_results = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.TAG_NAME, 'h3'))
)
# 输出搜索结果
for result in search_results:
    title = result.get_attribute('innerText')
    print(title)
    print('-' * 50)

# 关闭浏览器
driver.quit()
