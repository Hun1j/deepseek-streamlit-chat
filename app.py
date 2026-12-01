# 侧边栏
import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json
from dotenv import load_dotenv  # 导入环境变量加载函数



print("<----------> 重新执行此文件，渲染展示页面")

# 设置页面配置项
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    layout="centered",  #布局
    initial_sidebar_state="expanded",  # 控制侧边栏状态
    menu_items={ }
)

# 保存会话信息函数
def save_session():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "ai_name": st.session_state.ai_name,
            "nature": st.session_state.nature,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages,
        }

        # 如果session目录不存在，则创建目录
        if not os.path.exists("session"):
            os.mkdir("session")

        # 保存会话数据
        with open(f"session/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

# 生成会话标识函数
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 加载所有的会话列表信息
def load_sessions():
    session_list = []
    # 加载sessions目录下的所有json文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5])

    session_list.sort(reverse=True) # 按时间排序，最新在最前面
    return session_list

# 加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            # 读取会话数据
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.ai_name = session_data["ai_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_data["current_session"]
    except Exception:
        st.error("加载会话失败")

# 删除指定会话信息
def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json") # 删除会话文件
            st.success(f"会话 {session_name} 已删除")
            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                st.session_state.current_session = generate_session_name()
    except Exception:
        st.error("删除会话失败")

# 大标题
st.title("AI智能伴侣")

# Logo
st.logo("./resource/Logo.jpg")

# 系统提示词
system_prompt = f"""
        你叫 %s，现在是用户的真实伴侣，请完全代入伴侣角色。
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用 ❤️ 🌸 等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容，要充分体现伴侣的性格特征
        伴侣性格：
            - %s
        你必须严格遵守上述规则来回复用户。
    """

# 创建AI大模型交互的客户端对象（'DEEPSEEK_API_KEY' 环境变量的名字，值就是DeepSeek的API_KEY的值）
load_dotenv()  # 加载 .env 文件
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com",
)

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
# 初始化昵称和性格
if "ai_name" not in st.session_state:
    st.session_state.ai_name = "小桃"
if "nature" not in st.session_state:
    st.session_state.nature = "傲娇可爱、带点病娇的猫娘"
# 会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()

# 展示聊天信息
st.text(f"会话名称：{st.session_state.current_session}")
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # elif message["role"] == "assistant":
    #     st.chat_message("assistant").write(message["content"])

# 左侧侧边栏 - with：Streamlit中上下文管理器
with st.sidebar:
    # 会话信息
    st.subheader("AI控制面板")

    # 新建会话
    if st.button("新建会话", width = "stretch", icon = "✏️"):
        if st.session_state.messages: # 非空True，否则False
            save_session()  # 保存当前会话信息
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            st.rerun()  # 重新渲染页面

    # 会话历史
    st.text("历史会话")
    session_list = load_sessions()
    for session in session_list:
        col1, col2 = st.columns([4, 1])
        with col1:
            # 点击会话按钮，加载会话信息
            # 三元运算符：如果条件为真，则返回第一个表达式的值；否则，返回第二个表达式的值-->语法：值1if条件else值2
            if st.button(session, width = "stretch", icon = "📄", key = f"load_{session}", type = "primary" if session == st.session_state.current_session else "secondary"):
                load_session(session)
                st.rerun()
        with col2:
            # 点击删除按钮，删除会话信息
            if st.button("", width = "stretch", icon = "❌", key = f"delete_{session}"):
                delete_session(session)
                st.rerun()

    # 分隔线
    st.divider()

    # 伴侣信息
    st.subheader("伴侣信息")
    ai_name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.ai_name)
    if ai_name:
        st.session_state.ai_name = ai_name
    nature = st.text_area("性格", placeholder="请输入性格", value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

# 消息输入框
prompt = st.chat_input("请输入你的问题")
if prompt: # 字符串会自动跳转为布尔值，如果字符串不为空，就为True；否则为False
    st.chat_message("user").write(prompt)
    print("-----------> 调用AI大模型，提示词：", prompt)
    # 保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 调用AI大模型
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content":system_prompt % (st.session_state.ai_name, st.session_state.nature)},
            *st.session_state.messages,
        ],
        stream=True,
        reasoning_effort="low",
        extra_body={"thinking": {"type": "disabled"}}
    )
    # # 打印AI大模型的回复（非流式输出的解析方式）
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # print("<----------- 大模型返回的结果：", response.choices[0].message.content)

    # 打印AI大模型的回复（流式输出的解析方式）
    response_message = st.empty()  # 创建一个空的组件，用于展示大模型返回的结果

    full_response = ""

    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(full_response)


    # 保存AI大模型的回复
    st.session_state.messages.append({"role": "assistant", "content": full_response})

    # 保存当前会话信息
    save_session()
