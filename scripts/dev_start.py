# #!/usr/bin/env python3
# import subprocess
# import sys
# import time
# import os
# from pathlib import Path
#
#
# def start_services():
#     """启动开发服务"""
#     project_root = Path(__file__).parent.parent
#     os.chdir(project_root)
#
#     print("🚀 启动技术工具平台开发服务...")
#
#     # 启动FastAPI
#     print("📡 启动FastAPI服务...")
#     api_process = subprocess.Popen([
#         sys.executable, "app/main.py"
#     ])
#
#     # 等待API启动
#     time.sleep(3)
#
#     # 启动Streamlit
#     print("🎨 启动Streamlit应用...")
#     streamlit_process = subprocess.Popen([
#         "streamlit", "run", "streamlit_app/main.py"
#     ])
#
#     print("✅ 服务启动完成!")
#     print("📡 FastAPI: http://localhost:8000")
#     print("🎨 Streamlit: http://localhost:8501")
#     print("📖 API文档: http://localhost:8000/docs")
#     print("\n按 Ctrl+C 停止服务")
#
#     try:
#         # 等待用户中断
#         api_process.wait()
#         streamlit_process.wait()
#     except KeyboardInterrupt:
#         print("\n🛑 正在停止服务...")
#         api_process.terminate()
#         streamlit_process.terminate()
#         print("✅ 服务已停止")
#
#
# if __name__ == "__main__":
#     start_services()


# !/usr/bin/env python3
"""
开发环境启动脚本
"""
import sys
import os
import subprocess
import signal
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
os.environ['PYTHONPATH'] = str(project_root)


def start_fastapi():
    """启动FastAPI服务"""
    print("🚀 启动FastAPI服务...")

    cmd = [
        sys.executable, "-m", "uvicorn",
        "app.main:app",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--reload",
        "--log-level", "info"
    ]

    return subprocess.Popen(
        cmd,
        cwd=project_root,
        env=dict(os.environ, PYTHONPATH=str(project_root))
    )


def start_streamlit():
    """启动Streamlit服务"""
    print("🎨 启动Streamlit服务...")

    cmd = [
        sys.executable, "-m", "streamlit", "run",
        "streamlit_app/main.py",
        "--server.port", "8501",
        "--server.address", "0.0.0.0",
        "--server.headless", "false"
    ]

    return subprocess.Popen(
        cmd,
        cwd=project_root,
        env=dict(os.environ, PYTHONPATH=str(project_root))
    )


def signal_handler(signum, frame):
    """信号处理器"""
    print("\n🛑 接收到停止信号，正在关闭服务...")
    sys.exit(0)


def main():
    """主函数"""
    print("🔧 技术工具平台开发环境启动器")
    print("=" * 50)

    # 检查环境
    try:
        from config.settings import settings
        from config.database import check_database_connection

        print(f"✅ 配置加载成功")
        print(f"📊 调试模式: {'开启' if settings.DEBUG else '关闭'}")
        print(f"🗄️ 数据库: {settings.DATABASE_URL}")

        # 检查数据库连接
        if check_database_connection():
            print("✅ 数据库连接正常")
        else:
            print("⚠️ 数据库连接异常，但服务仍会启动")

    except ImportError as e:
        print(f"❌ 配置加载失败: {e}")
        print("请检查config目录下的文件是否存在")
        return 1

    # 注册信号处理器
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    processes = []

    try:
        # 启动服务
        with ThreadPoolExecutor(max_workers=2) as executor:
            # 启动FastAPI
            fastapi_process = start_fastapi()
            processes.append(fastapi_process)

            # 等待FastAPI启动
            time.sleep(3)

            # 启动Streamlit
            streamlit_process = start_streamlit()
            processes.append(streamlit_process)

            print("\n🎉 服务启动完成!")
            print("📡 FastAPI服务: http://localhost:8000")
            print("🎨 Streamlit应用: http://localhost:8501")
            print("📚 API文档: http://localhost:8000/docs")
            print("\n按 Ctrl+C 停止服务")

            # 等待进程结束
            for process in processes:
                process.wait()

    except KeyboardInterrupt:
        print("\n🛑 用户中断，正在停止服务...")
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        return 1
    finally:
        # 清理进程
        for process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            except:
                pass

        print("✅ 所有服务已停止")

    return 0


if __name__ == "__main__":
    sys.exit(main())
