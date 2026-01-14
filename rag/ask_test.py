from rag.rag_pipeline import ask_question

query = "What are DGCA rules for drone operations in India?"

response = ask_question(query)

print("\n🤖 AI Answer:\n")
print(response["answer"])

print("\n📚 Sources:")
for s in response["sources"]:
    print("-", s)
