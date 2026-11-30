"""CodeDeck: δουλεύεις στο project σου με όποιο AI CLI έχεις συνδρομή (Gemini CLI, Claude Code, Codex,
Qwen Code, OpenCode ή δικό σου), από ένα απλό ελληνικό παράθυρο. Το CLI αλλάζει τα αρχεία και η εφαρμογή
κάνει commit μετά από κάθε απάντηση, ώστε όλα να αναιρούνται εύκολα. Χωρίς κλειδιά API.
"""
import html
import json
import os
import re
import shlex
import shutil
import sys
import time
from pathlib import Path

from PySide6.QtCore import QProcess, QProcessEnvironment, Qt, QTimer
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog, QDialogButtonBox, QFileDialog, QFormLayout, QMessageBox,
                               QGroupBox, QHBoxLayout, QLabel, QLineEdit, QMainWindow, QPlainTextEdit, QPushButton,
                               QSplitter, QTextBrowser, QVBoxLayout, QWidget)

from catalog import BRAINS

APP_DIR = Path(__file__).resolve().parent
WIN = os.name == "nt"
CONFIG = Path.home() / ".codedeck.json"
DEFAULTS = {"project": "", "brain": "gemini", "brain_model": "", "custom_cmd": "", "auto_test": True}
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
AUTH_WORDS = ("not authenticated", "login", "log in", "api key", "credential", "unauthorized", "401", "oauth")
LIMIT_WORDS = ("quota", "rate limit", "rate_limit", "429", "resource_exhausted", "usage limit", "too many requests")
IGNORE = "node_modules/\n.venv/\nvenv/\n__pycache__/\n*.pyc\n.env\n.env.*\n"  # για νέο git repo
# Τα CLI που εγκαθιστά η εφαρμογή μπαίνουν στο node_modules του φακέλου της.
BUNDLED = [Path(sys.executable).parent, APP_DIR / "node_modules" / ".bin"]

PROMPT = """You are the coding agent for this project; edit files yourself with your tools.
Save tokens: open only the files the task needs, never re-read a file you already have, no web search,
no sub-agents, no long plans or explanations. Change only what the task needs, keep the project's style.
After code changes run the project's tests/build if it has them and fix what breaks.
Do not commit (the app does), never push or touch secrets; ask before deleting data or deploying.
Final reply: short, in Greek: files changed and what was checked."""
SUMMARY = ("Summarize this session for a fresh one, max 150 words, plain text, no tool calls: the goal, what is "
           "done (files), what is still open, key decisions.")
MARK = ("<!-- CodeDeck:start -->", "<!-- CodeDeck:end -->")
APPROVAL_WORDS = ("requires approval", "not allowed", "permission denied", "was denied", "denied by", "not permitted")


def load():
    try:
        return {**DEFAULTS, **json.loads(CONFIG.read_text(encoding="utf-8"))}
    except (OSError, ValueError):
        return json.loads(json.dumps(DEFAULTS))


def save(cfg):
    try:
        CONFIG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
        if not WIN:
            CONFIG.chmod(0o600)
    except OSError:
        pass


def find(name):
    if not name:
        return None
    for d in BUNDLED:
        for cand in ((d / f"{name}.exe", d / f"{name}.cmd") if WIN else (d / name,)):
            if cand.is_file():
                return str(cand)
    found = shutil.which(name)
    if found:
        return found
    for cand in (Path.home() / ".local" / "bin" / name, Path.home() / ".local" / "bin" / f"{name}.exe"):
        if cand.is_file():
            return str(cand)
    return None


# Εντολές που επιτρέπονται στη λειτουργία «μόνος του» (για tests / build) εκτός από git.
TEST_CMDS = ["git", "npm", "npx", "pnpm", "yarn", "node", "python", "python3", "pytest", "dotnet", "cargo", "go"]


def brain_args(brain: str, prompt: str, model: str, resume: bool) -> list:
    """Οι παράμετροι για να τρέξει το CLI χωρίς διάλογο: αλλάζει αρχεία, τρέχει μόνο git και tests/build."""
    if brain in ("gemini", "qwen"):
        tools = [f"run_shell_command({c})" for c in TEST_CMDS] + [
            "read_file", "read_many_files", "list_directory", "glob", "search_file_content",
            "write_file", "replace", "edit"]
        args = ["-p", prompt, "--output-format", "stream-json",
                "--approval-mode", "auto_edit" if brain == "gemini" else "auto-edit",  # το Qwen θέλει παύλα
                "--allowed-tools", ",".join(tools)]  # ένα όρισμα, χωρισμένα με κόμμα
        if resume:  # Gemini: --resume latest · Qwen: --continue (το --resume του θέλει ID)
            args += ["--resume", "latest"] if brain == "gemini" else ["--continue"]
    elif brain == "claude":
        allowed = ["Read", "Grep", "Glob", "LS", "Edit", "MultiEdit", "Write", "TodoWrite"] + [
            f"Bash({c}:*)" for c in TEST_CMDS]
        args = ["-p", prompt, "--output-format", "stream-json", "--verbose",
                "--permission-mode", "acceptEdits", "--allowedTools", *allowed,
                "--disallowedTools", "Task", "WebSearch", "WebFetch"]  # sub-agents/web καίνε πολλά tokens
        if resume:
            args += ["--continue"]
    elif brain == "codex":
        args = ["exec", "--json", "--skip-git-repo-check", "--sandbox", "workspace-write"]  # γράφει μόνο στο project
        if resume:
            args += ["resume", "--last"]
        args += [prompt]
    elif brain == "opencode":
        args = ["run"] + (["--continue"] if resume else []) + [prompt]
    else:
        return []
    if model:
        args = (args[:1] + ["--model", model] + args[1:]) if brain == "codex" else args + ["--model", model]
    return args


