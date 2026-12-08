"""
Grouped multiple-choice study app.

Supports the regular Quizlet-style export format:
    term<TAB>definition

Optional group metadata is supported:
    term<TAB>definition<TAB>group

You can also group cards with a comment or section heading:
    # Group: Authentication
    [Authentication]

Run:
    python multiple_choice_app.py [file1.txt file2.txt ...]
"""

import os
import random
import re
import sys
import difflib
import tkinter as tk
from tkinter import filedialog, messagebox

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DECK_DIR = os.path.join(APP_DIR, "flashcards")

BG = "#0a092d"
PANEL = "#2e3856"
WHITE = "#ffffff"
CARD_TEXT = "#282e3e"
ACCENT = "#4255ff"
GOOD = "#23b26d"
BAD = "#ff725b"
MUTED = "#a8b1ff"
FONT = "Segoe UI"


def normalized_words(text):
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return set(text.split())


def parse_line(line):
    line = line.rstrip("\r\n")
    stripped = line.strip()
    if not stripped:
        return ("blank", None)
    if stripped.startswith("#"):
        match = re.match(r"^#\s*(?:group|category)\s*:\s*(.+)$", stripped,
                         flags=re.I)
        return ("group", match.group(1).strip()) if match else ("comment", None)
    if len(stripped) >= 2 and stripped.startswith("[") and stripped.endswith("]"):
        return ("group", stripped[1:-1].strip())

    parts = line.split("\t")
    if len(parts) >= 2:
        term = parts[0].strip()
        definition = "\t".join(parts[1:]).strip()
        explicit_group = ""
        if len(parts) >= 3:
            explicit_group = parts[-1].strip()
            definition = "\t".join(parts[1:-1]).strip()
        if term and definition:
            return ("card", (term, definition, explicit_group))

    for separator in (" | ", " - ", " :: "):
        if separator in line:
            term, definition = line.split(separator, 1)
            if term.strip() and definition.strip():
                return ("card", (term.strip(), definition.strip(), ""))
    return ("unknown", stripped)


def infer_group(term, deck_name=""):
    t = term.lower()

    rules = [
        ("Identity and access", ("authentication", "authorization", "least privilege",
                                  "complete mediation", "fail-safe defaults", "secure logging",
                                  "log injection", "role plus permission", "object cloning")),
        ("Secure coding", ("safe ", "unsafe ", "use-after-free", "format-string", "aslr",
                            "ssp", "allowlisting", "denylisting", "hardcoded secret",
                            "native wrapper", "race condition", "copying code", "compiler security",
                            "technical debt", "complexity", "malicious subclass",
                            "file trust")),
        ("Standards and practices", ("sei secure", "misra", "owasp", "iso/iec", "samm",
                                     "software assurance")),
        ("DevSecOps", ("devops", "secdevops", "shift left", "pipeline", "immutable",
                       "golden image", "chaos testing", "policy as code", "compliance as code",
                       "container scanning", "software composition", "dotenv", "secret vault",
                       "network segmentation", "heavyweight security")),
        ("Threat modeling", ("threat", "asset", "weakness", "attack surface", "trust boundary",
                             "control", "security invariant", "dfd", "stride", "dread", "pasta",
                             "trike", "personae", "attack tree", "abuse case", "misuse case",
                             "broken object", "risk formula", "risk matrix", "risk register",
                             "threat catalog", "traceability", "adversary must")),
        ("AI security", ("ai ", " ai", "plot4ai", "llm", "mlsecops", "llmsecops",
                          "aisecops", "model-data", "model data", "bias", "mitre atlas",
                          "ai incident", "pyramid", "attack tree")),
        ("CTI and threat hunting", ("cyber threat", "cti", "threat hunting", "osint",
                                    "kill chain", "mitre d3fend", "mitre att&ck", "att&ck",
                                    "tactic", "technique", "structured cti", "unstructured cti",
                                    "soc", "siem")),
        ("Security metrics", ("measure", "metric", "compliance", "breach cost", "malware detections",
                              "lagging", "process security", "network security", "software security",
                              "people security", "broadly applicable", "progressive metric",
                              "security-metric", "management metric")),
        ("Human factors", ("code-review", "code review", "developer", "warning", "human factors",
                           "personality", "useful", "trusting third-party", "security mindset",
                           "competing concern", "scattered advice", "unhelpful assumption",
                           "team responsibility", "supply-chain factors")),
        ("Testing and analysis", ("sast", "dast", "iast", "penetration", "negative integration",
                                  "executable threat", "threat modeling vs", "vulnerability")),
    ]

    for group, needles in rules:
        if any(n in t for n in needles):
            return group

    if re.match(r"^[a-z]+(?:[- ][a-z]+){0,2}:? ", t):
        prefix = re.split(r"[:\-]", term, maxsplit=1)[0].strip()
        if len(prefix) <= 30:
            return prefix
    return deck_name or "Uncategorized"


