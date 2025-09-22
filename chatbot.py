# Importando as classes necessárias do LangChain
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama  # <-- LINHA ATUALIZADA
from langchain_core.output_parsers import StrOutputParser

print("Iniciando o chatbot local... Pressione Ctrl+C para sair.")

# 1. Instanciando o Modelo
# A criação do objeto llm continua exatamente a mesma.
llm = ChatOllama(model="llama3")

# 2. Criando o Template do Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um assistente prestativo. Responda à pergunta do usuário da melhor forma possível em português."),
    ("user", "{pergunta}")
])

# 3. Criando um Parser de Saída
output_parser = StrOutputParser()

# 4. Montando a Cadeia (Chain)
chain = prompt | llm | output_parser

# 5. Loop de Interação com o Usuário
try:
    while True:
        user_input = input("Você: ")
        if user_input.lower() in ["sair", "exit", "quit"]:
            print("Chatbot encerrado.")
            break

        response = chain.invoke({"pergunta": user_input})
        print(f"Assistente: {response}")

except KeyboardInterrupt:
    print("\nChatbot encerrado pelo usuário.")