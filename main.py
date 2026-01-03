from langchain.chat_models import init_chat_model
# from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
import streamlit as st
import time

# load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

llm = init_chat_model(
    "gpt-4o-mini",
    api_key = api_key    
)


st.title("_AI 시인_:sunglasses:")
# st.title("_Streamlit_ is :blue[cool] :sunglasses:")

title = st.text_input("시의 주제를 입력하세요", "겨울 눈 꽃")
st.write("시의 주제 ", title)
if st.button("시작성"):
        
    with st.spinner("Wait for it...", show_time=True):
      

      # result = llm.invoke('Hello')
      # 프롬프트 템플릿 생성
      prompt = ChatPromptTemplate.from_messages([
        ("system","You are a helpful assistant"),
        ("user","{input}")
        ])
      # chain = prompt | llm
      # result = chain.invoke({"input":"안녕하십니꺄"})
      # print(result.content)

      # 문자열 출력파서
      output_parser = StrOutputParser()
      chain = prompt | llm | output_parser
      result = chain.invoke({"input":title+"에 대한 시를 생성해줘"})
      st.write(result)


      # st.title("This is a title")
      # st.title("_Streamlit_ is :blue[cool] :sunglasses:")
