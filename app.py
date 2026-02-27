import streamlit as st
from groq import Groq

# 1. 페이지 설정
st.set_page_config(page_title="번개 챗봇 AI", page_icon="⚡")
st.title("⚡ 번개 챗봇 AI")
st.caption("Groq의 속도로 코딩을 쉽고 빠르게 알려드려요!")

# 2. API 키 설정 (st.secrets 활용)
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except KeyError:
    st.error("Streamlit Secrets에 'GROQ_API_KEY'가 설정되지 않았습니다.")
    st.stop()

# 3. 대화 기록 초기화 (st.session_state)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "너는 코딩을 아주 쉽게 알려주는 친절한 선생님이야. 복잡한 개념도 비유를 들어서 초등학생도 이해할 수 있게 설명해줘."}
    ]

# 4. 사이드바 - 대화 초기화 버튼
with st.sidebar:
    st.header("설정")
    if st.button("🧹 대화 내용 지우기"):
        st.session_state.messages = [
            {"role": "system", "content": "너는 코딩을 아주 쉽게 알려주는 친절한 선생님이야."}
        ]
        st.rerun()

# 5. 기존 대화 내용 표시 (st.chat_message)
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 6. 사용자 입력 및 AI 답변 생성 (st.chat_input)
if prompt := st.chat_input("질문을 입력하세요..."):
    # 사용자 메시지 저장 및 표시
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Groq API 호출 및 답변 생성
    with st.chat_message("assistant", avatar="⚡"):
        response_placeholder = st.empty()
        full_response = ""
        
        # 모델은 llama-3.3-70b-versatile 사용 (더 높은 성능)
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ],
            stream=True
        )

        for chunk in completion:
            content = chunk.choices[0].delta.content
            if content is not None:
                full_response += content
                response_placeholder.markdown(full_response + "▌")
        
        response_placeholder.markdown(full_response)
    
    # AI 답변 기록 저장
    st.session_state.messages.append({"role": "assistant", "content": full_response})