def detect_cmds(root: Path) -> dict:
    """Εντολές test/build/lint του project, από τα αρχεία του (χωρίς να ψάχνει το AI)."""
    out = {}
    pj = root / "package.json"
    if pj.is_file():
        try:
            scripts = json.loads(pj.read_text(encoding="utf-8")).get("scripts") or {}
        except (OSError, ValueError, AttributeError):
            scripts = {}
        pm = "pnpm" if (root / "pnpm-lock.yaml").exists() else "yarn" if (root / "yarn.lock").exists() else "npm"
        for k in ("test", "build", "lint"):
            if scripts.get(k) and "no test specified" not in scripts[k]:
                out[k] = f"{pm} test" if k == "test" else f"{pm} run {k}"
    if (root / "Cargo.toml").is_file():
        out.setdefault("build", "cargo build")
        out.setdefault("test", "cargo test")
    if (root / "go.mod").is_file():
        out.setdefault("build", "go build ./...")
        out.setdefault("test", "go test ./...")
    if any(root.glob("*.sln")) or any(root.glob("*.csproj")) or any(root.glob("*/*.csproj")):
        out.setdefault("build", "dotnet build")
        if any(root.glob("*Test*.csproj")) or any(root.glob("*/*Test*.csproj")):
            out.setdefault("test", "dotnet test")
    py = root / "pyproject.toml"
    if (root / "pytest.ini").is_file() or (root / "tests").is_dir() or any(root.glob("test_*.py")) or (
            py.is_file() and "pytest" in py.read_text(encoding="utf-8", errors="ignore")):
        out.setdefault("test", "python -m pytest -q")
    return out


