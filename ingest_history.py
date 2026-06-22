import json
import re
from collections import Counter
import os

def analyze_transcript(transcript_path, memory_path):
    print(f"Reading {transcript_path}...")
    
    try:
        with open(transcript_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: Could not find {transcript_path}")
        return

    # Load existing memory
    if os.path.exists(memory_path):
        with open(memory_path, 'r', encoding='utf-8') as f:
            memory = json.load(f)
    else:
        print("Error: persona_memory.json not found.")
        return

    vocab_counter = Counter(memory.get("Vocabulary", {}))
    total_sentences = 0
    total_words = 0
    
    print("Extracting user prompts...")
    user_messages = []
    
    for line in lines:
        try:
            step = json.loads(line)
            if step.get("type") == "USER_INPUT" and "content" in step:
                # Clean up the xml tags from the prompt
                content = step["content"]
                content = re.sub(r'<[^>]+>', '', content).strip()
                if content:
                    user_messages.append(content)
        except json.JSONDecodeError:
            continue

    if not user_messages:
        print("No user messages found in transcript.")
        return

    print(f"Analyzing {len(user_messages)} messages for vocabulary and writing patterns...")
    
    for msg in user_messages:
        # Sentence length
        sentences = re.split(r'[.!?]+', msg)
        sentences = [s.strip() for s in sentences if s.strip()]
        total_sentences += len(sentences)
        
        # Word frequency
        words = re.findall(r'\b[a-zA-Z]{3,}\b', msg.lower())
        total_words += len(words)
        
        # Filter out common stop words to get meaningful vocabulary
        stop_words = {'the', 'and', 'that', 'this', 'you', 'for', 'with', 'what', 'like'}
        meaningful_words = [w for w in words if w not in stop_words]
        vocab_counter.update(meaningful_words)

    # Update Memory Dictionary
    memory["Vocabulary"] = dict(vocab_counter.most_common(50))
    
    if total_sentences > 0:
        avg_len = total_words // total_sentences
        memory["WritingPatterns"]["avg_sentence_length"] = avg_len
        
    # Check caps usage
    all_text = " ".join(user_messages)
    upper_count = sum(1 for c in all_text if c.isupper())
    if upper_count < len(all_text) * 0.02:
        memory["WritingPatterns"]["caps_usage"] = "low"
    elif upper_count > len(all_text) * 0.1:
        memory["WritingPatterns"]["caps_usage"] = "high"
    else:
        memory["WritingPatterns"]["caps_usage"] = "medium"

    # Save back
    with open(memory_path, 'w', encoding='utf-8') as f:
        json.dump(memory, f, indent=2)
        
    print("[SUCCESS] Successfully updated persona_memory.json with historical data!")

if __name__ == "__main__":
    # You can change this path to point to any past transcript.jsonl file
    TRANSCRIPT_FILE = r"C:\Users\deban\.gemini\antigravity\brain\102c1d9b-b871-4b43-83f5-3565ca55df6e\.system_generated\logs\transcript.jsonl"
    MEMORY_FILE = r"d:\Dopleganger-agent\persona_memory.json"
    
    analyze_transcript(TRANSCRIPT_FILE, MEMORY_FILE)
