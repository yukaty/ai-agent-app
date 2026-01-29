from langchain_core.tools import Tool

from .vectorstore import build_or_load_vectorstore


def create_search_tool():
    # Load the vector store
    vectorstore = build_or_load_vectorstore()

    # Create a retriever from the vector store with top 3 results
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    def search_docs(query: str) -> str:
        # Get relevant documents
        docs = retriever.invoke(query)
        # Combine the content of the documents
        return "\n\n".join(doc.page_content for doc in docs)

    return Tool(
        name="search_internal_documents",
        description=(
            "Search coffee knowledge base for espresso drinks (latte, cappuccino, etc.), "
            "brewing methods, roast levels, and coffee basics like caffeine and grind size."
        ),
        func=search_docs,
    )


# List of tools to be used by the AI agent
tools = [create_search_tool()]
