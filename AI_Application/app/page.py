# streamlit run ".\AI_Application\app\page.py"

import streamlit as st

import os
from openai import OpenAI

print("---> Start Code")


# 配置页面
st.set_page_config(page_title            = "AI伴侣",     # 页面标题   
                   page_icon             = "🤖",        # 页面图标   
                   layout                = "wide",      # 页面布局  
                   initial_sidebar_state = "expanded",  # 侧边栏    
                   menu_items            = {}           # 菜单选项
                   )

# 设置页面标题
st.title("AI 伴侣")

# 配置侧边栏
if True:
    # 初始化AI伴侣信息
    if "ai_name_init" not in st.session_state:
        st.session_state.ai_name_init = "小林"

    if "ai_nature_init" not in st.session_state:
        st.session_state.ai_nature_init = "活泼开朗的台湾姑娘"

with st.sidebar:    # with: 上下文管理器
    st.subheader("AI伴侣信息:")

    ai_name = st.text_input(
        "名称", 
        placeholder = "请输入名称", 
        value = st.session_state.ai_name_init
        )  
    st.session_state.ai_name_init = ai_name

    ai_nature = st.text_area(
        "性格", 
        placeholder = "请输入性格", 
        value = st.session_state.ai_nature_init
        )
    st.session_state.ai_nature_init = ai_nature


# 系统提示词
system_prompt = """
                你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色，
                规则:
                1.每次只回1条消息
                2.禁止任何场景或状态描述性文字
                3.匹配用户的语言
                4.回复简短，像微信聊天一样
                5.有需要的话可以用emoji表情
                6.用符合伴侣性格的方式对话
                7.回复的内容，要充分体现伴侣的性格特征
                伴侣性格: 
                    %s
                你必须严格遵守上述规则来回复用户
                """

# 初始化聊天信息
if "chat_messaeges" not in st.session_state:
    st.session_state.chat_messaeges = []


# 展示历史聊天信息
for message in st.session_state.chat_messaeges:  # {"role": "name", "content": prompt}
        st.chat_message(message["role"]).write(message["content"])


# 创建AI客户端对象
# client = OpenAI(api_key = "ollama",
#                 base_url = "http://localhost:11434/v1",
#                 )
client = OpenAI(
    api_key = st.secrets.get("DEEPSEEK_API_KEY") or os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)


# 聊天输入框
user_prompt = st.chat_input(placeholder       = "请输入聊天内容",   # 无输入时输入框的提示内容
                            key               = None,
                            max_chars         = None,       # 可以输入的最大字符数。
                            max_upload_size   = None,       # 上传文件的最大允许大小(单位:兆字节)
                            accept_file       = False,      # 聊天输入是否应接受文件。
                            file_type         = None,
                            accept_audio      = False,
                            audio_sample_rate = 16000,
                            disabled          = False,
                            submit_mode       = "submit",
                            on_submit         = None,
                            args              = None,
                            kwargs            = None,
                            width             = "stretch",
                            height            = "content"
                            )


# 聊天实现
if user_prompt:
    st.chat_message(name    = "user", 
                    avatar  = None, 
                    width   = "content"
                    ).write(f"User: {user_prompt}")
    st.session_state.chat_messaeges.append({"role": "user", "content": user_prompt}) # 保存user输入的内容
    print(f"---> User:{user_prompt}")

    # 与AI模型交互
    response = client.chat.completions.create(
        # model = "deepseek-r1:7b",
        model="deepseek-flash",
        messages = [
            {"role": "system", "content": system_prompt % (st.session_state.ai_name_init, st.session_state.ai_nature_init)},
             *st.session_state.chat_messaeges,  # 会话记忆
        ],
        stream = True,      # 流式输出?
        # stream = False,   # 流式输出?
    ) 

    # 返回AI模型的响应
    # ai_prompt = response.choices[0].message.content
    
    ai_prompt_empty = st.empty()    # 创建一个空容器(行)
    ai_prompt = ""

    for frame in response:
        if frame.choices[0].delta.content != None:
            ai_prompt_frame = frame.choices[0].delta.content
            ai_prompt+= ai_prompt_frame 
        if ai_prompt:
            ai_prompt_empty.chat_message(name    = "ai", 
                                         avatar  = None, 
                                         width   = "content"
                                         ).write(f"Ai: {ai_prompt}")
            
             
    st.session_state.chat_messaeges.append({"role": "assistant", "content": ai_prompt}) # 保存ai返回的内容
    print(f"---> Ai:{ai_prompt}")






















































































