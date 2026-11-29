"""Οι επιλογές της εφαρμογής: ποιο AI είναι ο «εγκέφαλος» (CLI) και ποιο μοντέλο γράφει τον κώδικα (Aider)."""

# ---------------------------------------------------------------------------------------------------------
# Εγκέφαλοι: CLI που σχεδιάζουν, τρέχουν εντολές (aider, git, tests) και ελέγχουν.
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

# ---------------------------------------------------------------------------------------------------------
# Χέρια: το μοντέλο που χρησιμοποιεί το Aider για να γράψει τον κώδικα.
#   prefix:  το πρόθεμα του Aider/LiteLLM για τον πάροχο
#   key:     η μεταβλητή περιβάλλοντος για το κλειδί API ("" = δεν χρειάζεται)
#   base:    μεταβλητή για διεύθυνση server (Ollama / δικός σου server)
#   models:  προτάσεις (μπορείς να γράψεις όποιο θέλεις)
# ---------------------------------------------------------------------------------------------------------
CODERS = {
    "self": {"label": "Ο ίδιος ο εγκέφαλος (μόνο συνδρομή)", "prefix": "", "key": "", "models": [],
             "note": "Χωρίς κλειδί και χωρίς Aider: το CLI γράφει μόνο του τον κώδικα με τη συνδρομή σου "
                     "(Google / Claude Pro / ChatGPT Plus). Η εφαρμογή κάνει commit μετά από κάθε απάντηση."},
    "gemini": {"label": "Google Gemini API", "prefix": "gemini/", "key": "GEMINI_API_KEY",
               "models": ["gemini-2.5-flash", "gemini-2.5-pro"],
               "note": "Δωρεάν κλειδί από aistudio.google.com"},
    "openai": {"label": "OpenAI", "prefix": "openai/", "key": "OPENAI_API_KEY",
               "models": ["gpt-4.1", "gpt-4.1-mini", "o4-mini"], "note": "platform.openai.com"},
    "anthropic": {"label": "Anthropic Claude", "prefix": "anthropic/", "key": "ANTHROPIC_API_KEY",
                  "models": ["claude-sonnet-4-5", "claude-haiku-4-5"], "note": "console.anthropic.com"},
    "deepseek": {"label": "DeepSeek", "prefix": "deepseek/", "key": "DEEPSEEK_API_KEY",
                 "models": ["deepseek-chat", "deepseek-reasoner"], "note": "Πολύ φθηνό, platform.deepseek.com"},
    "openrouter": {"label": "OpenRouter (εκατοντάδες μοντέλα)", "prefix": "openrouter/", "key": "OPENROUTER_API_KEY",
                   "models": ["qwen/qwen3-coder", "deepseek/deepseek-chat-v3.1", "moonshotai/kimi-k2"],
                   "note": "Ένα κλειδί για όλα· έχει και δωρεάν μοντέλα (:free). openrouter.ai"},
    "groq": {"label": "Groq (πολύ γρήγορο)", "prefix": "groq/", "key": "GROQ_API_KEY",
             "models": ["moonshotai/kimi-k2-instruct", "openai/gpt-oss-120b"], "note": "Δωρεάν όρια, console.groq.com"},
    "mistral": {"label": "Mistral", "prefix": "mistral/", "key": "MISTRAL_API_KEY",
                "models": ["codestral-latest", "devstral-medium-latest"], "note": "console.mistral.ai"},
    "xai": {"label": "xAI Grok", "prefix": "xai/", "key": "XAI_API_KEY",
            "models": ["grok-code-fast-1", "grok-4"], "note": "console.x.ai"},
    "custom": {"label": "Άλλος server συμβατός με OpenAI", "prefix": "openai/", "key": "OPENAI_API_KEY",
               "base": "OPENAI_API_BASE", "models": [],
               "note": "π.χ. LM Studio, vLLM, Together, Fireworks: βάλε διεύθυνση (…/v1) και όνομα μοντέλου"},
    "ollama": {"label": "Ollama (τοπικό, προαιρετικά)", "prefix": "ollama_chat/", "key": "", "base": "OLLAMA_API_BASE",
               "models": ["qwen3-coder:30b", "devstral", "gpt-oss:20b"], "note": "Μόνο αν έχεις Ollama"},
}
