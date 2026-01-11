from chunk import chunking
from pdf import pdf
from retrieval import questions
from vector import create_vector_db


Path = "E:\Python book.pdf"

print("Loading PDF...")
text = pdf(Path) #Go for the pdf function

print("Chunking text...")
chunks = chunking(text)   #Go for chunk.py function

print("Creating vector database...")
collection, model = create_vector_db(chunks)   #Go for vector.py function

print("PDF indexed successfully!")  #After the function executed Sucessfully

# ----------User Choice----------
while True:
    print("\nMenu:")
    print("1. Ask one best answer")
    print("2. Ask multiple answers")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "3":
        print("Thank You!")
        break

    question = input("Ask your question: ")

    if choice == "1":
        answers = questions(collection, model, question, top_k=1)
    else:
        answers = questions(collection, model, question, top_k=3)

    print("\nAnswer from PDF:\n")
    for ans in answers:
        print("-", ans[:400], "\n")
