from flask import Flask, render_template, request

from utils.pdf_reader import extract_text_from_pdf
from utils.chunking import chunk_text
from utils.embeddings import generate_embedding
from utils.llms import generate_answer

from utils.vector_store import (
    clear_vector_store,
    store_embeddings,
    search_similar_chunks
)

import os


app = Flask(__name__)


UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_pdf():

    # Check whether file is selected
    if "pdf_file" not in request.files:
        return "No file selected"

    file = request.files["pdf_file"]

    if file.filename == "":
        return "Please choose a PDF"

    # Save uploaded PDF
    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    # Extract text from PDF
    pdf_text = extract_text_from_pdf(filepath)

    # Split text into chunks
    chunks = chunk_text(pdf_text)

    # Check if chunks were created
    if not chunks:
        return "No text could be extracted from the PDF."

    # Generate embeddings for each chunk
    embeddings = []

    for chunk in chunks:
        embedding = generate_embedding(chunk)
        embeddings.append(embedding)

    print("=" * 50)
    print("Total Chunks:", len(chunks))
    print("Total Embeddings:", len(embeddings))
    print("=" * 50)

    # Clear previous PDF data
    clear_vector_store()

    # Store current PDF chunks and embeddings
    store_embeddings(chunks, embeddings)

    print("Stored", len(chunks), "chunks in ChromaDB")

    # Print chunks in terminal
    for i, chunk in enumerate(chunks):

        print(f"\nChunk {i + 1}")
        print("-" * 30)
        print(chunk[:200])

    # Show upload success and question form
    return f"""
    <h2>✅ {file.filename} uploaded successfully.</h2>

    <h3>Total Chunks: {len(chunks)}</h3>

    <h3>Ask a Question</h3>

    <form action="/ask" method="POST">

        <input
            type="text"
            name="question"
            placeholder="Ask a question about the PDF"
            required
            style="width: 400px; padding: 10px;"
        >

        <button type="submit">
            Ask Question
        </button>

    </form>

    <h3>First Chunk:</h3>

    <pre>{chunks[0]}</pre>
    """


@app.route("/ask", methods=["POST"])
def ask_question():

    # Get user's question
    question = request.form["question"]

    print("=" * 50)
    print("User Question:", question)
    print("=" * 50)

    # Generate embedding for the question
    question_embedding = generate_embedding(question)

    # Search ChromaDB for similar chunks
    relevant_chunks = search_similar_chunks(
        question_embedding,
        top_k=3
    )

    print(
        "Relevant Chunks Found:",
        len(relevant_chunks)
    )

    # Combine retrieved chunks into context
    context = "\n\n".join(relevant_chunks)

    # Generate final answer using Gemini
    answer = generate_answer(
        question,
        context
    )

    # Display result using result.html
    return render_template(
        "result.html",
        question=question,
        answer=answer,
        context=context
    )


if __name__ == "__main__":
    app.run(debug=True)