#!/usr/bin/env python3
"""
数据库初始化脚本
"""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import text
from config.database import engine, Base
from app.models import protocol, user, tool_usage  # 导入所有模型


def init_database():
    """初始化数据库"""
    print("🔄 正在创建数据库表...")

    try:
        # 创建所有表
        Base.metadata.create_all(bind=engine)
        print("✅ 数据库表创建成功")

        # 插入初始数据
        insert_initial_data()
        print("✅ 初始数据插入成功")

    except Exception as e:
        print(f"❌ 数据库初始化失败: {str(e)}")
        return False

    return True


def insert_initial_data():
    """插入初始数据"""
    from sqlalchemy.orm import sessionmaker
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        # 插入默认协议数据
        protocols_data = [
            ("HTTP", "应用层", "超文本传输协议", "GET /api/users HTTP/1.1"),
            ("HTTPS", "应用层", "安全的HTTP协议", "https://example.com"),
            ("FTP", "应用层", "文件传输协议", "ftp://ftp.example.com"),
            ("SSH", "应用层", "安全Shell协议", "ssh user@server.com"),
            ("TCP", "传输层", "传输控制协议", "TCP连接建立三次握手"),
            ("UDP", "传输层", "用户数据报协议", "UDP无连接传输"),
        ]

        for name, category, description, example in protocols_data:
            # 检查是否已存在
            existing = session.execute(
                text("SELECT id FROM protocols WHERE name = :name"),
                {"name": name}
            ).fetchone()

            if not existing:
                session.execute(
                    text("""
                         INSERT INTO protocols (name, category, description, example)
                         VALUES (:name, :category, :description, :example)
                         """),
                    {
                        "name": name,
                        "category": category,
                        "description": description,
                        "example": example
                    }
                )

        session.commit()
        print("📊 协议数据插入完成")

    except Exception as e:
        session.rollback()
        print(f"❌ 初始数据插入失败: {str(e)}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    if init_database():
        print("🎉 数据库初始化完成！")
    else:
        print("💥 数据库初始化失败！")
        sys.exit(1)
