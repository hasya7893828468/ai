#!/usr/bin/env python3
import json
import chromadb
from chromadb.utils import embedding_functions

CHROMA_DB_PATH = "./visva_neural_core"
OUTPUT_FILE = "./visva_workspace_dataset.jsonl"

def export_synapse_to_jsonl():
    print(f"⚡ Connecting to Visva Synapse Core at: {CHROMA_DB_PATH}...")
    
    try:
        client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        # 🔧 Added the exact embedding function from your Sovereign core
        embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        collection = client.get_collection(name="system_synapse", embedding_function=embed_fn)
    except Exception as e:
        print(f"❌ Failed to connect. Is the engine running and has it indexed files? Error: {e}")
        return

    print("🧠 Extracting documents and neural dreams...")
    data = collection.get(include=["documents", "metadatas"])
    docs = data.get("documents", [])
    metas = data.get("metadatas", [])
    
    if not docs:
        print("⚠️ No data found in the Synapse Core. The workspace might be empty.")
        return

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for doc, meta in zip(docs, metas):
            record = {
                "instruction": "Analyze the following workspace context:",
                "input": doc,
                "metadata": meta
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            
    print(f"✅ SUCCESS: Exported {len(docs)} neural records to {OUTPUT_FILE}")

if __name__ == "__main__":
    export_synapse_to_jsonl()