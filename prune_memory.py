import json
import os
import math

def prune_memory(memory_path):
    print(f"Loading memory from {memory_path}...")
    
    if not os.path.exists(memory_path):
        print("Error: persona_memory.json not found.")
        return

    with open(memory_path, 'r', encoding='utf-8') as f:
        memory = json.load(f)

    # Prune each context
    contexts = ["global", "coding", "communication"]
    
    for context in contexts:
        if context in memory and "Vocabulary" in memory[context]:
            vocab = memory[context]["Vocabulary"]
            pruned_vocab = {}
            for word, count in vocab.items():
                new_count = math.floor(count / 2) # Halve the frequency
                if new_count >= 1:
                    pruned_vocab[word] = new_count
                else:
                    print(f"[{context}] Pruning outdated vocabulary: {word}")
            
            memory[context]["Vocabulary"] = pruned_vocab
            
    # Save back
    with open(memory_path, 'w', encoding='utf-8') as f:
        json.dump(memory, f, indent=2)
        
    print("[SUCCESS] Memory successfully pruned to prevent persona drift!")

if __name__ == "__main__":
    MEMORY_FILE = r"d:\Dopleganger-agent\persona_memory.json"
    prune_memory(MEMORY_FILE)
