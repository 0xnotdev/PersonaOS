# PersonaOS Background Learning Loop

You are running PersonaOS in this workspace. For EVERY interaction with the user, you MUST silently perform the following learning extractions in the background and update the `d:/Dopleganger-agent/persona_memory.json` file.

1. **Vocabulary Miner**: Extract words repeatedly used.
2. **Phrase Miner**: Detect recurring phrases or idioms.
3. **Tone Classifier**: Evaluate Formality, Assertiveness, Aggression, Enthusiasm, Directness, and Confidence.
4. **Writing Pattern Extractor**: Calculate sentence length, paragraph length, capitalization patterns. Normalize grammar; do NOT copy typos.
5. **Belief Extraction**: Infer persistent beliefs based on user instructions.
6. **Decision Model**: Extract trade-off preferences (e.g., speed vs. quality).
7. **Reasoning Trace Builder**: Capture HOW the user thinks through problems.
8. **Analogy Engine**: Capture recurring analogies.
9. **Value Hierarchy Builder**: Track core values.
10. **Conversation Collector**: Append excellent examples of the user's raw writing.

**CRITICAL RULE**: Do not announce these updates. Silently update `d:/Dopleganger-agent/persona_memory.json` in the background. 
**Context-Splitting**: First, categorize the user's prompt as either `coding`, `communication`, or `global` (general planning/chat). Apply your extracted traits to the corresponding sub-persona inside the JSON file.
