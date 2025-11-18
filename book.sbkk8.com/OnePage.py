import requests
from bs4 import BeautifulSoup

def one_page(url, book_name):
    # 目标URL - 替换成您想解析的网址


    # 设置请求头，模拟浏览器访问，避免被拒绝[citation:9]
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    book_list = []

    try:
        # 发送HTTP GET请求
        response = requests.get(url, headers=headers)
        # 检查请求是否成功
        response.raise_for_status()

        # print (response.content.decode("utf-8"))
        # 使用BeautifulSoup解析HTML内容，推荐使用'lxml'解析器
        soup = BeautifulSoup(response.content.decode("gbk"), 'html5lib')

        maincontent1 = soup.find("div",id="maincontent1")


        h1 = maincontent1.find("h1")
        title = h1.text
        print (title)


        content = soup.find("div",id="content")
        p = content.find_all("p")
        content = []
        for tmp_p in p:
            # print (tmp_p.text)

            book = {
                'name': book_name,
                'title': title,
                'content': tmp_p.text
            }
            print(book)
            book_list.append(book)
        # 至此，soup对象已经创建，可以开始提取数据了
        # 下面的数据提取步骤将在这里进行
        # print (soup)
        return book_list

    except requests.exceptions.RequestException as e:
        print(f"请求出错: {e}")