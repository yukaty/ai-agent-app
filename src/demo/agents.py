import os

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from .prompts import SYSTEM_PROMPT
from .tools import tools


def create_chat_agent():
    llm = ChatOpenAI(
        model="gpt-5-nano",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0,
    )

    # Create agent
    agent = create_agent(
        model=llm,
        system_prompt=SYSTEM_PROMPT,
        tools=tools,

    )

    return agent
