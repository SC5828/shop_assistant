import streamlit as st
import random

st.set_page_config(page_title="智能客服助手", layout="wide", page_icon="🛒")

st.title("🛒 智能客服助手")
st.markdown("> 我是您的专属购物顾问，请问有什么可以帮您？")
st.markdown("---")

# 常见问题知识库
qa_database = {
    # 发货相关
    "发货": "亲，我们会在下单后48小时内发货哦！一般快递3天左右送达，偏远地区可能需要5-7天~",
    "多久发货": "亲，我们会在下单后48小时内发货哦！一般快递3天左右送达，偏远地区可能需要5-7天~",
    "什么时候发货": "亲，我们会在下单后48小时内发货哦！一般快递3天左右送达，偏远地区可能需要5-7天~",
    "物流": "您可以在【我的订单】中查看物流信息，或复制单号到快递官网查询。如有异常请及时联系我们~",
    "快递": "我们默认发顺丰/中通/圆通随机，您可以在订单备注中指定快递哦~",
    
    # 退货相关
    "退货": "亲，支持7天无理由退货！请保持商品完好、吊牌未拆，联系客服申请即可。",
    "退款": "亲，退款会在收到退货后3个工作日内原路返回，请耐心等待哦~",
    "换货": "亲，支持换货！请在订单页面申请，或联系客服协助处理。",
    "七天": "支持7天无理由退换货哦！从签收当天开始计算~",
    
    # 尺码相关
    "尺码": "亲，建议参考尺码表！身高体重和平时穿的尺码告诉我们，可以帮您参考哦~",
    "大小": "亲，建议参考尺码表！如果拿不准可以拍下两个尺码，不合适的那件退回来~",
    "尺寸": "详情页有详细的尺寸表哦！建议对照测量后选择~",
    "适合": "亲，方便告诉我您的身高体重吗？我帮您参考一下~",
    
    # 质量相关
    "质量": "亲，我们所有商品都经过严格质检！如有质量问题，我们负责到底，包邮退换！",
    "正品": "100%正品保证！支持专柜验货，假一赔十！",
    "材质": "亲，商品详情页有材质说明哦！如有疑问可以发链接给我帮您查看~",
    
    # 价格相关
    "优惠": "亲，当前店铺有满减活动！加入会员还有专属优惠券哦~",
    "打折": "亲，可以关注店铺领取优惠券！收藏加购还有惊喜~",
    "价格": "亲，价格是浮动滴~建议先加入购物车，降价会收到提醒哦！",
    "贵": "亲，我们的价格已经很优惠啦！不过可以帮您问问能不能申请优惠券~",
    
    # 售后相关
    "坏了": "亲，非常抱歉给您带来不便！请拍照联系客服，我们会尽快为您处理~",
    "投诉": "亲，很抱歉让您不满意了！方便告诉我具体情况吗？我们会认真处理~",
    "客服": "我在呢！有什么可以帮您的吗？",
    
    # 默认回复
    "default": "亲，这个问题我需要问一下同事，稍等哦~或者您也可以去【帮助中心】查看更多。"
}

# 表情和语气
greetings = ["😊 亲，您好！", "🌟 欢迎光临！", "💕 亲爱的顾客您好~", "🌸 有什么可以帮您？"]

# 侧边栏 - 常见问题快捷入口
st.sidebar.header("📋 常见问题")
st.sidebar.markdown("""
点击快速提问：
""")

quick_questions = [
    "什么时候发货？",
    "支持退货吗？",
    "尺码怎么选？",
    "质量有保证吗？",
    "有优惠吗？"
]

for q in quick_questions:
    if st.sidebar.button(q, use_container_width=True):
        st.session_state['quick_question'] = q

st.sidebar.markdown("---")
st.sidebar.caption("💡 提示：输入关键词即可获得智能回复")

# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []
    # 添加欢迎语
    st.session_state.messages.append({"role": "assistant", "content": random.choice(greetings)})

# 处理快捷提问
if 'quick_question' in st.session_state:
    question = st.session_state['quick_question']
    st.session_state.messages.append({"role": "user", "content": question})
    
    # 查找回复
    reply = None
    for keyword, answer in qa_database.items():
        if keyword in question:
            reply = answer
            break
    if not reply:
        reply = qa_database["default"]
    
    st.session_state.messages.append({"role": "assistant", "content": reply})
    del st.session_state['quick_question']

# 显示聊天记录
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 用户输入
if prompt := st.chat_input("请输入您的问题..."):
    # 添加用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 生成回复
    with st.chat_message("assistant"):
        with st.spinner("正在思考..."):
            # 匹配关键词
            reply = None
            for keyword, answer in qa_database.items():
                if keyword in prompt:
                    reply = answer
                    break
            
            if not reply:
                reply = qa_database["default"]
            
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})

# 清空对话按钮
if st.sidebar.button("🗑️ 清空对话", use_container_width=True):
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": random.choice(greetings)})
    st.rerun()

# 统计信息
st.sidebar.markdown("---")
st.sidebar.markdown(f"**📊 今日服务**: {len(st.session_state.messages)//2} 次咨询")

st.markdown("---")
st.caption("🛒 智能客服助手 · 7x24小时在线 | 人工客服请回复「转人工」")