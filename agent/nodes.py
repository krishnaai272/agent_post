from agent.state import AgentState
from agent.tools import retrieve_docs, summarize, generate_linkedin_post
from evaluation.reflection import reflect
from llm.groq_client import generate
from agent.tools import get_all_docs, summarize

# -----------------------------
# Retrieval Node
# -----------------------------
def retrieve_node(state: AgentState) -> dict:
    docs = retrieve_docs(state.question)
    return {
        "retrieved_docs": docs
    }

# -----------------------------
# Summarization Node
# -----------------------------


def summarize_node(state):
    docs = get_all_docs()

    if not docs:
        return {
            "answer": "No documents available for summarization."
        }

    text = "\n".join(docs)
    summary = summarize(text)

    return {
        "answer": summary
    }

# -----------------------------
# LinkedIn Post Node
# -----------------------------
def linkedin_node(state):
    docs = get_all_docs()

    if not docs:
        return {
            "answer": "No documents available to generate a LinkedIn post."
        }

    text = "\n".join(docs)
    post = generate_linkedin_post(text)

    return {
        "answer": post
    }

# -----------------------------
# Reflection Node
# -----------------------------
def reflect_node(state: AgentState) -> dict:
    reflection = reflect(state.answer)
    return {
        "reflection": reflection
    }

def qa_node(state: AgentState) -> dict:
    if not state.retrieved_docs:
        return {
            "answer": "No relevant documents found to answer the question."
        }

    context = "\n".join(state.retrieved_docs)

    answer = generate(
        prompt="Answer the user's question using the provided context.",
        context=f"Question: {state.question}\n\nContext:\n{context}"
    )

    return {
        "answer": answer
    }