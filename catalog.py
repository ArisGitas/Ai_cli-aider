"""Τα AI CLI που υποστηρίζει το CodeDeck."""

# ---------------------------------------------------------------------------------------------------------
# AI CLI που δουλεύουν πάνω στο project: διαβάζουν, αλλάζουν αρχεία, τρέχουν tests.
#   npm:     πακέτο που εγκαθίσταται στον φάκελο της εφαρμογής (node_modules)
#   exe:     όνομα εκτελέσιμου
#   format:  πώς διαβάζουμε την έξοδο (gemini / claude / codex / text)
#   login:   τι ανοίγει το κουμπί «Σύνδεση» σε τερματικό
#   note:    τι λογαριασμό χρειάζεται
# ---------------------------------------------------------------------------------------------------------
BRAINS = {
    "gemini": {
        "label": "Gemini CLI (Google)",
        "npm": "@google/gemini-cli", "exe": "gemini", "format": "gemini", "login": [],
        "note": "Δωρεάν με λογαριασμό Google (μεγαλύτερα όρια με Google AI Plus/Pro) ή GEMINI_API_KEY.",
    },
    "claude": {
        "label": "Claude Code (Anthropic)",
        "npm": "@anthropic-ai/claude-code", "exe": "claude", "format": "claude", "login": [],
        "note": "Συνδρομή Claude Pro/Max ή ANTHROPIC_API_KEY.",
    },
    "codex": {
        "label": "Codex CLI (OpenAI)",
        "npm": "@openai/codex", "exe": "codex", "format": "codex", "login": ["login"],
        "note": "Συνδρομή ChatGPT Plus/Pro ή OPENAI_API_KEY.",
    },
    "qwen": {
        "label": "Qwen Code (Alibaba)",
        "npm": "@qwen-code/qwen-code", "exe": "qwen", "format": "claude", "login": [],
        "note": "Δωρεάν με λογαριασμό Qwen (qwen.ai) ή κλειδί API συμβατό με OpenAI.",
    },
    "opencode": {
        "label": "OpenCode (οποιοδήποτε μοντέλο)",
        "npm": "opencode-ai", "exe": "opencode", "format": "text", "login": ["auth", "login"],
        "note": "Συνδέεται σε πολλούς παρόχους (OpenAI, Anthropic, Gemini, OpenRouter, Ollama...).",
    },
    "custom": {
        "label": "Άλλο CLI (δική σου εντολή)",
        "npm": "", "exe": "", "format": "text", "login": [],
        "note": "Γράψε την εντολή με {prompt} εκεί που μπαίνει το μήνυμα, π.χ.  mycli run {prompt}",
    },
}
