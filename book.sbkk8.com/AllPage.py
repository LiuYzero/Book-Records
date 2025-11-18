import time

import requests
from bs4 import BeautifulSoup
from OnePage import one_page
from DBManager import *

# 目标URL - 替换成您想解析的网址
url = "https://book.sbkk8.com/xiandai/bailuyuan/"

# 设置请求头，模拟浏览器访问，避免被拒绝[citation:9]
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

conn = get_db_connection()
create_table_if_not_exists(conn)

try:
    # 发送HTTP GET请求
    response = requests.get(url, headers=headers)
    # 检查请求是否成功
    response.raise_for_status()

    # print (response.content.decode("utf-8"))

    # 使用BeautifulSoup解析HTML内容，推荐使用'lxml'解析器
    soup = BeautifulSoup(response.content.decode("gbk"), 'html5lib')

    mulu = soup.find("div",class_="mulu")

    ul = mulu.find("ul")
    a = ul.find_all("a")
    for tmp_a in a:
        print (tmp_a['href'])
        href = "https://book.sbkk8.com"+tmp_a['href']
        books = one_page(href,"白鹿原")
        print (books)
        save_books_to_db(books,conn)

        time.sleep(5)




except requests.exceptions.RequestException as e:
    print(f"请求出错: {e}")