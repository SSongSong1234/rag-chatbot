import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

st.title("📄 문서 Q&A 챗봇")
st.write("PDF를 업로드하고 질문해보세요!")

uploaded_file = st.file_uploader("PDF 파일 업로드", type="pdf")

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    loader = PyPDFLoader("temp.pdf")
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)

    st.success(f"✅ 문서 로드 완료! ({len(chunks)}개 청크로 분할됨)")

    question = st.text_input("질문을 입력하세요")

    if question:
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
        related_docs = retriever.invoke(question)
        context = "\n\n".join([doc.page_content for doc in related_docs])

        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        messages = [
            SystemMessage(content=f"아래 문서를 참고해서 질문에 답해줘:\n\n{context}"),
            HumanMessage(content=question)
        ]
        answer = llm.invoke(messages)

        st.write("### 💬 답변")
        st.write(answer.content)