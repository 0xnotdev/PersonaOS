# 🧠 PersonaOS

**The "Gold Standard" Persistent Identity Model for AI Workspaces.**

PersonaOS is a zero-dependency, local "Mega-Prompt" OS that lives entirely inside your AI workspace. Instead of superficially mimicking your tone, it silently maps out your **decision-making processes, core values, technical biases, and reasoning trace** to create a true digital doppelganger.

---

## 🌟 Why PersonaOS?
Most "custom instructions" just tell the AI to use specific words. PersonaOS runs a continuous **10-Loop Extraction Engine** in the background while you work, building a massive local JSON database of your cognitive patterns. 

When you ask PersonaOS to generate code or write an email, it routes through a **4-Agent Protocol** to draft, critique, and aggressively rewrite the output until it perfectly matches *how you think*.

## ⚙️ How It Works

### The 10 Background Learning Loops
Whenever you chat with your AI, PersonaOS silently extracts:
1. Vocabulary Frequencies
2. Recurring Phrases
3. Tone (Assertiveness, Directness, Formality)
4. Writing Patterns (Avg Sentence Length, Caps Usage)
5. Persistent Beliefs
6. Trade-off Decisions (Speed vs. Quality)
7. Reasoning Traces (How you break down problems)
8. Analogies
9. Value Hierarchies
10. Example Conversations

### The 4-Agent Generation Protocol
When you trigger the `/persona` command, your AI executes this loop internally:
1. **Memory Curator**: Retrieves your specific traits from the JSON file based on the context (Coding, Email, Planning).
2. **Generator**: Drafts the response using your exact decision-making priorities.
3. **Critic (Anti-Drift)**: Scores the draft against your profile. If similarity < 85%, it forces an internal rewrite and logs the failure to an audit file.
4. **Output**: You get an output that feels genuinely *yours*.

---

## 🚀 Installation & Setup

Because PersonaOS protects your privacy, everything runs locally inside your AI workspace using native `.agents` markdown rules. **No external APIs required.**

### 1. Clone the Repo
Clone this repository into your workspace:
```bash
git clone https://github.com/0xnotdev/PersonaOS.git
```

### 2. Initialize the Memory Database
Copy the blank template memory to instantiate your personal database:
```bash
cp template_memory.json persona_memory.json
```
*(Note: `persona_memory.json` is added to `.gitignore` so your personal traits will never be accidentally pushed to a public repository).*

### 3. Load the System
PersonaOS is driven by the `.agents` folder. Simply ensure the `.agents` folder is in the root of your workspace.
- The `AGENTS.md` file will force your AI to run the background learning loops permanently.
- The `skills/persona_commands/SKILL.md` file installs the `/persona` trigger command.

### 4. Jumpstart the Memory (Optional)
Don't want to wait for the AI to learn your habits organically? Run the ingestion script over your past conversation transcripts!
```bash
# Update the TRANSCRIPT_FILE variable inside the script, then run:
python ingest_history.py
```

---

## 🛠️ Usage Commands

Once installed, your AI will learn silently. When you need it to act as you, use the following commands:

- `/persona interview`: The AI will rapid-fire difficult trade-off scenarios at you to quickly map your values.
- `/persona code [feature]`: Architect or write code exactly how you would.
- `/persona write [topic]`: Write an email or document entirely in your voice.
- `/persona status`: Output a brief summary of what PersonaOS has learned about you so far.

---

## 🧹 Maintenance
Run `python prune_memory.py` once a month to decay the weights of your older vocabulary, ensuring your digital doppelganger evolves alongside you.

## 📄 License
MIT
