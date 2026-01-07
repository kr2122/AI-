from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser



# ========== 1. 创建 FastAPI ==========
app = FastAPI()

# ========== 2. 解决 CORS（非常关键） ==========
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # 开发阶段直接 *
    allow_credentials=True,
    allow_methods=["*"],        # 允许 OPTIONS / POST
    allow_headers=["*"],
)

# ========== 3. OpenAI 客户端 ==========
client = ChatOpenAI(
    model="DeepSeek-R1",  # 聊天模型名称（正确）
    temperature=0,          # 生成随机性，0表示确定性最高
    api_key="sk-5hmjTgNvEwpzxliLy8Ub6SBkjdt5GkotJUcr9Y8HoW8CQ7bX",
    base_url="https://api2.aigcbest.top/v1"
)
# ========== 4. 数据模型 ==========
class TranslateRequest(BaseModel):
    text: str
    source_lang: str = "auto"
    target_lang: str = "zh"

class TranslateResponse(BaseModel):
    translated_text: str

# ========== 5. 翻译接口 ==========
@app.post("/translate", response_model=TranslateResponse)
                                                                     
def translate(req: TranslateRequest):
    prompt = ChatPromptTemplate.from_template("""
请将以下文本翻译成 {target_lang}，只返回翻译结果，不要解释：
文本：
{text}
""") 
    parser = StrOutputParser()
    chain = prompt | client | parser

    result = chain.invoke({"text": req.text, "target_lang": req.target_lang})

    return TranslateResponse(translated_text=result)

# ========== 6. 启动应用 ==========
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
