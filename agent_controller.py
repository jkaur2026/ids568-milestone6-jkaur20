import ollama

# TOOL 1: Retriever
def get_info(user_query):
    return f"Retrieved info related to: {user_query}"

# TOOL 2: Summarizer
def summarize_text(text):
    response = ollama.chat(
        model="mistral",
        messages=[{
            "role": "user",
            "content": f"Summarize this: {text}"
        }]
    )
    return response["message"]["content"]

# AGENT CONTROLLER
def agent_run(user_query):
    print(f"\nUser Query: {user_query}")

    # Decision logic
    if "what" in user_query.lower() or "why" in user_query.lower():
        print("Agent Decision: Use Retriever")

        retrieved_data = get_info(user_query)
        print("Retrieved:", retrieved_data)

        print("Agent Decision: Summarize result")
        summary = summarize_text(retrieved_data)

        return summary

    else:
        print("Agent Decision: Direct answer")

        response = ollama.chat(
            model="mistral",
            messages=[{"role": "user", "content": user_query}]
        )
        return response["message"]["content"]

# TEST RUN
if __name__ == "__main__":
    user_query = input("Enter query: ")
    output = agent_run(user_query)
    print("\nFinal Answer:\n", output)