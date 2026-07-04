import pandas as pd
import numpy as np
import faiss
import gradio as gr
from sentence_transformers import SentenceTransformer

# ===============================
# Load AI Model
# ===============================
print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# ===============================
# Load Your CSV
# ===============================
data = pd.read_csv("csv.csv")

# Keep only the required columns
data = data[["Question", "Answer"]]

# Remove empty rows
data = data.dropna()

print(f"Loaded {len(data)} FAQs")

# ===============================
# Create Embeddings
# ===============================
print("Creating embeddings...")

faq_embeddings = model.encode(
    data["Question"].tolist(),
    convert_to_numpy=True
)

# ===============================
# Create FAISS Index
# ===============================
dimension = faq_embeddings.shape[1]

faq_index = faiss.IndexFlatL2(dimension)
faq_index.add(np.array(faq_embeddings).astype("float32"))

print("Index Ready!")

# ===============================
# Search Function
# ===============================
def search_faq(query):

    if query.strip() == "":
        return "Please enter a question."

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    distances, indices = faq_index.search(query_embedding, k=1)

    index = indices[0][0]

    question = data.iloc[index]["Question"]
    answer = data.iloc[index]["Answer"]

    return f"""
📌 Similar Question

{question}

---------------------------------------

✅ Answer

{answer}
"""

# ===============================
# Gradio UI
# ===============================
demo = gr.Interface(
    fn=search_faq,

    inputs=gr.Textbox(
        label="Ask a Question",
        placeholder="Type your question here...",
        lines=2
    ),

    outputs=gr.Textbox(
        label="Answer",
        lines=10
    ),

    title="🤖 Website FAQ Assistant",

    description="Ask any question about the website. The AI finds the closest FAQ using Sentence Transformers and FAISS.",

    theme=gr.themes.Soft()
)

demo.launch(share=True)