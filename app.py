from embeddings import EmbeddingModel
from vector_store import VectorStore
from notes_manager import NotesManager
import numpy as np

embedding_model = EmbeddingModel()

notes_manager = NotesManager()

notes = notes_manager.load_notes()

if len(notes) > 0:
    embeddings = embedding_model.encode(notes)

    vector_store = VectorStore(len(embeddings[0]))
    vector_store.add_embeddings(embeddings)
else:
    vector_store = VectorStore(384)


while True:

    print("\n1. Add Note")
    print("2. Search Notes")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        note = input("Enter note: ")
        notes_manager.save_note(note)

        emb = embedding_model.encode([note])
        vector_store.add_embeddings(emb)

        print("Note saved!")

    elif choice == "2":

        query = input("Search query: ")

        query_embedding = embedding_model.encode([query])

        distances, indices = vector_store.search(
            np.array(query_embedding), k=3
        )

        notes = notes_manager.load_notes()

        print("\nRelevant Notes:\n")

        for i in indices[0]:
            if i < len(notes):
                print("-", notes[i])

    elif choice == "3":
        break