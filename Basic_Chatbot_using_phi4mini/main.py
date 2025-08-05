from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template="""

Answer the question below

here is the conversation history: {context}

Question: {question}

Answer:

"""

model=OllamaLLM(model='phi4-mini')
prompt=ChatPromptTemplate.from_template(template)

#chain of the two operation so prompt will be the question and context provided and model will be invoked automatically
chain= prompt | model

def handle_convo():
    context=""
    print("welcome")
    while True:
        user_input=input("enter:")
        if user_input.lower()=="exit":
            break

        result=chain.invoke({"context" : context, "question" : user_input})
        print("Bot:",result)
        context+=f"\n User: {user_input}\n AI: {result}"

if __name__=="__main__":
    handle_convo()
