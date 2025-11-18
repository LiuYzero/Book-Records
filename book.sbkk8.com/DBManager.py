import requests
from bs4 import BeautifulSoup
import psycopg2
from psycopg2 import sql
import os


def get_db_connection():
    """创建并返回数据库连接"""
    try:
        conn = psycopg2.connect(
            host="192.168.1.110",
            database="db_paas",
            user="paas",
            password="paas",
            port="5432"
        )
        return conn
    except Exception as e:
        print(f"数据库连接失败: {e}")
        return None


def create_table_if_not_exists(conn):
    """创建数据表（如果不存在）"""
    try:
        with conn.cursor() as cursor:
            create_table_query = """
            CREATE TABLE IF NOT EXISTS books (
                id SERIAL PRIMARY KEY,
                book_name VARCHAR(255) NOT NULL,
                chapter_title VARCHAR(255) NOT NULL,
                content TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
            cursor.execute(create_table_query)
            conn.commit()
            print("数据表检查/创建完成")
    except Exception as e:
        print(f"创建数据表失败: {e}")
        conn.rollback()


def save_books_to_db(books, conn):
    """将书籍数据存入数据库"""
    if not books:
        print("没有数据需要保存")
        return

    try:
        with conn.cursor() as cursor:
            # 使用批量插入
            insert_query = """
            INSERT INTO books (book_name, chapter_title, content)
            VALUES (%s, %s, %s)
            """

            # 准备数据
            data = [(book['name'], book['title'], book['content']) for book in books]

            # 执行批量插入
            cursor.executemany(insert_query, data)
            conn.commit()

            print(f"成功保存 {len(books)} 条记录到数据库")

    except Exception as e:
        print(f"保存数据到数据库失败: {e}")
        conn.rollback()
