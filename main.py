from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_openai import AzureChatOpenAI
from langchain_ollama import ChatOllama
from tavily import TavilyClient
from langchain_tavily import TavilySearch

#tavily = TavilyClient()

#@tool

#def search(query: str) -> str:
#    """
#    Tool that searches over internet

#    Args:
#        query: The search query.

#    Returns:
#        The search results.
#    """
#    print(f"Searching for {query}")
#    return tavily.search(query=query)


#llm = ChatOpenAI()
llm = ChatOpenAI(
    base_url="https://getronicsagenticopenai.openai.azure.com/openai/v1",
    api_key="2h89iEewbZXRhyThY8R4oblPByPLtTFn8HOhJOE4PH7SuXARl82CJQQJ99CFAC5RqLJXJ3w3AAABACOGeEjv",
    model="gpt-4.1-mini"          
)
#llm = ChatOllama(model="gemma3:4b",temperature=0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from Amit Langchain course")
    result = agent.invoke({"messages": [HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")]})
    print(result)

if __name__ == "__main__":
    main()