class MultipleChoiceApp(tk.Tk):
    def __init__(self, initial_files):
        super().__init__()
        self.title("Grouped Multiple Choice")
        self.geometry("1050x720")
        self.minsize(820, 580)
        self.configure(bg=BG)

        self.cards = []
        self.sources = {}
        self.deck_name = ""
        self.choice_count = tk.IntVar(value=4)
        self.only_my_group = tk.BooleanVar(value=True)
        self.shuffle = tk.BooleanVar(value=True)

        self.build_header()
        self.body = tk.Frame(self, bg=BG)
        self.body.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        if initial_files:
            self.load_files(initial_files)
        else:
            self.show_home()

    def build_header(self):
        bar = tk.Frame(self, bg=BG)
        bar.pack(fill="x", padx=24, pady=16)
        tk.Label(bar, text="Grouped Multiple Choice", bg=BG, fg=WHITE,
                 font=(FONT, 18, "bold")).pack(side="left")
        self.deck_label = tk.Label(bar, text="", bg=BG, fg=MUTED, font=(FONT, 11))
        self.deck_label.pack(side="left", padx=16)
        self.make_button(bar, "Home", self.show_home, PANEL).pack(side="right", padx=4)
        self.make_button(bar, "Open file(s)...", self.open_files, PANEL).pack(side="right", padx=4)

    def make_button(self, parent, text, command, color=ACCENT, **kwargs):
        return tk.Button(parent, text=text, command=command, bg=color, fg="white",
                         activebackground=color, activeforeground="white",
                         relief="flat", bd=0, padx=14, pady=6, cursor="hand2",
                         font=(FONT, 11, "bold"), **kwargs)

    def clear_body(self):
        for widget in self.body.winfo_children():
            widget.destroy()

    def open_files(self):
        start = DEFAULT_DECK_DIR if os.path.isdir(DEFAULT_DECK_DIR) else APP_DIR
        paths = filedialog.askopenfilenames(
            title="Choose grouped multiple-choice decks",
            initialdir=start,
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if paths:
            self.load_files(paths)

    def load_files(self, paths):
        cards = []
        self.sources = {}
        skipped = 0
        for path in paths:
            try:
                deck_name = os.path.splitext(os.path.basename(path))[0]
                current_group = deck_name
                with open(path, encoding="utf-8-sig", errors="replace") as handle:
                    for line_no, line in enumerate(handle, 1):
                        kind, value = parse_line(line)
                        if kind == "group":
                            current_group = value
                        elif kind == "card":
                            term, definition, explicit_group = value
                            group = explicit_group or current_group
                            if not explicit_group and current_group == deck_name:
                                group = infer_group(term, deck_name)
                            cards.append({
                                "term": term,
                                "definition": definition,
                                "group": group,
                                "source": path,
                                "line": line_no,
                            })
                        elif kind == "unknown" and line.strip() and not line.strip().startswith("#"):
                            skipped += 1
            except OSError as exc:
                messagebox.showerror("Error", f"Could not read {path}:\n{exc}")

        if not cards:
            messagebox.showwarning("No cards", "No cards found. Use term<TAB>definition<TAB>group.")
            return

        self.cards = cards
        names = [os.path.splitext(os.path.basename(p))[0] for p in paths]
        self.deck_name = names[0] if len(names) == 1 else f"{len(names)} decks combined"
        group_count = len({c["group"] for c in cards})
        self.deck_label.config(text=f"{self.deck_name}  ·  {len(cards)} cards  ·  {group_count} groups")
        if skipped:
            messagebox.showinfo("Note", f"Skipped {skipped} line(s) that were not in a supported format.")
        self.show_home()

    def show_home(self):
        self.clear_body()
        if not self.cards:
            tk.Label(self.body, text="Load a deck to begin.", bg=BG, fg=WHITE,
                     font=(FONT, 16)).pack(pady=60)
            tk.Label(self.body,
                     text="Format: term<TAB>definition<TAB>group (the group column is optional)",
                     bg=BG, fg=MUTED, font=(FONT, 11)).pack()
            return

        wrap = tk.Frame(self.body, bg=BG)
        wrap.pack(fill="both", expand=True)

        left = tk.Frame(wrap, bg=PANEL, padx=16, pady=16)
        left.pack(side="left", fill="y", padx=(0, 16))
        tk.Label(left, text="Deck", bg=PANEL, fg=WHITE,
                 font=(FONT, 12, "bold")).pack(anchor="w")
        tk.Label(left, text=self.deck_name, bg=PANEL, fg=MUTED,
                 wraplength=220, justify="left", font=(FONT, 10)).pack(anchor="w", pady=(4, 12))

        groups = sorted({c["group"] for c in self.cards})
        tk.Label(left, text="Group filter", bg=PANEL, fg=WHITE,
                 font=(FONT, 11, "bold")).pack(anchor="w")
        self.home_group = tk.StringVar(value="All groups")
        frame = tk.Frame(left, bg=PANEL)
        frame.pack(fill="x", pady=(6, 12))
        tk.OptionMenu(frame, self.home_group, "All groups", *groups).pack(fill="x")

        tk.Checkbutton(left, text="Prefer cards from the same group",
                       variable=self.only_my_group, bg=PANEL, fg=WHITE,
                       selectcolor=BG, activebackground=PANEL, activeforeground=WHITE,
                       font=(FONT, 9)).pack(anchor="w", pady=(0, 8))
        tk.Checkbutton(left, text="Shuffle questions",
                       variable=self.shuffle, bg=PANEL, fg=WHITE,
                       selectcolor=BG, activebackground=PANEL, activeforeground=WHITE,
                       font=(FONT, 9)).pack(anchor="w")

        count_frame = tk.Frame(left, bg=PANEL)
        count_frame.pack(fill="x", pady=(12, 8))
        tk.Label(count_frame, text="Options:", bg=PANEL, fg=WHITE,
                 font=(FONT, 9)).pack(side="left")
        for n in (3, 4, 5, 6):
            tk.Radiobutton(count_frame, text=str(n), variable=self.choice_count, value=n,
                           bg=PANEL, fg=WHITE, selectcolor=BG,
                           activebackground=PANEL, activeforeground=WHITE,
                           font=(FONT, 9)).pack(side="left")

        self.make_button(left, "Manage groups...", self.manage_groups).pack(fill="x", pady=(12, 4))
        self.make_button(left, "Save grouped deck...", self.save_deck, PANEL).pack(fill="x", pady=4)

        right = tk.Frame(wrap, bg=BG)
        right.pack(side="left", fill="both", expand=True)
        tk.Label(right, text=self.deck_name, bg=BG, fg=WHITE,
                 font=(FONT, 20, "bold"), wraplength=600).pack(anchor="w")
        tk.Label(right, text=f"{len(self.cards)} cards across {len(groups)} groups",
                 bg=BG, fg=MUTED, font=(FONT, 11)).pack(anchor="w", pady=(0, 20))

        tile = tk.Frame(right, bg=PANEL, padx=18, pady=16, cursor="hand2")
        tile.pack(fill="x", pady=8)
        tk.Label(tile, text="Start practice", bg=PANEL, fg=WHITE,
                 font=(FONT, 14, "bold")).pack(anchor="w")
        tk.Label(tile,
                 text="Distractors are ranked from the same conceptual group, then nearby terms.",
                 bg=PANEL, fg=MUTED, font=(FONT, 10)).pack(anchor="w")
        for widget in tile.winfo_children():
            widget.bind("<Button-1>", lambda e: self.start_quiz())
        tile.bind("<Button-1>", lambda e: self.start_quiz())

    def manage_groups(self):
        dialog = tk.Toplevel(self)
        dialog.title("Manage card groups")
        dialog.geometry("760x560")
        dialog.configure(bg=BG)
        dialog.transient(self)

        top = tk.Frame(dialog, bg=BG)
        top.pack(fill="x", padx=16, pady=12)
        tk.Label(top, text="Choose a card, then enter a group name.",
                 bg=BG, fg=WHITE, font=(FONT, 11)).pack(side="left")

        search = tk.Entry(top, bg=PANEL, fg=WHITE, insertbackground=WHITE,
                          relief="flat", font=(FONT, 10))
        search.pack(side="right", width=220, ipady=4)

        body = tk.Frame(dialog, bg=BG)
        body.pack(fill="both", expand=True, padx=16)
        left = tk.Frame(body, bg=PANEL)
        left.pack(side="left", fill="both", expand=True)
        scrollbar = tk.Scrollbar(left)
        scrollbar.pack(side="right", fill="y")
        cards_list = tk.Listbox(left, yscrollcommand=scrollbar.set,
                                bg=BG, fg=WHITE, selectbackground=ACCENT,
                                relief="flat", font=(FONT, 9), height=22)
        cards_list.pack(fill="both", expand=True)
        scrollbar.config(command=cards_list.yview)

        right = tk.Frame(body, bg=PANEL, padx=14, pady=14)
        right.pack(side="left", fill="y", padx=(12, 0))
        tk.Label(right, text="Selected card", bg=PANEL, fg=MUTED,
                 font=(FONT, 9, "bold")).pack(anchor="w")
        term_label = tk.Label(right, text="", bg=PANEL, fg=WHITE,
                              wraplength=250, justify="left", font=(FONT, 11, "bold"))
        term_label.pack(anchor="w", pady=(4, 10), fill="x")
        tk.Label(right, text="Group", bg=PANEL, fg=WHITE,
                 font=(FONT, 10)).pack(anchor="w")
        group_entry = tk.Entry(right, bg=BG, fg=WHITE, insertbackground=WHITE,
                               relief="flat", font=(FONT, 10))
        group_entry.pack(fill="x", ipady=5, pady=(4, 12))

        displayed = []

        def refresh(*_):
            query = search.get().lower()
            cards_list.delete(0, "end")
            displayed.clear()
            for card in self.cards:
                if query and query not in (card["term"] + " " + card["group"] + " " + card["definition"]).lower():
                    continue
                displayed.append(card)
                cards_list.insert("end", f"{card['term']}  [{card['group']}]")

        def select(_=None):
            selection = cards_list.curselection()
            if not selection:
                return
            card = displayed[selection[0]]
            term_label.config(text=card["term"])
            group_entry.delete(0, "end")
            group_entry.insert(0, card["group"])

        def apply():
            selection = cards_list.curselection()
            if not selection:
                messagebox.showinfo("Groups", "Select a card first.", parent=dialog)
                return
            card = displayed[selection[0]]
            group = group_entry.get().strip()
            if not group:
                messagebox.showinfo("Groups", "Group name cannot be blank.", parent=dialog)
                return
            card["group"] = group
            refresh()

        cards_list.bind("<<ListboxSelect>>", select)
        search.bind("<KeyRelease>", refresh)
        self.make_button(right, "Apply group", apply).pack(fill="x")
        refresh()

    def save_deck(self):
        path = filedialog.asksaveasfilename(
            title="Save grouped deck",
            initialdir=DEFAULT_DECK_DIR if os.path.isdir(DEFAULT_DECK_DIR) else APP_DIR,
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")])
        if not path:
            return
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("# Grouped multiple-choice deck\n")
            for card in self.cards:
                handle.write(f"{card['term']}\t{card['definition']}\t{card['group']}\n")
        messagebox.showinfo("Saved", f"Saved grouped deck to:\n{path}")

    def question_cards(self, override_cards=None):
        if override_cards is not None:
            cards = list(override_cards)
        else:
            selected = self.home_group.get() if hasattr(self, "home_group") else "All groups"
            cards = self.cards if selected == "All groups" else [c for c in self.cards if c["group"] == selected]
            cards = list(cards)
        if self.shuffle.get():
            random.shuffle(cards)
        return cards

    def similarity(self, card, current):
        current_words = normalized_words(current["term"] + " " + current["definition"])
        candidate_words = normalized_words(card["term"] + " " + card["definition"])
        overlap = len(current_words & candidate_words)
        union = len(current_words | candidate_words) or 1
        return overlap / union

    def start_quiz(self, practice_cards=None):
        cards = self.question_cards(practice_cards)
        if len(cards) < 2:
            messagebox.showinfo("Learn", "Select a group or load a deck with at least 2 cards.")
            return

        count = max(3, min(self.choice_count.get(), len(cards)))
        self.clear_body()
        queue = list(cards)
        state = {"queue": queue, "total": len(queue), "mastered": 0,
                 "missed": [], "answered": False, "choices": [], "answer": None,
                 "question_no": 0}

        top = tk.Frame(self.body, bg=BG)
        top.pack(fill="x")
        counter = tk.Label(top, bg=BG, fg=WHITE, font=(FONT, 12, "bold"))
        counter.pack(side="left")
        canvas = tk.Canvas(self.body, height=6, bg=PANEL, highlightthickness=0)
        canvas.pack(fill="x", pady=(0, 12))
        progress = canvas.create_rectangle(0, 0, 0, 6, fill=ACCENT, width=0)

        frame = tk.Frame(self.body, bg=PANEL, padx=24, pady=20)
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Choose the matching answer", bg=PANEL, fg=MUTED,
                 font=(FONT, 10, "bold")).pack(anchor="w")
        prompt = tk.Label(frame, bg=PANEL, fg=WHITE, font=(FONT, 17),
                          justify="left", wraplength=820)
        prompt.pack(anchor="w", pady=(8, 16), fill="x")
        options = tk.Frame(frame, bg=PANEL)
        options.pack(fill="both", expand=True)
        feedback = tk.Label(frame, bg=PANEL, fg=WHITE, font=(FONT, 11, "bold"))
        feedback.pack(anchor="w", pady=(8, 0))
        option_labels = []

        def make_choices(card):
            others = [c for c in self.cards if c is not card]
            if self.only_my_group.get():
                same = [c for c in others if c["group"] == card["group"]]
                other = [c for c in others if c["group"] != card["group"]]
            else:
                same = []
                other = others

            same.sort(key=lambda c: (-self.similarity(c, card), random.random()))
            other.sort(key=lambda c: (-self.similarity(c, card), random.random()))

            distractors = []
            selected_cards = []
            for pool in (same, other):
                if len(distractors) >= count - 1:
                    break
                for candidate in pool:
                    if len(distractors) >= count - 1:
                        break
                    distractor = candidate["term"]
                    if distractor == card["term"] or distractor in distractors:
                        continue
                    if concepts_are_duplicate(card, candidate):
                        continue
                    if any(concepts_are_duplicate(existing_card, candidate)
                           for existing_card in selected_cards):
                        continue
                    distractors.append(distractor)
                    selected_cards.append(candidate)

            choices = distractors + [card["term"]]
            random.shuffle(choices)
            return choices

        def render():
            if not state["queue"]:
                finish()
                return
            state["answered"] = False
            card = state["queue"][0]
            state["question_no"] += 1
            counter.config(text=f"Mastered {state['mastered']} / {state['total']}")
            canvas.update_idletasks()
            canvas.coords(progress, 0, 0, canvas.winfo_width() * state["mastered"] / state["total"], 6)
            prompt.config(text=card["definition"])
            feedback.config(text="", fg=WHITE)
            choices = make_choices(card)
            state["choices"] = choices
            state["answer"] = card["term"]

            for widget in options.winfo_children():
                widget.destroy()
            option_labels.clear()
            for index, choice in enumerate(choices):
                label = tk.Label(options, text=f"{index + 1}.  {choice}", bg=BG, fg=WHITE,
                                 font=(FONT, 11), justify="left", anchor="w", padx=14, pady=10,
                                 wraplength=800, cursor="hand2")
                label.pack(fill="x", pady=4)
                label.bind("<Button-1>", lambda e, i=index: pick(i))
                option_labels.append(label)

        def pick(index):
            if state["answered"]:
                return
            state["answered"] = True
            card = state["queue"][0]
            correct = state["choices"][index] == state["answer"]
            for i, label in enumerate(option_labels):
                if state["choices"][i] == state["answer"]:
                    label.config(bg=GOOD)
                elif i == index:
                    label.config(bg=BAD)

            if correct:
                feedback.config(text=f"Correct — {card['group']}", fg=GOOD)
                state["queue"].pop(0)
                state["mastered"] += 1
                question_no = state["question_no"]
                self.after(650, lambda: render() if state["question_no"] == question_no else None)
            else:
                feedback.config(text=f"Not quite — {card['group']}. This card will come back.", fg=BAD)
                if card not in state["missed"]:
                    state["missed"].append(card)
                state["queue"].pop(0)
                state["queue"].insert(min(3, len(state["queue"])), card)

                def continue_quiz(_event=None):
                    if state["answered"]:
                        self.unbind_all("<Return>")
                        render()

                continue_btn = self.make_button(frame, "Continue  (Enter)", continue_quiz)
                continue_btn.pack(anchor="e", pady=(8, 0))
                self.bind_all("<Return>", continue_quiz)

        def finish():
            missed = state["missed"]
            score = state["mastered"]
            headline = f"Completed {state['total']} cards. {score} mastered."
            self.show_results(headline, missed)

        def key(event):
            if event.char in "123456":
                index = int(event.char) - 1
                if index < len(state["choices"]):
                    pick(index)

        self.bind_all("<Key>", key)
        render()

    def show_results(self, headline, missed):
        self.bind_all("<Key>", lambda e: None)
        self.clear_body()
        tk.Label(self.body, text="Round complete", bg=BG, fg=MUTED,
                 font=(FONT, 11, "bold")).pack(anchor="w")
        tk.Label(self.body, text=headline, bg=BG, fg=WHITE,
                 font=(FONT, 20, "bold")).pack(anchor="w", pady=(4, 16))

        row = tk.Frame(self.body, bg=BG)
        row.pack(fill="x", pady=(0, 16))
        if missed:
            self.make_button(row, "Practice missed", lambda: self.start_quiz(missed)).pack(side="left", padx=(0, 8))
        self.make_button(row, "Restart", self.start_quiz).pack(side="left", padx=(0, 8))
        self.make_button(row, "Home", self.show_home, PANEL).pack(side="left")

        if not missed:
            tk.Label(self.body, text="No cards missed — nice work!", bg=BG, fg=GOOD,
                     font=(FONT, 14)).pack(anchor="w")
            return

        tk.Label(self.body, text=f"Cards to review ({len(missed)})", bg=BG, fg=WHITE,
                 font=(FONT, 12, "bold")).pack(anchor="w", pady=(0, 6))
        container = tk.Frame(self.body, bg=BG)
        container.pack(fill="both", expand=True)
        canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        window = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(window, width=e.width))
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for card in missed:
            row_card = tk.Frame(inner, bg=PANEL, padx=14, pady=10)
            row_card.pack(fill="x", pady=4)
            tk.Label(row_card, text=f"{card['term']}\n[{card['group']}]",
                     bg=PANEL, fg=WHITE, font=(FONT, 11, "bold"),
                     wraplength=260, justify="left", width=32, anchor="nw").pack(side="left", anchor="n")
            tk.Label(row_card, text=card["definition"], bg=PANEL, fg=WHITE,
                     font=(FONT, 10), wraplength=540, justify="left", anchor="w").pack(side="left", fill="x", padx=(12, 0))

    def start_quiz_cards(self, cards):
        old_cards = self.cards
        self.cards = list(cards)
        self.start_quiz()
        self.cards = old_cards