def write_memo(root: Path, name: str) -> Path:
    """Γράφει/ανανεώνει το τμήμα του CodeDeck στο αρχείο οδηγιών (GEMINI.md, CLAUDE.md...), χωρίς να σβήνει τα άλλα."""
    cmds = detect_cmds(root)
    body = "\n".join([
        MARK[0], "## Working rules (CodeDeck)", f"Project: {root.name}.",
        ("Checks: " + "; ".join(f"{k}: `{v}`" for k, v in cmds.items()) + ".") if cmds else "No test/build command found.",
        "- Small steps. Open only the files the task needs; never re-read a file you already have.",
        "- Change only what the task needs and keep the existing style.",
        "- After code changes run the checks above and fix what breaks.",
        "- Do not commit or push (the CodeDeck app commits after each answer). Never touch secrets (.env, keys).",
        "- Reply to the user briefly, in Greek.", MARK[1]])
    path = root / name
    old = path.read_text(encoding="utf-8") if path.is_file() else ""
    if MARK[0] in old and MARK[1] in old:
        new = old[:old.index(MARK[0])] + body + old[old.index(MARK[1]) + len(MARK[1]):]
    else:
        new = (old.rstrip() + "\n\n" if old.strip() else "") + body + "\n"
    path.write_text(new, encoding="utf-8")
    return path


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CodeDeck")
        self.resize(1000, 800)
        self.cfg = load()
        self.proc = None
        self.helper = None
        self.buf = b""
        self.text = ""
        self.err = ""
        self.answered = False
        self.failed = False
        self.pending = set()
        self.resume = False
        self.task = ""
        self.started = 0.0
        self.last_out = 0.0
        self.tokens = 0
        self.work = ""
        self.answer = ""        # κείμενο απάντησης (για τη σύνοψη)
        self.carry = ""         # σύνοψη που περνά στη νέα συζήτηση
        self.summarizing = False
        self.turns = 0
        self.last_launch = None
        self.retry_at = 0.0
        self.retried = False
        self.limited = False
        self.warned = False
        self.tester = None
        self.test_cmd = ""
        self.tick = QTimer(self)
        self.tick.timeout.connect(self.on_tick)

        # ---- project ----
        self.project = QLineEdit(self.cfg["project"])  # κρυφό· το δείχνει το κουμπί 📁
        # ---- brain ----
        self.brain = QComboBox()
        for k, b in BRAINS.items():
            self.brain.addItem(b["label"], k)
        self.brain.setCurrentIndex(max(0, self.brain.findData(self.cfg["brain"])))
        self.brain_model = QLineEdit(self.cfg["brain_model"])
        self.brain_model.setPlaceholderText("κενό = προεπιλογή του CLI")
        self.custom_cmd = QLineEdit(self.cfg["custom_cmd"])
        self.custom_cmd.setPlaceholderText("π.χ.  mycli -p {prompt}")
        self.brain_note = QLabel()
        self.brain_note.setWordWrap(True)
        self.brain_note.setStyleSheet("color: gray;")
        self.install_btn = QPushButton("Εγκατάσταση")
        self.login_btn = QPushButton("Σύνδεση")
        self.install_btn.clicked.connect(self.install_brain)
        self.login_btn.clicked.connect(self.login)
        brow = QHBoxLayout()
        brow.addWidget(self.brain, 1)
        brow.addWidget(self.install_btn)
        brow.addWidget(self.login_btn)
        bform = QFormLayout()
        bform.addRow("CLI:", brow)
        bform.addRow("Μοντέλο:", self.brain_model)
        bform.addRow("Εντολή:", self.custom_cmd)
        bform.addRow(self.brain_note)
        self.auto_test = QCheckBox("Αυτόματο test μετά από κάθε αλλαγή του AI")
        self.auto_test.setChecked(bool(self.cfg["auto_test"]))
        self.auto_test.toggled.connect(self.store)
        memo_btn = QPushButton("Αρχείο οδηγιών project")
        memo_btn.setToolTip("Γράφει κανόνες και εντολές test/build στο αρχείο που διαβάζει μόνο του το CLI "
                            "(GEMINI.md, CLAUDE.md, AGENTS.md...)")
        memo_btn.clicked.connect(self.make_memo)
        bform.addRow(self.auto_test)
        bform.addRow(memo_btn)
        bbox = QGroupBox("🤖  AI CLI")
        bbox.setLayout(bform)

        # ---- ρυθμίσεις σε ξεχωριστό παράθυρο (⚙) ----
        self.settings = QDialog(self)
        self.settings.setWindowTitle("Ρυθμίσεις CodeDeck")
        self.settings.resize(560, 0)
        done = QDialogButtonBox()
        done.addButton("Κλείσιμο", QDialogButtonBox.RejectRole)
        done.rejected.connect(self.settings.reject)
        self.settings.finished.connect(lambda _: (self.store(), self.refresh_bar()))
        sl = QVBoxLayout(self.settings)
        sl.addWidget(bbox)
        sl.addWidget(done)

        # ---- πάνω μπάρα: project / AI / ρυθμίσεις ----
        self.project_btn = QPushButton()
        self.project_btn.clicked.connect(self.pick_project)
        self.brain_btn = QPushButton()
        self.brain_btn.clicked.connect(self.open_settings)
        gear = QPushButton("⚙")
        gear.setToolTip("Ρυθμίσεις")
        gear.clicked.connect(self.open_settings)
        for btn in (self.project_btn, self.brain_btn, gear):
            btn.setCursor(Qt.PointingHandCursor)
            btn.setMinimumHeight(34)
        bar = QHBoxLayout()
        bar.addWidget(self.project_btn, 2)
        bar.addWidget(self.brain_btn, 2)
        bar.addWidget(gear)

        # ---- chat ----
        self.view = QTextBrowser()
        self.view.setOpenExternalLinks(True)
        self.status = QLabel("")
        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Τι να γίνει στο project; (Ctrl+Enter για αποστολή)")
        self.input.installEventFilter(self)
        self.send_btn = QPushButton("Αποστολή  ➤")
        self.send_btn.setObjectName("primary")
        self.stop_btn = QPushButton("Διακοπή")
        self.stop_btn.setEnabled(False)
        new_btn = QPushButton("Νέα συζήτηση")
        log_btn = QPushButton("Τελευταίες αλλαγές")
        self.undo_btn = QPushButton("Αναίρεση")
        self.undo_btn.setToolTip("Αναιρεί την τελευταία αλλαγή του AI (commit του CodeDeck)")
        self.undo_btn.clicked.connect(self.undo)
        self.send_btn.clicked.connect(self.send)
        self.stop_btn.clicked.connect(self.stop)
        new_btn.clicked.connect(self.new_chat)
        log_btn.clicked.connect(self.show_log)
        actions = QHBoxLayout()
        actions.addWidget(new_btn)
        actions.addWidget(log_btn)
        actions.addWidget(self.undo_btn)
        diff_btn = QPushButton("Διαφορά")
        diff_btn.setToolTip("Τι άλλαξε στην τελευταία αλλαγή (με χρώματα)")
        diff_btn.clicked.connect(self.show_diff)
        sum_btn = QPushButton("Σύνοψη → νέα")
        sum_btn.setToolTip("Το AI γράφει σύνοψη και ξεκινά νέα, μικρότερη συζήτηση με αυτήν (λιγότερα tokens)")
        sum_btn.clicked.connect(self.summarize)
        actions.insertWidget(1, sum_btn)
        actions.addWidget(diff_btn)
        actions.addStretch(1)
        actions.addWidget(self.stop_btn)
        actions.addWidget(self.send_btn)
        bottom = QWidget()
        bl = QVBoxLayout(bottom)
        bl.setContentsMargins(0, 0, 0, 0)
        bl.addWidget(self.status)
        bl.addWidget(self.input)
        bl.addLayout(actions)
        split = QSplitter(Qt.Vertical)
        split.addWidget(self.view)
        split.addWidget(bottom)
        split.setSizes([600, 150])

        lay = QVBoxLayout()
        lay.addLayout(bar)
        lay.addWidget(split, 1)
        central = QWidget()
        central.setLayout(lay)
        self.setCentralWidget(central)

        self.brain.currentIndexChanged.connect(self.brain_changed)
        for w in (self.project, self.brain_model, self.custom_cmd):
            w.editingFinished.connect(self.store)
        self.brain_changed(store=False)
        self.refresh_bar()
        self.welcome()
        if any(area == "brain" for area, _ in self.problems()):
            QTimer.singleShot(300, self.open_settings)  # πρώτη φορά: άνοιξε κατευθείαν τις ρυθμίσεις

    # ---------- πάνω μπάρα ----------
    def problems(self):
        """Τι λείπει ακόμα για να δουλέψει: [(περιοχή, κείμενο)]."""
        out = []
        root = self.project.text().strip()
        if not root or not Path(root).is_dir():
            out.append(("project", "Διάλεξε τον φάκελο του project (κουμπί 📁)."))
        key = self.brain.currentData()
        if key == "custom" and "{prompt}" not in self.custom_cmd.text():
            out.append(("brain", "Γράψε την εντολή του CLI σου με {prompt} (⚙ Ρυθμίσεις)."))
        elif key != "custom" and not find(self.b()["exe"]):
            out.append(("brain", f"Εγκατάστησε το {self.b()['label']}: ⚙ Ρυθμίσεις → «Εγκατάσταση», μετά «Σύνδεση»."))
        return out

    def refresh_bar(self):
        probs = {area for area, _ in self.problems()}
        root = self.project.text().strip()
        self.project_btn.setText(f"📁  {Path(root).name}" if root and "project" not in probs else "📁  Διάλεξε project")
        self.brain_btn.setText(f"🤖  {self.b()['label'].split(' (')[0]}  {'⚠' if 'brain' in probs else '✅'}")
        self.brain_btn.setToolTip("Το AI που δουλεύει στο project. Κλικ για ρυθμίσεις.")
        self.project_btn.setToolTip(root or "Ο φάκελος όπου θα γίνουν οι αλλαγές")

    def open_settings(self):
        self.settings.setMinimumHeight(0)
        self.settings.adjustSize()
        self.settings.open()

    def fit_settings(self):
        if hasattr(self, "settings"):
            self.settings.layout().activate()
            self.settings.adjustSize()

    def welcome(self):
        probs = self.problems()
        if not probs:
            self.add("info", "Έτοιμο. Γράψε τι θέλεις να γίνει στο project και πάτα Αποστολή (Ctrl+Enter).")
            return
        self.add("info", "Καλώς ήρθες στο CodeDeck! Το AI που διάλεξες δουλεύει στο project σου με τη συνδρομή σου "
                         "και η εφαρμογή κάνει commit κάθε αλλαγή. Για να ξεκινήσεις:\n"
                 + "\n".join(f"{i}. {text}" for i, (_, text) in enumerate(probs, 1)))

    # ---------- settings ----------
    def b(self):
        return BRAINS[self.brain.currentData()]

    def brain_changed(self, *_, store=True):
        b, key = self.b(), self.brain.currentData()
        self.custom_cmd.setVisible(key == "custom")
        self.bform_label(self.custom_cmd, key == "custom")
        self.brain_model.setVisible(key != "custom")
        self.bform_label(self.brain_model, key != "custom")
        self.install_btn.setVisible(bool(b["npm"]))
        self.login_btn.setVisible(key != "custom")
        found = find(b["exe"])
        self.install_btn.setText("Ενημέρωση" if found else "Εγκατάσταση")
        self.brain_note.setText(b["note"] + ("" if found or key == "custom" else "\n⚠ Δεν είναι εγκατεστημένο: "
                                             "πάτα «Εγκατάσταση» (θέλει Node.js)."))
        self.resume = False
        if store:
            self.store()
        if hasattr(self, "project_btn"):
            self.refresh_bar()
        self.fit_settings()

    @staticmethod
    def bform_label(field, visible):
        form = field.parentWidget().layout() if field.parentWidget() else None
        if isinstance(form, QFormLayout):
            label = form.labelForField(field)
            if label:
                label.setVisible(visible)

    def store(self):
        self.cfg.update(project=self.project.text().strip(), brain=self.brain.currentData(),
                        brain_model=self.brain_model.text().strip(), custom_cmd=self.custom_cmd.text().strip(),
                        auto_test=self.auto_test.isChecked())
        save(self.cfg)

    def pick_project(self):
        d = QFileDialog.getExistingDirectory(self, "Φάκελος project", self.project.text() or str(Path.home()))
        if d:
            self.project.setText(d)
            self.resume = False
            self.store()
            self.refresh_bar()
            self.add("info", f"Project: {d}")

    def eventFilter(self, obj, ev):
        if obj is self.input and ev.type() == ev.Type.KeyPress and ev.key() in (Qt.Key_Return, Qt.Key_Enter) \
                and ev.modifiers() & Qt.ControlModifier:
            self.send()
            return True
        return super().eventFilter(obj, ev)

    # ---------- install / login ----------
    def install_brain(self):
        b = self.b()
        npm = shutil.which("npm")
        if not npm:
            self.add("error", "Λείπει το Node.js (npm). Windows: winget install OpenJS.NodeJS.LTS · "
                              "Linux: sudo apt install -y nodejs npm · ή από nodejs.org")
            return
        if self.helper:
            return
        self.add("info", f"Εγκατάσταση {b['label']} στον φάκελο της εφαρμογής…")
        self.helper = QProcess(self)
        self.helper.setWorkingDirectory(str(APP_DIR))
        self.helper.setProcessChannelMode(QProcess.MergedChannels)
        self.helper.finished.connect(self.install_done)
        args = ["install", "--no-fund", "--no-audit", "--prefix", str(APP_DIR), f"{b['npm']}@latest"]
        if WIN:
            self.helper.start("cmd.exe", ["/c", npm, *args])
        else:
            self.helper.start(npm, args)

    def install_done(self, code, *_):
        out = bytes(self.helper.readAll()).decode("utf-8", "replace").strip()
        self.helper = None
        if code == 0 and find(self.b()["exe"]):
            self.add("info", f"Έτοιμο: {self.b()['label']}. Πάτα «Σύνδεση» αν δεν έχεις συνδεθεί.")
        else:
            self.add("error", "Η εγκατάσταση απέτυχε:\n" + out[-1500:])
        self.brain_changed(store=False)

    def login(self):
        b = self.b()
        exe = find(b["exe"])
        if not exe:
            self.add("error", "Δεν είναι εγκατεστημένο. Πάτα πρώτα «Εγκατάσταση».")
            return
        cmd = [exe] + b["login"]
        cwd = self.project.text().strip() or str(Path.home())
        if WIN:
            ok = QProcess.startDetached("cmd.exe", ["/c", "start", b["label"], "cmd", "/k", *cmd], cwd)
        else:
            term = next((t for t in ("x-terminal-emulator", "gnome-terminal", "konsole", "xterm") if shutil.which(t)),
                        None)
            ok = bool(term) and QProcess.startDetached(term, (["--"] if term == "gnome-terminal" else ["-e"]) + cmd,
                                                       cwd)
        ok = ok[0] if isinstance(ok, tuple) else ok  # το PySide6 επιστρέφει (ok, pid)
        self.add("info", "Ολοκλήρωσε τη σύνδεση στο τερματικό (και στον browser αν ανοίξει), μετά κλείσ' το."
                 if ok else "Άνοιξε ένα τερματικό και τρέξε: " + " ".join(cmd))

    # ---------- chat view ----------
    def add(self, kind, text):
        name = self.b()["label"].split(" (")[0] if hasattr(self, "brain") else "AI"
        styles = {"you": ("#9ecbff", "Εσύ"), "brain": ("#e6e6e6", name), "tool": ("#8a8a8a", "εργαλείο"), "info": ("#8a8a8a", ""),
                  "error": ("#ff7b72", "Σφάλμα")}
        color, label = styles.get(kind, ("#cccccc", kind))
        if kind == "brain":
            self.answer += text + "\n"
        body = html.escape(text).replace("\n", "<br>")
        head = f"<b style='color:{color}'>{label}</b><br>" if label else ""
        self.view.append(f"<div style='margin:6px 0;color:{color}'>{head}{body}</div>")
        self.view.moveCursor(QTextCursor.End)

    def error(self, text):
        """Σφάλμα του εγκεφάλου· αν αφορά σύνδεση, λέει τι να πατήσει."""
        if isinstance(text, dict):
            text = text.get("message") or text.get("error") or text
        text = str(text).strip()[-1500:]
        self.failed = True
        low = text.lower()
        if any(w in low for w in LIMIT_WORDS):
            self.limited = True
            text += "\nΈφτασες το όριο της συνδρομής: ξαναδοκίμασε σε λίγο ή διάλεξε άλλο CLI (⚙)."
        elif any(w in low for w in AUTH_WORDS):
            text += "\nΔεν έχεις συνδεθεί: πάτα «Σύνδεση» (ή βάλε κλειδί API στο περιβάλλον)."
        self.add("error", text)

    # ---------- run ----------
    def send(self):
        text = self.input.toPlainText().strip()
        if not text or self.proc or self.tester:
            return
        self.run(text)

    def run(self, text, summary=False):
        root = Path(self.project.text().strip())
        probs = self.problems()
        if probs:
            self.add("error", "Πριν ξεκινήσεις:\n" + "\n".join(f"• {t}" for _, t in probs))
            return
        self.store()
        if not self.ensure_git(root):
            return
        key = self.brain.currentData()
        prompt = text if self.resume and key != "custom" else self.intro(root) + text  # το δικό σου CLI δεν θυμάται
        if key == "custom":
            parts = shlex.split(self.cfg["custom_cmd"], posix=not WIN)
            exe = find(parts[0]) or parts[0]
            args = [p.replace("{prompt}", prompt) for p in parts[1:]]
        else:
            exe = find(self.b()["exe"])
            if not exe:
                self.add("error", f"Δεν βρέθηκε το {self.b()['label']}. Πάτα «Εγκατάσταση».")
                return
            args = brain_args(key, prompt, self.cfg["brain_model"], self.resume)
        if not summary:
            self.input.clear()
            self.add("you", text)
            self.task = text
            self.carry = ""
        self.summarizing = summary
        self.retried = False
        self.retry_at = 0.0
        self.launch(exe, args, root)

    def intro(self, root: Path) -> str:
        """Το πρώτο μήνυμα νέας συζήτησης: οδηγίες, εντολές ελέγχου, χάρτης αρχείων, σύνοψη προηγούμενης."""
        parts = [PROMPT]
        cmds = detect_cmds(root)
        if cmds:
            parts.append("Project checks: " + "; ".join(f"{k}: `{v}`" for k, v in cmds.items()))
        tree = self.project_map()
        if tree:
            parts.append("Project files (use this instead of listing directories):\n" + tree)
        if self.carry:
            parts.append("Summary of the previous session:\n" + self.carry)
        return "\n\n".join(parts) + "\n\nUser message:\n"

    def project_map(self, limit=2500) -> str:
        """Τα αρχεία του project ανά φάκελο, σε λίγους χαρακτήρες: γλιτώνει δεκάδες κλήσεις list/glob του AI."""
        code, out = self.git("ls-files", "-co", "--exclude-standard")
        if code != 0 or not out:
            return ""
        dirs = {}
        for f in out.splitlines():
            d, _, n = f.rpartition("/")
            dirs.setdefault(d or ".", []).append(n)
        lines, size = [], 0
        for d in sorted(dirs):
            names = sorted(dirs[d])
            ln = f"{d}/: " + ", ".join(names[:30]) + (f" (+{len(names) - 30})" if len(names) > 30 else "")
            if size + len(ln) > limit:
                lines.append(f"… (+{len(dirs) - len(lines)} folders)")
                break
            lines.append(ln)
            size += len(ln) + 1
        return "\n".join(lines)

    def env(self):
        env = QProcessEnvironment.systemEnvironment()
        env.insert("PATH", os.pathsep.join([str(d) for d in BUNDLED] + [env.value("PATH")]))
        env.insert("GEMINI_CLI_TRUST_WORKSPACE", "true")  # ο φάκελος τον διάλεξε ο χρήστης· αλλιώς το Gemini αρνείται headless
        return env

    def launch(self, exe, args, root):
        self.last_launch = (exe, args, root)
        self.proc = QProcess(self)
        self.proc.setProcessEnvironment(self.env())
        self.proc.setWorkingDirectory(str(root))
        self.proc.readyReadStandardOutput.connect(self.on_stdout)
        self.proc.readyReadStandardError.connect(self.on_stderr)
        self.proc.finished.connect(self.on_finished)
        self.proc.errorOccurred.connect(self.on_error)
        self.buf, self.text, self.err, self.answered, self.pending = b"", "", "", False, set()
        self.failed = self.limited = self.warned = False
        self.answer = ""
        self.work = "Γράφει σύνοψη" if self.summarizing else "Το AI σκέφτεται"
        self.send_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.started = self.last_out = time.monotonic()
        self.tokens = 0
        self.tick.start(1000)
        if WIN and exe.lower().endswith((".cmd", ".bat")):
            self.proc.start("cmd.exe", ["/c", exe, *args])
        else:
            self.proc.start(exe, args)
        if self.proc:  # αν δεν ξεκίνησε, το on_error το έχει ήδη καθαρίσει
            self.proc.closeWriteChannel()
            self.on_tick()

    def git(self, *args):
        p = QProcess(self)
        p.setWorkingDirectory(self.project.text().strip())
        p.start("git", list(args))
        if not p.waitForFinished(30000):
            p.kill()
            return 1, ""
        return p.exitCode(), bytes(p.readAllStandardOutput()).decode("utf-8", "replace").strip()

    def commit(self, msg):
        who = [] if self.git("config", "user.name")[1] else ["-c", "user.name=CodeDeck", "-c", "user.email=codedeck@local"]
        self.git("add", "-A")
        return self.git(*who, "commit", "-q", "--no-verify", "-m", msg)[0] == 0

    def ensure_git(self, root: Path):
        """Κάθε απάντηση γίνεται commit: χρειάζεται git repo και καθαρή αφετηρία, ώστε η αναίρεση να πιάνει μόνο το AI."""
        if not shutil.which("git"):
            self.add("error", "Λείπει το git. Windows: winget install Git.Git · Linux: sudo apt install -y git")
            return False
        if not (root / ".git").exists():
            if self.git("init")[0] != 0:
                self.add("error", "Δεν έγινε git init στον φάκελο.")
                return False
            if not (root / ".gitignore").exists():
                (root / ".gitignore").write_text(IGNORE, encoding="utf-8")
            self.commit("CodeDeck: αρχική κατάσταση")
            self.add("info", "Ο φάκελος έγινε git repo, ώστε κάθε αλλαγή να αναιρείται εύκολα.")
        elif self.git("status", "--porcelain")[1]:
            self.commit("CodeDeck: δικές σου αλλαγές πριν το AI")  # να μη μπλεχτούν με του AI
        return True

    def commit_changes(self):
        """Commit όσων άλλαξε το AI σε αυτή την απάντηση."""
        code, status = self.git("status", "--porcelain")
        if code != 0 or not status:
            return False
        if not self.commit("CodeDeck: " + " ".join(self.task.split())[:70]):
            return False
        files = [ln[3:].strip() for ln in status.splitlines()]
        more = f" (+{len(files) - 8})" if len(files) > 8 else ""
        self.add("info", f"✔ Commit, άλλαξαν: {', '.join(files[:8])}{more}\n«Διαφορά» για να τα δεις · «Αναίρεση» για επαναφορά.")
        return True

    def undo(self):
        if self.proc or "project" in {a for a, _ in self.problems()}:
            return
        code, last = self.git("log", "-1", "--format=%s")
        if code != 0 or not last.startswith("CodeDeck: ") or last.startswith(("CodeDeck: αρχική", "CodeDeck: δικές")):
            self.add("info", "Δεν υπάρχει αλλαγή του AI για αναίρεση.")
            return
        if QMessageBox.question(self, "Αναίρεση", f"Να αναιρεθεί η αλλαγή;\n\n{last}") != QMessageBox.Yes:
            return
        ok = self.git("reset", "--hard", "-q", "HEAD~1")[0] == 0
        self.add("info" if ok else "error", "↩ Αναιρέθηκε: " + last if ok else "Η αναίρεση απέτυχε.")

    def stop(self):
        if self.retry_at:
            self.retry_at = 0.0
            self.tick.stop()
            self.stop_btn.setEnabled(False)
            self.add("info", "Η ξαναδοκιμή ακυρώθηκε.")
        if self.tester:
            self.tester.kill()
        if self.proc:
            self.proc.kill()
            self.add("info", "Διακόπηκε.")

    def new_chat(self):
        if self.proc:
            return
        self.resume = False
        self.carry = ""
        self.turns = 0
        self.view.clear()
        self.add("info", "Νέα συζήτηση.")

    def summarize(self):
        if self.proc or self.tester:
            return
        if not self.resume or self.brain.currentData() == "custom":
            self.new_chat()
            return
        self.add("info", "Το AI γράφει σύνοψη της συζήτησης…")
        self.run(SUMMARY, summary=True)

    def make_memo(self):
        root = Path(self.project.text().strip())
        if not root.is_dir():
            self.add("error", "Διάλεξε πρώτα τον φάκελο του project (κουμπί 📁).")
            return
        path = write_memo(root, self.b()["memo"])
        self.add("info", f"✔ Γράφτηκε το {path.name}: το CLI το διαβάζει μόνο του σε κάθε συζήτηση "
                         "(κανόνες και εντολές test/build).")

    def show_diff(self):
        if "project" in {a for a, _ in self.problems()}:
            return
        code, out = self.git("show", "--stat", "--patch", "--format=%s%n", "HEAD")
        if code != 0 or not out:
            self.add("info", "Δεν υπάρχουν αλλαγές ακόμα.")
            return
        rows = []
        for ln in out[:200000].splitlines():
            c = "#7ee787" if ln.startswith("+") and not ln.startswith("+++") else \
                "#ff7b72" if ln.startswith("-") and not ln.startswith("---") else \
                "#79c0ff" if ln.startswith(("@@", "diff ")) else "#c9d1d9"
            rows.append(f"<span style='color:{c}'>{html.escape(ln) or ' '}</span>")
        dlg = QDialog(self)
        dlg.setWindowTitle("Διαφορά τελευταίας αλλαγής")
        dlg.resize(900, 650)
        view = QTextBrowser()
        view.setHtml("<pre style='font-family:Consolas,monospace;font-size:13px'>" + "\n".join(rows) + "</pre>")
        box = QDialogButtonBox()
        box.addButton("Κλείσιμο", QDialogButtonBox.RejectRole)
        box.rejected.connect(dlg.reject)
        lay = QVBoxLayout(dlg)
        lay.addWidget(view)
        lay.addWidget(box)
        dlg.open()

    def run_tests(self):
        root = Path(self.project.text().strip())
        self.test_cmd = detect_cmds(root).get("test", "")
        if not self.test_cmd:
            return
        self.tester = QProcess(self)
        self.tester.setProcessEnvironment(self.env())
        self.tester.setWorkingDirectory(str(root))
        self.tester.setProcessChannelMode(QProcess.MergedChannels)
        self.tester.finished.connect(self.tests_done)
        self.tester.errorOccurred.connect(lambda e: e == QProcess.FailedToStart and self.tests_done(-1))
        self.send_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.status.setText(f"Τρέχει έλεγχος: {self.test_cmd}…")
        tester = self.tester
        QTimer.singleShot(300000, lambda: tester.state() != QProcess.NotRunning and tester.kill())  # όριο 5 λεπτά
        if WIN:
            self.tester.start("cmd.exe", ["/c", self.test_cmd])
        else:
            self.tester.start("sh", ["-c", self.test_cmd])

    def tests_done(self, code, *_):
        if not self.tester:
            return
        out = ANSI.sub("", self.decode(bytes(self.tester.readAll()))).strip()
        self.tester = None
        self.send_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        if code == 0:
            self.add("info", f"✔ Ο έλεγχος πέρασε ({self.test_cmd}).")
            self.status.setText("Έτοιμο · ο έλεγχος πέρασε")
            return
        tail = out[-1500:] or f"exit code {code}"
        self.add("error", f"✖ Ο έλεγχος απέτυχε ({self.test_cmd}):\n{tail[-800:]}")
        self.input.setPlainText(f"The check `{self.test_cmd}` fails after your change:\n{tail}\nFix it.")
        self.status.setText("Ο έλεγχος απέτυχε: πάτα «Αποστολή» για να το διορθώσει το AI.")

    def show_log(self):
        p = QProcess(self)
        p.setWorkingDirectory(self.project.text().strip())
        p.start("git", ["log", "--oneline", "-10"])
        p.waitForFinished(5000)
        out = bytes(p.readAllStandardOutput()).decode("utf-8", "replace").strip()
        self.add("info", out or "Δεν υπάρχουν commits ακόμα.")

    # ---------- output ----------
    @staticmethod
    def decode(raw: bytes) -> str:
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            for enc in (("oem", "mbcs") if WIN else ()) + ("cp737",):
                try:
                    return raw.decode(enc)
                except (UnicodeDecodeError, LookupError):
                    continue
            return raw.decode("utf-8", "replace")

    def on_stderr(self):
        data = self.decode(bytes(self.proc.readAllStandardError()))
        noise = ("deprecated", "node_modules", "node:internal", "warning", "[mcp")
        data = "".join(ln for ln in ANSI.sub("", data).splitlines(True)  # χωρίς stack traces και προειδοποιήσεις
                       if ln.strip() and not ln.strip().startswith(("at ", "{", "}"))
                       and not any(n in ln.lower() for n in noise))
        self.err = (self.err + data)[-4000:]
        if any(w in data.lower() for w in LIMIT_WORDS + AUTH_WORDS):  # το CLI μπορεί να κολλήσει: πες το αμέσως
            self.error(data)
            self.err = ""

    def on_stdout(self):
        self.buf += bytes(self.proc.readAllStandardOutput())
        self.last_out = time.monotonic()
        *lines, self.buf = self.buf.split(b"\n")
        for line in lines:
            self.line(line)

    def line(self, raw: bytes):
        s = ANSI.sub("", self.decode(raw)).rstrip()
        if not s.strip():
            return
        self.answered = True
        try:
            ev = json.loads(s)
        except ValueError:
            ev = None
        if not isinstance(ev, dict):  # απλό κείμενο (OpenCode, δικό σου CLI)
            self.text += s + "\n"
            return
        fmt = self.b()["format"]
        (self.ev_claude if fmt == "claude" else self.ev_codex if fmt == "codex" else self.ev_gemini)(ev)

    def flush(self):
        if self.text.strip():
            self.add("brain", self.text.strip())
        self.text = ""

    def tool_call(self, call_id, name, cmd, detail=""):
        self.pending.add(call_id)
        self.flush()
        self.add("tool", f"{name} {str(cmd or detail)[:200]}")
        self.work = f"Δουλεύει: {name}"

    def tool_done(self, call_id, output):
        out = str(output or "").strip()
        if out and not self.warned and any(w in out.lower() for w in APPROVAL_WORDS):
            self.denied()
        if out and ("error" in out.lower() or "failed" in out.lower()):
            self.add("tool", out[-600:])  # δείξε μόνο αποτυχίες εντολών, όχι κάθε αρχείο που διαβάστηκε
        self.work = "Το AI δουλεύει"

    def denied(self, what=""):
        self.warned = True
        self.add("info", "⚠ Το CLI ζήτησε έγκριση" + (f" ({what})" if what else "") + ", που δεν δίνεται χωρίς διάλογο: "
                 "επιτρέπονται αλλαγές αρχείων, git και εντολές test/build. Αν χρειάζεται κάτι άλλο, τρέξ' το εσύ.")

    def usage(self, ev):
        """Μέτρηση tokens από το τελικό γεγονός κάθε CLI (Claude: usage, Gemini: stats, Codex: usage)."""
        u = ev.get("usage") or ev.get("stats") or {}
        if isinstance(u, dict):
            n = u.get("total_tokens") or sum(v for k, v in u.items() if isinstance(v, int) and k in (
                "input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
            self.tokens += n if isinstance(n, int) else 0

    def ready_text(self, extra=""):
        secs = int(time.monotonic() - self.started)
        tok = f" · {self.tokens:,} tokens".replace(",", ".") if self.tokens else ""
        big = " · μεγάλη συζήτηση: «Σύνοψη → νέα» γλιτώνει tokens" if self.turns >= 10 else ""
        return f"Έτοιμο · {secs}s{tok}{extra}{big}"

    def on_tick(self):
        if self.retry_at and not self.proc:
            left = int(self.retry_at - time.monotonic())
            if left > 0:
                self.status.setText(f"Όριο συνδρομής: ξαναδοκιμή σε {left}s (Διακοπή = ακύρωση)")
                return
            self.retry_at = 0.0
            self.retried = True
            self.add("info", "Ξαναδοκιμή…")
            self.launch(*self.last_launch)
            return
        if not self.proc:
            return
        now = time.monotonic()
        quiet = now - self.last_out
        hint = "  · δεν απαντά εδώ και 2+ λεπτά: περίμενε ή πάτα «Διακοπή»" if quiet > 120 else ""
        self.status.setText(f"{self.work}… {int(now - self.started)}s{hint}")

    def ev_gemini(self, ev):
        """Gemini CLI / Qwen Code: init, message, tool_use, tool_result, result."""
        t = ev.get("type")
        if t == "message" and ev.get("role") == "assistant":
            chunk = ev.get("content") or ""
            if ev.get("delta"):
                self.text += chunk
            elif chunk.strip():
                self.add("brain", chunk.strip())
        elif t == "tool_use":
            p = ev.get("parameters") or {}
            self.tool_call(ev.get("tool_id"), ev.get("tool_name"), p.get("command", ""),
                           p.get("file_path") or p.get("absolute_path") or p.get("pattern") or "")
        elif t == "tool_result":
            self.tool_done(ev.get("tool_id"), ev.get("output") or (ev.get("error") or {}).get("message") or "")
        elif t == "error":
            self.error(ev.get("message") or ev)
        elif t == "result":
            self.flush()
            self.usage(ev)
            if ev.get("status") not in (None, "success"):
                self.error(ev.get("error") or ev.get("status"))

    def ev_claude(self, ev):
        """Claude Code: assistant (text / tool_use), user (tool_result), result."""
        t = ev.get("type")
        if t == "assistant":
            for block in (ev.get("message") or {}).get("content", []):
                if block.get("type") == "text" and block.get("text", "").strip():
                    self.add("brain", block["text"].strip())
                elif block.get("type") == "tool_use":
                    inp = block.get("input") or {}
                    self.tool_call(block.get("id"), block.get("name"), inp.get("command", ""),
                                   inp.get("file_path") or inp.get("pattern") or "")
        elif t == "user":
            for block in (ev.get("message") or {}).get("content", []) or []:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    content = block.get("content")
                    if isinstance(content, list):
                        content = "\n".join(x.get("text", "") for x in content if isinstance(x, dict))
                    self.tool_done(block.get("tool_use_id"), content or "")
        elif t == "result":
            if ev.get("is_error"):
                self.error((ev.get("error") or {}).get("message") if isinstance(ev.get("error"), dict)
                           else ev.get("result") or ev.get("subtype"))
            denials = ev.get("permission_denials") or []
            if denials and not self.warned:
                self.denied(", ".join(sorted({str(d.get("tool_name", "?")) for d in denials if isinstance(d, dict)})))
            self.usage(ev)

    def ev_codex(self, ev):
        """Codex CLI (exec --json): item.started / item.completed με agent_message ή command_execution."""
        t, item = ev.get("type", ""), ev.get("item") or {}
        kind = item.get("type") or item.get("item_type")
        if t == "item.started" and kind == "command_execution":
            self.tool_call(item.get("id"), "shell", item.get("command", ""))
        elif t == "item.completed":
            if kind in ("agent_message", "assistant_message"):
                self.add("brain", (item.get("text") or "").strip())
            elif kind == "command_execution":
                if item.get("id") not in self.pending:
                    self.tool_call(item.get("id"), "shell", item.get("command", ""))
                self.tool_done(item.get("id"), item.get("aggregated_output") or "")
        elif t in ("error", "turn.failed"):
            if "Reconnecting" in str(ev.get("message", "")):
                return  # το Codex ξαναδοκιμάζει μόνο του· το τελικό σφάλμα έρχεται μετά
            self.error(ev.get("message") or ev.get("error") or ev)
        elif t == "turn.completed":
            self.usage(ev)

    def on_error(self, err):
        if err == QProcess.FailedToStart:
            self.add("error", "Το CLI δεν ξεκίνησε. Έλεγξε ότι είναι εγκατεστημένο (κουμπί «Εγκατάσταση»).")
            self.tick.stop()
            self.proc = None  # δεν έρχεται finished: ξεκλείδωσε τα κουμπιά
            self.send_btn.setEnabled(True)
            self.stop_btn.setEnabled(False)
            self.status.setText("")

    def on_finished(self, code=0, *_):
        self.tick.stop()
        if self.buf.strip():
            self.line(self.buf)
        self.buf = b""
        self.flush()
        killed = self.proc.exitStatus() == QProcess.CrashExit
        if code != 0 and not killed and not self.failed:
            self.error(self.err.strip() or f"Το CLI τερμάτισε με κωδικό {code}.")
        ok = self.answered and not self.failed and not killed
        if ok and self.summarizing:
            self.carry = self.answer.strip()[-3000:]
            self.resume, self.turns = False, 0
            self.view.clear()
            self.add("info", "Νέα συζήτηση με σύνοψη της προηγούμενης:\n" + self.carry)
        elif ok:
            self.resume = True  # το επόμενο μήνυμα συνεχίζει την ίδια συζήτηση (χωρίς να ξαναστέλνει οδηγίες)
            self.turns += 1
        changed = self.commit_changes()
        self.proc = None
        self.summarizing = False
        self.send_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.status.setText(self.ready_text(" · με σφάλμα" if self.failed else ""))
        if self.limited and not self.retried and not killed and self.last_launch:
            self.retry_at = time.monotonic() + 60  # μία αυτόματη ξαναδοκιμή
            self.stop_btn.setEnabled(True)
            self.tick.start(1000)
            self.on_tick()
        elif changed and self.auto_test.isChecked() and not killed:
            self.run_tests()

    def closeEvent(self, ev):
        if self.proc:
            self.proc.kill()
            self.proc.waitForFinished(3000)
        super().closeEvent(ev)


STYLE = """
* { font-size: 14px; }
QMainWindow, QDialog, QWidget { background: #16181d; color: #e6e6e6; }
QPushButton { background: #252932; border: 1px solid #343a46; border-radius: 8px; padding: 6px 14px; }
QPushButton:hover { background: #2f3542; border-color: #4a5263; }
QPushButton:disabled { color: #6b7280; }
QPushButton#primary { background: #3b82f6; border-color: #3b82f6; color: white; font-weight: 600; }
QPushButton#primary:hover { background: #2563eb; }
QPushButton#primary:disabled { background: #2a3550; border-color: #2a3550; color: #8a94a6; }
QLineEdit, QComboBox, QPlainTextEdit { background: #1e2128; border: 1px solid #343a46; border-radius: 8px;
    padding: 6px 8px; selection-background-color: #3b82f6; }
QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus { border-color: #3b82f6; }
QTextBrowser { background: #111317; border: 1px solid #262a33; border-radius: 10px; padding: 8px; }
QGroupBox { border: 1px solid #2c313c; border-radius: 10px; margin-top: 14px; padding: 10px; font-weight: 600; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 4px; color: #9ecbff; }
QSplitter::handle { background: transparent; height: 6px; }
"""


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("CodeDeck")
    app.setStyleSheet(STYLE)
    w = Window()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
