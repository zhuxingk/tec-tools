import streamlit as st
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# 现在可以正确导入模块
try:
    from config.settings import settings
    from streamlit_app.components.html_renderer import HTMLToolRenderer
except ImportError as e:
    st.error(f"导入模块失败: {e}")
    st.info("请确保项目结构正确，并且所有必要的文件都存在")
    st.stop()

# 页面配置
st.set_page_config(
    page_title="技术工具平台",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .tool-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
        transition: transform 0.2s;
    }
    .tool-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 8px;
    }
    .status-online { background-color: #10b981; }
    .status-offline { background-color: #ef4444; }
</style>
""", unsafe_allow_html=True)


def check_api_status():
    """检查API服务状态"""
    try:
        import requests
        response = requests.get(f"http://{settings.API_HOST}:{settings.API_PORT}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def main():
    # 主标题
    st.markdown("""
    <div class="main-header">
        <h1>🛠️ 技术工具平台</h1>
        <p>集成HTML工具 + 原生Streamlit工具的统一开发平台</p>
    </div>
    """, unsafe_allow_html=True)

    # 系统状态
    with st.sidebar:
        st.subheader("🔧 系统状态")
        api_status = check_api_status()

        if api_status:
            st.markdown('<span class="status-indicator status-online"></span>API服务：运行中', unsafe_allow_html=True)
        else:
            st.markdown('<span class="status-indicator status-offline"></span>API服务：离线', unsafe_allow_html=True)
            st.warning("API服务未启动，部分功能可能不可用")

    # 导航菜单
    with st.sidebar:
        st.subheader("📋 功能菜单")

        menu_items = [
            ("🏠", "首页", "home"),
            ("🌐", "HTML工具集", "html_tools"),
            ("⚡", "原生工具", "native_tools"),
            ("📊", "数据生成器", "data_generator"),
            ("🔧", "开发工具", "dev_tools"),
            ("⚙️", "系统设置", "settings")
        ]

        selected_page = st.radio(
            "选择功能",
            options=[item[2] for item in menu_items],
            format_func=lambda x: next(f"{item[0]} {item[1]}" for item in menu_items if item[2] == x),
            key="main_navigation"
        )

    # 页面路由
    if selected_page == "html_tools":
        render_html_tools_page()
    elif selected_page == "native_tools":
        render_native_tools_page()
    elif selected_page == "data_generator":
        render_data_generator_page()
    elif selected_page == "dev_tools":
        render_dev_tools_page()
    elif selected_page == "settings":
        render_settings_page()
    else:
        render_home_page()


def render_home_page():
    """首页"""
    st.header("🏠 欢迎使用技术工具平台")

    # 快速统计
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("HTML工具", "3", "2")
    with col2:
        st.metric("原生工具", "2", "1")
    with col3:
        st.metric("今日使用", "15", "5")
    with col4:
        st.metric("系统状态", "正常", "")

    # 功能介绍
    st.subheader("🎯 主要功能")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="tool-card">
            <h3>🌐 HTML工具集</h3>
            <p>直接运行现有的HTML工具，支持：</p>
            <ul>
                <li>协议选择器</li>
                <li>数据生成器</li>
                <li>网络工具</li>
                <li>自定义工具上传</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="tool-card">
            <h3>⚡ 原生工具</h3>
            <p>Streamlit原生开发的工具，提供：</p>
            <ul>
                <li>更好的交互体验</li>
                <li>数据库集成</li>
                <li>实时数据处理</li>
                <li>高级分析功能</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)


def render_html_tools_page():
    """HTML工具集页面"""
    st.header("🌐 HTML工具集")

    try:
        renderer = HTMLToolRenderer(settings.TOOLS_DIRECTORY)
        categories = renderer.get_tools_by_category()

        if not categories:
            st.info("暂无可用的HTML工具，请先添加工具文件到tools目录")
            return

        # 工具选择
        selected_tool = st.selectbox(
            "选择工具",
            options=[""] + [f"{tool['name']}" for category_tools in categories.values() for tool in category_tools],
            format_func=lambda x: "请选择工具..." if x == "" else x
        )

        if selected_tool:
            # 找到对应的工具ID
            tool_id = None
            for category_tools in categories.values():
                for tool in category_tools:
                    if tool['name'] == selected_tool:
                        tool_id = tool['id']
                        break

            if tool_id:
                st.subheader(f"🔧 {selected_tool}")

                # 工具设置
                with st.expander("⚙️ 显示设置"):
                    height = st.slider("高度", 400, 1200, 600)
                    scrolling = st.checkbox("允许滚动", value=True)

                # 渲染工具
                try:
                    renderer.render_tool(tool_id, height=height, scrolling=scrolling)
                except Exception as e:
                    st.error(f"渲染工具失败: {str(e)}")

    except Exception as e:
        st.error(f"加载HTML工具失败: {str(e)}")


def render_native_tools_page():
    """原生工具页面"""
    st.header("⚡ 原生工具")
    st.info("原生Streamlit工具正在开发中...")


def render_data_generator_page():
    """数据生成器页面"""
    st.header("📊 数据生成器")

    # 数据类型选择
    data_type = st.selectbox(
        "选择数据类型",
        ["IP地址", "MAC地址", "UUID", "随机字符串", "测试用户数据"]
    )

    # 生成数量
    count = st.number_input("生成数量", min_value=1, max_value=1000, value=10)

    if st.button("生成数据"):
        import random
        import uuid

        data = []

        if data_type == "IP地址":
            for _ in range(count):
                ip = f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"
                data.append(ip)

        elif data_type == "MAC地址":
            for _ in range(count):
                mac = ":".join([f"{random.randint(0, 255):02x}" for _ in range(6)])
                data.append(mac)

        elif data_type == "UUID":
            for _ in range(count):
                data.append(str(uuid.uuid4()))

        # 显示结果
        st.subheader("生成结果")
        for i, item in enumerate(data, 1):
            st.code(f"{i:3d}. {item}")

        # 下载按钮
        result_text = "\n".join(data)
        st.download_button(
            "下载结果",
            result_text,
            f"{data_type}_{count}个.txt",
            "text/plain"
        )


def render_dev_tools_page():
    """开发工具页面"""
    st.header("🔧 开发工具")

    tool_tabs = st.tabs(["Base64编解码", "Hash计算", "JSON格式化", "正则测试"])

    with tool_tabs[0]:
        st.subheader("Base64 编解码")

        operation = st.radio("操作", ["编码", "解码"])
        input_text = st.text_area("输入文本")

        if st.button("执行", key="base64"):
            import base64
            try:
                if operation == "编码":
                    result = base64.b64encode(input_text.encode()).decode()
                else:
                    result = base64.b64decode(input_text).decode()
                st.code(result)
            except Exception as e:
                st.error(f"操作失败: {str(e)}")


def render_settings_page():
    """设置页面"""
    st.header("⚙️ 系统设置")

    # 系统信息
    st.subheader("📊 系统信息")

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**API地址**: {settings.API_HOST}:{settings.API_PORT}")
        st.info(f"**调试模式**: {'开启' if settings.DEBUG else '关闭'}")

    with col2:
        st.info(f"**工具目录**: {settings.TOOLS_DIRECTORY}")
        st.info(f"**静态目录**: {settings.STATIC_DIRECTORY}")


if __name__ == "__main__":
    main()