def normalize_concept(text):
    words = re.sub(r"[^a-z0-9]+", " ", text.lower()).split()
    stop_words = {"a", "an", "and", "of", "the", "to", "vs", "versus", "or"}

    normalized = []
    for word in words:
        if word in stop_words:
            continue
        if len(word) > 4 and word.endswith("ies"):
            word = word[:-3] + "y"
        elif len(word) > 4 and word.endswith("s"):
            word = word[:-1]
        normalized.append(word)
    return set(normalized)


def concepts_are_duplicate(card_a, card_b):
    words_a = normalize_concept(card_a["term"])
    words_b = normalize_concept(card_b["term"])

    if words_a == words_b:
        return True

    union = words_a | words_b
    jaccard = len(words_a & words_b) / len(union) if union else 0
    if jaccard >= 0.78:
        return True

    term_a = " ".join(sorted(words_a))
    term_b = " ".join(sorted(words_b))
    if difflib.SequenceMatcher(None, term_a, term_b).ratio() >= 0.82:
        return True

    definition_a = re.sub(r"[^a-z0-9]+", " ", card_a["definition"].lower()).strip()
    definition_b = re.sub(r"[^a-z0-9]+", " ", card_b["definition"].lower()).strip()
    if definition_a and definition_b:
        ratio = difflib.SequenceMatcher(None, definition_a, definition_b).ratio()
        if ratio >= 0.90:
            return True

    return False


if __name__ == "__main__":
    try:
        app = MultipleChoiceApp(sys.argv[1:])
        app.mainloop()
    except tk.TclError as exc:
        message = str(exc)
        if "init.tcl" in message.lower() or "tcl wasn't installed" in message.lower():
            print(
                "Tkinter could not start because Tcl/Tk is missing or misconfigured for this Python install.\n"
                "\n"
                "Windows fixes:\n"
                "1) Re-run the Python installer for this version and choose Modify -> Tcl/Tk and IDLE.\n"
                "2) Or install a fresh Python release from python.org and ensure Tcl/Tk is selected.\n"
                "3) After reinstalling, verify with: python -m tkinter\n",
                file=sys.stderr,
            )
            sys.exit(1)
        raise
