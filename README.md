# Tandem 🚲

**Two AIs, one project.** A brain AI (Gemini CLI, Claude Code, Codex, Qwen Code, OpenCode or any CLI) plans and
reviews; [Aider](https://aider.chat) writes the code with any model and commits every change.
No GPU needed. Desktop app for Windows and Linux (UI in Greek).

---

Δύο AI δουλεύουν μαζί στο project σου:

```
Εσύ ──► 🧠 Εγκέφαλος (CLI) ── σχέδιο ──► ✋ Aider ── αλλάζει κώδικα + commit
                 ▲                                      │
                 └──── git diff / tests / έλεγχος ◄─────┘
```

- **🧠 Εγκέφαλος:** Gemini CLI · Claude Code · Codex CLI · Qwen Code · OpenCode · ή οποιοδήποτε άλλο CLI.
  Σχεδιάζει, διαβάζει τον κώδικα, τρέχει tests και ελέγχει. Δεν γράφει ο ίδιος στα αρχεία.
- **✋ Κώδικας (Aider):** Gemini API · OpenAI · Anthropic · DeepSeek · OpenRouter · Groq · Mistral · xAI ·
  οποιοσδήποτε server συμβατός με OpenAI · Ollama (προαιρετικά).
  Κάθε αλλαγή γίνεται ξεχωριστό commit, άρα αναιρείται εύκολα.

## Μόνο με τη συνδρομή σου (προεπιλογή)
Στο **✋ Κώδικας** η προεπιλογή είναι **«Ο ίδιος ο εγκέφαλος (μόνο συνδρομή)»**: το CLI γράφει μόνο του τον κώδικα
με τη συνδρομή σου (Google για το Gemini CLI, Claude Pro για το Claude Code, ChatGPT Plus για το Codex) και η
εφαρμογή κάνει **commit μετά από κάθε απάντηση**. Δεν χρειάζεσαι κλειδί API.
Αν θέλεις τον συνδυασμό «εγκέφαλος + Aider», διάλεξε πάροχο για το Aider και βάλε κλειδί.

## Τι χρειάζεσαι
- **Python 3.10, 3.11 ή 3.12** (όχι 3.13: το Aider δεν εγκαθίσταται εκεί). Windows: `winget install Python.Python.3.12`
- **Node.js 20+** για τα CLI. Windows: `winget install OpenJS.NodeJS.LTS`
- Έναν λογαριασμό για το CLI (π.χ. Google για το Gemini CLI). Κλειδί API μόνο αν χρησιμοποιήσεις το Aider
  (π.χ. δωρεάν κλειδί Gemini από [aistudio.google.com](https://aistudio.google.com)).

## Ξεκίνημα
1. Κατέβασε το repo (Code → Download ZIP ή `git clone`).
2. Windows: διπλό κλικ στο **`run.bat`** · Linux/macOS: **`./run.sh`**
   Την πρώτη φορά εγκαθιστά μόνο του το Aider μέσα στον φάκελο (~700 MB, μερικά λεπτά).
3. Στο παράθυρο που ανοίγει (⚙ Ρυθμίσεις):
   - **🧠 Εγκέφαλος:** διάλεξε CLI → «Εγκατάσταση» → «Σύνδεση».
   - **✋ Κώδικας:** διάλεξε πάροχο και μοντέλο, βάλε το κλειδί API.
4. **📁** διάλεξε τον φάκελο του project, γράψε τι θέλεις και πάτα **Αποστολή** (Ctrl+Enter).

Η πάνω μπάρα δείχνει ✅ όταν κάτι είναι έτοιμο και ⚠ όταν λείπει κάτι· η εφαρμογή σου λέει τι ακριβώς.

## Συνδυασμοί που αξίζουν
| Εγκέφαλος | Κώδικας | Κόστος |
|---|---|---|
| Gemini CLI (Google / Google AI Plus) | ο ίδιος | μόνο η συνδρομή |
| Claude Code (Claude Pro) | ο ίδιος | μόνο η συνδρομή |
| Codex CLI (ChatGPT Plus) | ο ίδιος | μόνο η συνδρομή |
| Gemini CLI (λογαριασμός Google) | Gemini API `gemini-2.5-flash` | δωρεάν, με όρια |
| Qwen Code (λογαριασμός Qwen) | OpenRouter `qwen/qwen3-coder` | δωρεάν / πολύ φθηνό |
| Claude Code (Claude Pro) | DeepSeek `deepseek-chat` | συνδρομή + λίγα λεπτά |
| Codex CLI (ChatGPT Plus) | OpenAI `gpt-4.1-mini` | συνδρομή + λίγα λεπτά |
| οποιοσδήποτε | Ollama στο δικό σου PC | δωρεάν, θέλει GPU |

## Ασφάλεια
- Τα κλειδιά API φυλάγονται μόνο στο `~/.tandem.json` στον υπολογιστή σου, ποτέ στο repo.
- Ο εγκέφαλος επιτρέπεται να τρέχει μόνο `aider`, `git` και εργαλεία ανάγνωσης.
- Αναίρεση της τελευταίας αλλαγής: `git reset --hard HEAD~1` (αν δεν έχεις κάνει push).
- Ό,τι στέλνεις πηγαίνει στους παρόχους που διάλεξες· διάβασε τους όρους τους για ιδιωτικό κώδικα.

## Για developers
Όλο το UI είναι στο `app.py`, όλες οι επιλογές στο `catalog.py`. Νέο CLI ή νέος πάροχος = μία εγγραφή εκεί.
Δες `.ai/knowledge/` για αρχιτεκτονική και τις παραμέτρους κάθε CLI.

## Άδεια
MIT. Το Aider και τα CLI έχουν τις δικές τους άδειες και εγκαθίστανται από τις επίσημες πηγές τους.
