from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_astradb import AstraDBVectorStore
from langchain_core.tools import create_retriever_tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import AgentExecutor, create_tool_calling_agent

from github import fetch_github_readme
from note import note_tool

load_dotenv()


def connect_to_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vstore = AstraDBVectorStore(
        embedding=embeddings,
        collection_name="github",
        api_endpoint=os.getenv("ASTRA_DB_API_ENDPOINT"),
        token=os.getenv("ASTRA_DB_APPLICATION_TOKEN"),
        namespace=os.getenv("ASTRA_DB_KEYSPACE") or None,
    )
    return vstore


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
)

vstore = connect_to_vectorstore()

add_to_vectorstore = input(
    "Do you want to update the readme? (y/N): "
).lower() in ["yes", "y"]


if add_to_vectorstore:
    owner = "Darkblade1995"
    repo = "ui-search-bar"

    docs = fetch_github_readme(owner, repo)

    try:
        vstore.delete_collection()
    except Exception:
        pass

    vstore = connect_to_vectorstore()
    vstore.add_documents(docs)


retriever = vstore.as_retriever(search_kwargs={"k": 1})
retriever_tool = create_retriever_tool(
    retriever,
    "github_search",
    "Search for information about the readme. For any questions about github readme you must use this tool!"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", (
        "You are a helpful assistant. "
        "Use the github_search tool ONCE to find information, then immediately answer the user's question. "
        "Do NOT call the same tool twice. "
        "Be concise and direct in your answer."
    )),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

tools = [retriever_tool, note_tool]
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=3)

while (question := input("Ask a question about Github Readme (q to quit): ")) != "q":
    try:
        result = agent_executor.invoke({"input": question})
        print(result["output"])
    except Exception as e:
        print(f"Error: {e}")
        print("Please try rephrasing your question.")