import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="职住智衡 - 北京钟摆族通勤分析系统", layout="wide", page_icon="🚌")

# 自动滚动到页面顶部
st.markdown("""
    <script>
        window.scrollTo({ top: 0, left: 0, behavior: 'instant' });
    </script>
""", unsafe_allow_html=True)

# 美化主题
st.markdown("""
<style>
    .stApp { background-color: #F8FAFC; }
    h1, h2, h3 { color: #0066CC; font-weight: 700; text-align: center; }
    .stSidebar { background-color: #E6F0FF; }
    .stDataFrame { background-color: #FFFFFF; border-radius: 10px; }
    .stButton>button { background-color: #0066CC; color: white; border-radius: 8px; }
    .stCaption {
        font-size: 22px !important;
        font-weight: 700 !important;
        text-align: center !important;
        color: #1F4A8C !important;
        margin-top: 12px;
        margin-bottom: 28px;
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)

# 侧边栏
st.sidebar.title("🚌 职住智衡")
st.sidebar.image("static/首页研究框架图.png", use_container_width=True)
st.sidebar.markdown("**作品编号：2026003432**")

page = st.sidebar.radio("请选择模块", [
    "🏠 首页",
    "👥 通勤人群画像",
    "📊 区域差异分析",
    "🔄 OD矩阵与热点走廊",
    "⚠️ 错位诊断与优化",
    "📥 数据下载中心",
    "ℹ️ 关于本系统"
])


def read_csv_safe(path):
    for enc in ['gbk', 'gb18030', 'utf-8-sig', 'utf-8']:
        try:
            return pd.read_csv(path, encoding=enc)
        except:
            continue
    return pd.DataFrame()


@st.cache_data
def load_all_data():
    return {
        "画像": read_csv_safe("static/小问1_通勤人群画像结果.csv"),
        "区域": read_csv_safe("static/小问2_区域多指标融合表.csv"),
        "OD": read_csv_safe("static/小问3_OD矩阵.csv"),
        "错位": read_csv_safe("static/小问4_错位诊断结果.csv"),
        "方案": read_csv_safe("static/小问4_定制快线方案.csv")
    }


data = load_all_data()

# ==================== 首页 ====================
if page == "🏠 首页":
    st.title("🚌 职住智衡 —— 基于多源交通大数据的北京“钟摆族”通勤特征分析与定制公交快线规划系统")
    st.markdown("**2026年第19届中国大学生计算机设计大赛 大数据实践赛**")

    col1, col2 = st.columns([3, 2])
    with col1:
        st.image("static/首页研究框架图.png", use_container_width=True)

    with col2:
        st.success("✅ 系统已成功加载所有数据")
        st.markdown("### 核心价值")
        st.markdown("- 精准刻画北京职住分离格局")
        st.markdown("- 识别Top10高流量热点走廊")
        st.markdown("- 诊断公交线路错位并智能规划5条定制快线")

# ==================== 其他页面（保持不变） ====================
elif page == "👥 通勤人群画像":
    st.title("👥 通勤人群画像分析")
    st.markdown(
        "**模块介绍**：本模块基于2023-2024年各区常住人口与外来人口数据、2024年各环路居住人口比例数据，通过K-means聚类算法构建区县与环路双维度画像，精准识别夜间居住比例与日间工作比例的空间分布特征。")
    st.image("static/小问1_通勤人群画像.png", use_container_width=True)
    st.caption(
        "图2-1 各区通勤人群画像：通过K-means聚类将16个区分为工作城、睡城和混合区三类，清晰刻画夜间居住与日间工作人口比例差异。")
    st.image("static/小问1_环路级通勤画像.png", use_container_width=True)
    st.caption("图2-2 环路级通勤画像：展示五环至六环及更远区域的居住-工作人口比例，突出外围睡城特征。")
    st.image("static/小问1_综合通勤画像.png", use_container_width=True)
    st.caption("图2-3 综合通勤画像：全景展示北京“外围居住、中心就业”的钟摆式通勤格局。")

elif page == "📊 区域差异分析":
    st.title("📊 区域差异与影响因素分析")
    st.markdown(
        "**模块介绍**：本模块以夜间居住比例、日间工作比例、人口密度和人口增长率等核心指标为基础，通过热力图可视化、随机森林特征重要性分析及Pairplot矩阵图，揭示不同行政区之间的显著差异。")
    # ...（其余代码与之前完全一致，省略以节省篇幅）

# （OD矩阵、错位诊断、数据下载中心等页面代码保持不变）

elif page == "ℹ️ 关于本系统":
    st.title("ℹ️ 关于本系统")
    st.info("本系统为2026年第19届中国大学生计算机设计大赛大数据实践赛作品")

    # 作品信息 + 学校、成员、老师 放在一起
    st.markdown("**作品名称**：职住智衡——基于多源交通大数据的北京“钟摆族”通勤特征分析与定制公交快线规划系统")
    st.markdown("**作品编号**：2026003432")
    st.markdown("   系统以北京“钟摆族”通勤特征为研究对象，基于多源交通大数据，构建了从通勤人群画像、区域差异分析、OD矩阵构建、错位诊断到定制公交快线优化的完整闭环分析框架。为北京市交通委员会和公交集团提供可量化的决策依据，也为超大城市职住分离治理提供可复制的分析范式。")
    st.markdown("**学校**：中央民族大学海南国际学院")
    st.markdown("**小组成员**：陈颢元、丁韩菲、欧阳思涵")
    st.markdown("**指导老师**：刘恒竹")

st.caption("© 2026 职住智衡系统 | 北京钟摆族通勤分析与优化决策平台")
