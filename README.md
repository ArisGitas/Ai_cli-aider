# CodeDeck 🎛️

**Drive any AI coding CLI from one simple window.** Gemini CLI, Claude Code, Codex CLI, Qwen Code, OpenCode or your
own command, working on your project with **your subscription** (no API keys). Every answer is auto-committed, so
every change can be undone. Windows & Linux, UI in Greek.

---

Δουλεύεις στο project σου με όποιο AI CLI έχεις συνδρομή, από ένα απλό ελληνικό παράθυρο:
- **AI:** Gemini CLI (Google) · Claude Code (Claude Pro) · Codex CLI (ChatGPT Plus) · Qwen Code · OpenCode · δικό σου CLI.
- **Χωρίς κλειδιά API:** μπαίνεις με τον λογαριασμό σου.
- **Ασφαλές:** μετά από κάθε απάντηση η εφαρμογή κάνει **commit**, οπότε κάθε αλλαγή αναιρείται με το κουμπί **«Αναίρεση»**.
- **Οικονομικό:** σύντομες οδηγίες, χωρίς sub-agents/web, συνέχεια της ίδιας συζήτησης και ένδειξη tokens ανά απάντηση.
- Το AI επιτρέπεται να αλλάζει αρχεία μόνο μέσα στο project και να τρέχει μόνο git και εντολές tests/build.

## Τι χρειάζεσαι
- **Python 3.10+** · Windows: `winget install Python.Python.3.12`
- **Node.js 20+** για τα CLI · Windows: `winget install OpenJS.NodeJS.LTS`
- Λογαριασμό στο AI που θα διαλέξεις (π.χ. Google για το Gemini CLI, δωρεάν).

## Ξεκίνημα
1. Κατέβασε το repo (Code → Download ZIP ή `git clone`).
2. Windows: διπλό κλικ στο **`run.bat`** · Linux/macOS: **`./run.sh`**
3. **⚙** → διάλεξε CLI → **Εγκατάσταση** → **Σύνδεση**.
4. **📁** διάλεξε project, γράψε τι θέλεις, **Αποστολή** (Ctrl+Enter).

Η πάνω μπάρα δείχνει ✅ ή ⚠· η εφαρμογή σου λέει ακριβώς τι λείπει.

## Για developers
UI: `app.py` · CLI: `catalog.py` (νέο CLI = μία εγγραφή + παράμετροι στο `brain_args()`).
Επόμενα βήματα: `PLAN.md`. Αρχιτεκτονική και παράμετροι κάθε CLI: `.ai/knowledge/`.

## Άδεια
MIT. Τα CLI έχουν τις δικές τους άδειες και εγκαθίστανται από τις επίσημες πηγές τους (npm).
