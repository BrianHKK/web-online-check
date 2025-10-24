from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 创建 WebDriver 对象，即打开一个 Chrome 浏览器窗口
driver = webdriver.Chrome()

# 使用 WebDriver 对象加载网页
url = "https://txsi.hometax.go.kr/docs_new/customer/case/inspectMain.jsp?body=5&textItem=00&textItemNm=all"
driver.get(url)

# 等待页面加载完成
time.sleep(1)
link_selector = "#sub_content div.wrap_contarea div.tbl_box.tbl_board table tbody td.left dl dt a"
link_elements = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, link_selector))
)

# 看了一下，最多467页
all_page_num = 467
now_page_num = 1

while now_page_num < all_page_num:
    # 切换页数
    driver.execute_script(f"""
        searchAction('inspectMain.jsp', {now_page_num});
    """)

    link_selector = "#sub_content div.wrap_contarea div.tbl_box.tbl_board table tbody td.left dl dt a"
    link_elements = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, link_selector))
    )
    all_num = len(link_elements)
    now_num = 0


    # 循环点击每个标题链接元素，并在新页面上获取表格内的 DOM 元素
    while now_num < all_num:
        # 使用 CSS 选择器 重新定位标题链接元素
        link_selector = "#sub_content div.wrap_contarea div.tbl_box.tbl_board table tbody td.left dl dt a"
        link_elements = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, link_selector))
        )

        # 如果没有找到链接元素，说明已经处理完所有链接，退出循环
        if not link_elements:
            break

        # 获取第一个链接元素并点击
        link_element = link_elements[now_num]
        link_element.click()

        time.sleep(.5)

        # 切换到 iframe 框架
        iframe_selector = "#sub_content iframe"
        iframe_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, iframe_selector))
        )
        driver.switch_to.frame(iframe_element)

        # 在 iframe 框架内获取表格内的 DOM 元素
        table_selector = "table"
        table_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, table_selector))
        )
        # print(table_element)

        # 搜集一个 previous_case_number
        try:
            previous_case_number_ele = table_element.find_element(By.CSS_SELECTOR, "#eleSuitCaseNo1 > p")
            print(f"previous_case_number : {previous_case_number_ele.text}")
        except Exception as e:
            print("不存在previous_case_number")

        # 你在这里去拿别的数据
        # ...

        # time.sleep(2)
        print(f"第{now_num} 项 数据收集完成")
        now_num += 1

        driver.back()

    print(f"第{now_page_num} 页 数据收集完成")
    now_page_num +=1 # 页数+1

# 关闭 WebDriver 对象，释放资源
driver.quit()
