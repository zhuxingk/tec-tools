import streamlit as st
import streamlit.components.v1 as components
import json
import os
from pathlib import Path
from typing import Dict, List, Optional


class HTMLToolRenderer:
    def __init__(self, tools_directory: str = "tools"):
        self.tools_directory = Path(tools_directory)
        self.tools_cache = {}
        self._scan_tools()

    def _scan_tools(self):
        """扫描工具目录，自动发现HTML工具"""
        self.tools_cache = {}

        if not self.tools_directory.exists():
            print(f"工具目录不存在: {self.tools_directory}")
            return

        for tool_dir in self.tools_directory.iterdir():
            if tool_dir.is_dir():
                config_file = tool_dir / "config.json"
                html_file = tool_dir / "index.html"

                if html_file.exists():
                    config = self._load_tool_config(config_file)

                    self.tools_cache[tool_dir.name] = {
                        "name": config.get("name", tool_dir.name.replace("_", " ").title()),
                        "description": config.get("description", ""),
                        "category": config.get("category", "其他"),
                        "icon": config.get("icon", "🔧"),
                        "path": str(html_file),
                        "width": config.get("width", None),
                        "height": config.get("height", 600),
                        "scrolling": config.get("scrolling", True)
                    }
                    print(f"发现工具: {tool_dir.name}")

    def _load_tool_config(self, config_file: Path) -> Dict:
        """加载工具配置文件"""
        if config_file.exists():
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"加载配置文件失败: {config_file}, 错误: {e}")
        return {}

    def get_tools_by_category(self) -> Dict[str, List[Dict]]:
        """按分类获取工具列表"""
        categories = {}
        for tool_id, tool_info in self.tools_cache.items():
            category = tool_info["category"]
            if category not in categories:
                categories[category] = []
            categories[category].append({
                "id": tool_id,
                **tool_info
            })
        return categories


    def render_tool(self, tool_id: str, **kwargs):
        """渲染指定的HTML工具"""
        if tool_id not in self.tools_cache:
            st.error(f"工具 '{tool_id}' 不存在")
            return

        tool_info = self.tools_cache[tool_id]

        try:
            with open(tool_info["path"], 'r', encoding='utf-8') as f:
                html_content = f.read()

            # 处理相对路径
            html_content = self._process_relative_paths(html_content, tool_id)

            # 渲染HTML
            components.html(
                html_content,
                width=kwargs.get("width", tool_info.get("width")),
                height=kwargs.get("height", tool_info.get("height", 600)),
                scrolling=kwargs.get("scrolling", tool_info.get("scrolling", True))
            )

        except Exception as e:
            st.error(f"加载工具失败: {str(e)}")
            with st.expander("🐛 调试信息"):
                st.code(f"工具ID: {tool_id}")
                st.code(f"工具路径: {tool_info['path']}")
                st.code(f"错误信息: {str(e)}")

    def _process_relative_paths(self, html_content: str, tool_id: str) -> str:
        """处理HTML中的相对路径"""
        # 这里可以根据需要处理CSS和JS文件的路径
        return html_content
