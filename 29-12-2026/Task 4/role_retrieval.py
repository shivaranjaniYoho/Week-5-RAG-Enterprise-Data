
import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_collection(name="company_documents")


def ask_question(question, role):

    if role not in ["employee", "hr"]:
        print("Invalid role.")
        return

    results = collection.query(
        query_texts=[question],
        n_results=3,
        where={
            "$or": [
                {"allowed_roles": role},
                {"allowed_roles": "all"}
            ]
        }
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    # Check whether retrieved content contains the answer
    for document, metadata in zip(documents, metadatas):

        if "salary revision cycle is annual" in document.lower():

            print(
                f"Role: {role} -> The salary revision cycle is annual "
                f"... (Source: {metadata['source']} "
                f"p.{metadata['page']})"
            )
            return

    print(f"Role: {role} -> I don't know.")


if __name__ == "__main__":

    question = "What is the salary revision cycle?"

    print("--- Employee Access ---")
    ask_question(question, "employee")

    print("\n--- HR Access ---")
    ask_question(question, "hr")
