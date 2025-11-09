#!/usr/bin/env python3
"""
Streamlit应用启动脚本
"""
import sys
import os
from pathlib import Path

# 确保项目根目录在Python路径中
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 设置环境变量
os.environ['PYTHONPATH'] = str(project_root)

if __name__ == "__main__":
    import streamlit.web.cli as stcli

    # Streamlit启动参数
    sys.argv = [
        "streamlit",
        "run",
        str(project_root / "streamlit_app" / "main.py"),
        "--server.port=8501",
        "--server.address=0.0.0.0",
        "--server.headless=false"
    ]

    stcli.main()
