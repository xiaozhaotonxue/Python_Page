# Streamlit: 用来快速基于Python代码构建交互式的web网站(无需掌握前端技术)。

# 引入Streamlit
import streamlit as st

# 页面配置
st.set_page_config(
    page_title="streamlit 入门",
    page_icon="🧊",
    # 布局
    layout="centered",
    # 侧边栏状态
    initial_sidebar_state="expanded",
    # 菜单的信息
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)



# 标题
st.title("布偶猫", text_alignment = "center")
st.header("布偶猫的介绍")
# st.subheader("二级标题")

# 段落文字
st.write("布偶猫，被誉为'猫中仙女'，以其优雅的外表和温顺的性格成为最受欢迎的宠物猫之一")
st.write("它们体型较大，成年后可达10-20斤，拥有深邃的蓝色眼眸和柔顺的中长毛，毛色多为双色、手套色或重点色，宛如戴着一副可爱的面具。")
st.write("最迷人的是其松弛柔软的体态，当你抱起它时，它会像布偶一样全身放松，信赖地偎依在主人怀中。")
st.write("“布偶”之名便由此而来。")

# 图片
st.header("布偶猫的图片")
st.image('./AI_Application/resource/布偶猫图片.jpg')


# 音频
st.audio("./AI_Application/resource/叫声.mp3")



# 视频
st.header("布偶猫的视频")
st.video("./AI_Application/resource/布偶猫视频.mp4")


# Logo
st.logo('AI_Application/resource/Logo.jpg', size = "large")



# 表格
student_data = {
    "姓名":["王林", "李慕婉", "贝罗", "莫厉海", "石萧"],
    "学号":["20260001", "20260002", "20260003", "20260004", "20260005"],
    "语文": [98, 90, 59, 29, 80],
    "数学": [88, 78, 65, 70, 39],
    "英语": [99, 89, 87, 59, 62],
    "总分": [285, 257, 211, 158, 181]
}
st.table(student_data)


# 输入框
title = st.text_input(label = "请输入密码")
st.write(f"姓名为: {title}")
title = st.text_input(label = "请输入", type = "password")
title = st.text_input(label = "请输入", type = "email")
title = st.text_input(label = "请输入", type = "url")
title = st.text_input(label = "请输入", type = "phone")
title = st.text_input(label = "请输入", type = "search")


# 单选按钮



st.radio(label="性别",                  # 提示
         options=('男', '女', '其他'),  # 选项
         index=None,                    # 默认选择 
         key=None, 
         help=None, 
         on_change="rerun", 
         args=None, 
         kwargs=None,
         disabled=False, 
         horizontal=False, 
         captions=None, 
         label_visibility="visible", 
         width="content", 
         bind=None, 
         persist_state=None
         )



# 运行：streamlit run '文件位置'































