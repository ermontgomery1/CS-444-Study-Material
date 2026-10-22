"""
Quizlet-style flashcard app.

Loads .txt files where each line is one card:  term<TAB>definition
(Quizlet's default export format). Lines separated by " - " or " | " also work.
Blank lines and lines starting with '#' are ignored.

Modes:
  Flashcards - flip cards, move between them with the arrow keys
  Learn      - multiple choice questions
  Write      - type the answer, with fuzzy matching and "I was right" override

Run:  python flashcard_app.py [file1.txt file2.txt ...]
"""

import difflib
import os
import random
import re
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DECK_DIR = os.path.join(APP_DIR, "flashcards")

# Colors
BG = "#0a092d"
PANEL = "#2e3856"
CARD = "#ffffff"
CARD_BACK = "#f6f7fb"
TEXT = "#ffffff"
CARD_TEXT = "#282e3e"
ACCENT = "#4255ff"
GOOD = "#23b26d"
BAD = "#ff725b"
MUTED = "#a8b1ff"

FONT = "Segoe UI"


# ---------------------------------------------------------------- data

def parse_line(line):
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    # Strip a leading line number some exports add ("12\tterm\tdef")
    parts = line.split("\t")
    if len(parts) >= 3 and parts[0].strip().isdigit():
        parts = parts[1:]
    if len(parts) >= 2:
        return parts[0].strip(), "\t".join(parts[1:]).strip()
    for sep in (" | ", " - ", " :: "):
        if sep in line:
            term, definition = line.split(sep, 1)
            return term.strip(), definition.strip()
    return None


def load_deck(path):
    cards, skipped = [], 0
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for line in f:
            card = parse_line(line)
            if card and card[0] and card[1]:
                cards.append({"term": card[0], "definition": card[1]})
            elif line.strip() and not line.strip().startswith("#"):
                skipped += 1
    return cards, skipped


def normalize(text):
    text = text.lower()
    text = re.sub(r"\([^)]*\)", " ", text)       # drop parentheticals like (CWE-79)
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    return " ".join(text.split())


def is_close_enough(given, expected):
    g, e = normalize(given), normalize(expected)
    if not g:
        return False
    if g == e or g == normalize(re.sub(r"[()]", " ", expected)):
        return True
    return difflib.SequenceMatcher(None, g, e).ratio() >= 0.85


# ---------------------------------------------------------------- UI helpers

def button(parent, text, command, color=ACCENT, **kw):
    return tk.Button(parent, text=text, command=command, bg=color, fg="white",
                     activebackground=color, activeforeground="white",
                     relief="flat", bd=0, padx=14, pady=6, cursor="hand2",
                     font=(FONT, 11, "bold"), **kw)


class FlashcardApp(tk.Tk):
    def __init__(self, initial_files):
        super().__init__()
        self.title("Flashcards")
        self.geometry("1000x700")
        self.minsize(760, 560)
        self.configure(bg=BG)

        self.cards = []          # all cards from loaded decks
        self.deck_name = ""
        self.answer_with = tk.StringVar(value="definition")  # what's shown on the back
        self.shuffle_on = tk.BooleanVar(value=True)

        self._build_header()
        self.body = tk.Frame(self, bg=BG)
        self.body.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        self.bind_all("<Key>", self._on_key)
        self.key_handler = None

        if initial_files:
            self.load_files(initial_files)
        else:
            self.show_home()

    # ------------------------------------------------------------ header / home

    def _build_header(self):
        bar = tk.Frame(self, bg=BG)
        bar.pack(fill="x", padx=24, pady=16)
        tk.Label(bar, text="Flashcards", bg=BG, fg=TEXT,
                 font=(FONT, 18, "bold")).pack(side="left")
        self.deck_label = tk.Label(bar, text="", bg=BG, fg=MUTED, font=(FONT, 11))
        self.deck_label.pack(side="left", padx=16)
        button(bar, "Home", self.show_home, PANEL).pack(side="right", padx=4)
        button(bar, "Open file(s)...", self.open_files, PANEL).pack(side="right", padx=4)

    def clear_body(self):
        self.key_handler = None
        for w in self.body.winfo_children():
            w.destroy()

    def open_files(self):
        start = DEFAULT_DECK_DIR if os.path.isdir(DEFAULT_DECK_DIR) else APP_DIR
        paths = filedialog.askopenfilenames(
            title="Choose flashcard file(s)", initialdir=start,
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if paths:
            self.load_files(paths)

    def load_files(self, paths):
        cards, skipped_total = [], 0
        for p in paths:
            try:
                c, skipped = load_deck(p)
            except OSError as e:
                messagebox.showerror("Error", f"Could not read {p}:\n{e}")
                continue
            cards.extend(c)
            skipped_total += skipped
        if not cards:
            messagebox.showwarning("No cards", "No cards found. Each line should be:\nterm<TAB>definition")
            return
        self.cards = cards
        names = [os.path.splitext(os.path.basename(p))[0] for p in paths]
        self.deck_name = names[0] if len(names) == 1 else f"{len(names)} decks combined"
        self.deck_label.config(text=f"{self.deck_name}  ·  {len(cards)} cards")
        if skipped_total:
            messagebox.showinfo("Note", f"Skipped {skipped_total} line(s) that weren't in term<TAB>definition format.")
        self.show_home()

    def show_home(self):
        self.clear_body()
        wrap = tk.Frame(self.body, bg=BG)
        wrap.pack(fill="both", expand=True)

        # Deck list from the flashcards folder
        left = tk.Frame(wrap, bg=PANEL, padx=16, pady=16)
        left.pack(side="left", fill="y", padx=(0, 16))
        tk.Label(left, text="Decks in /flashcards", bg=PANEL, fg=TEXT,
                 font=(FONT, 12, "bold")).pack(anchor="w")
        tk.Label(left, text="Ctrl/Shift-click to combine decks", bg=PANEL, fg=MUTED,
                 font=(FONT, 9)).pack(anchor="w", pady=(0, 8))
        lb = tk.Listbox(left, selectmode="extended", width=36, height=16, bg=BG, fg=TEXT,
                        selectbackground=ACCENT, relief="flat", font=(FONT, 10),
                        highlightthickness=0, activestyle="none")
        lb.pack(fill="y", expand=True)
        files = []
        if os.path.isdir(DEFAULT_DECK_DIR):
            files = sorted(f for f in os.listdir(DEFAULT_DECK_DIR) if f.lower().endswith(".txt"))
        for f in files:
            lb.insert("end", os.path.splitext(f)[0])
        if not files:
            lb.insert("end", "(no .txt files found)")

        def load_selected(_=None):
            sel = lb.curselection()
            if sel and files:
                self.load_files([os.path.join(DEFAULT_DECK_DIR, files[i]) for i in sel])
        lb.bind("<Double-Button-1>", load_selected)
        button(left, "Load selected", load_selected).pack(fill="x", pady=(10, 0))

        # Mode picker
        right = tk.Frame(wrap, bg=BG)
        right.pack(side="left", fill="both", expand=True)
        if not self.cards:
            tk.Label(right, text="Load a deck to start studying.", bg=BG, fg=TEXT,
                     font=(FONT, 16)).pack(pady=60)
            tk.Label(right, text="Files should have one card per line:  term<TAB>definition",
                     bg=BG, fg=MUTED, font=(FONT, 11)).pack()
            return

        tk.Label(right, text=self.deck_name, bg=BG, fg=TEXT,
                 font=(FONT, 20, "bold"), wraplength=520, justify="left").pack(anchor="w")
        tk.Label(right, text=f"{len(self.cards)} cards", bg=BG, fg=MUTED,
                 font=(FONT, 11)).pack(anchor="w", pady=(0, 16))

        opts = tk.Frame(right, bg=BG)
        opts.pack(anchor="w", pady=(0, 16))
        tk.Label(opts, text="Prompt with:", bg=BG, fg=TEXT, font=(FONT, 11)).pack(side="left")
        for label, value in (("Term", "definition"), ("Definition", "term")):
            tk.Radiobutton(opts, text=label, variable=self.answer_with, value=value,
                           bg=BG, fg=TEXT, selectcolor=PANEL, activebackground=BG,
                           activeforeground=TEXT, font=(FONT, 11)).pack(side="left", padx=6)
        tk.Checkbutton(opts, text="Shuffle", variable=self.shuffle_on, bg=BG, fg=TEXT,
                       selectcolor=PANEL, activebackground=BG, activeforeground=TEXT,
                       font=(FONT, 11)).pack(side="left", padx=16)

        modes = [
            ("Flashcards", "Flip through cards with the arrow keys.",
             lambda: self.start_flashcards(self.cards)),
            ("Learn", "Multiple choice. Missed questions come back until you get them.",
             lambda: self.start_learn(self.cards)),
            ("Write", "Type the answer. Small typos are forgiven.",
             lambda: self.start_write(self.cards)),
        ]
        for name, desc, cmd in modes:
            tile = tk.Frame(right, bg=PANEL, padx=18, pady=14, cursor="hand2")
            tile.pack(fill="x", pady=6)
            t = tk.Label(tile, text=name, bg=PANEL, fg=TEXT, font=(FONT, 14, "bold"), cursor="hand2")
            t.pack(anchor="w")
            d = tk.Label(tile, text=desc, bg=PANEL, fg=MUTED, font=(FONT, 10), cursor="hand2")
            d.pack(anchor="w")
            for w in (tile, t, d):
                w.bind("<Button-1>", lambda e, c=cmd: c())

    # ------------------------------------------------------------ helpers

    def prompt_and_answer(self, card):
        """Return (prompt, answer) according to the 'Prompt with' setting."""
        if self.answer_with.get() == "definition":
            return card["term"], card["definition"]
        return card["definition"], card["term"]

    def ordered(self, cards):
        cards = list(cards)
        if self.shuffle_on.get():
            random.shuffle(cards)
        return cards

    def _on_key(self, event):
        if self.key_handler and not isinstance(event.widget, tk.Entry):
            self.key_handler(event)

    def progress_bar(self, parent):
        canvas = tk.Canvas(parent, height=6, bg=PANEL, highlightthickness=0)
        canvas.pack(fill="x", pady=(0, 12))
        bar = canvas.create_rectangle(0, 0, 0, 6, fill=ACCENT, width=0)

        def update(fraction):
            canvas.update_idletasks()
            canvas.coords(bar, 0, 0, canvas.winfo_width() * fraction, 6)
        return update

    # ------------------------------------------------------------ Flashcards mode

    def start_flashcards(self, cards):
        self.clear_body()
        state = {"deck": self.ordered(cards), "i": 0, "flipped": False}

        top = tk.Frame(self.body, bg=BG)
        top.pack(fill="x")
        counter = tk.Label(top, bg=BG, fg=TEXT, font=(FONT, 12, "bold"))
        counter.pack(side="left")
        set_progress = self.progress_bar(self.body)

        card = tk.Frame(self.body, bg=CARD, cursor="hand2")
        card.pack(fill="both", expand=True, pady=8)
        side = tk.Label(card, bg=CARD, fg="#939bb4", font=(FONT, 10, "bold"))
        side.pack(anchor="nw", padx=16, pady=10)
        text = tk.Label(card, bg=CARD, fg=CARD_TEXT, font=(FONT, 20),
                        wraplength=820, justify="center", cursor="hand2")
        text.pack(expand=True, fill="both", padx=30, pady=(0, 30))
        card.bind("<Configure>", lambda e: text.config(wraplength=max(300, e.width - 80)))

        controls = tk.Frame(self.body, bg=BG)
        controls.pack(fill="x", pady=(8, 0))
        tk.Label(controls, text="←/→: previous/next card   Space: flip",
                 bg=BG, fg=MUTED, font=(FONT, 9)).pack(side="bottom", pady=(8, 0))
        button(controls, "←  Previous", lambda: move(-1), PANEL).pack(side="left")
        button(controls, "Flip", lambda: flip(), PANEL).pack(side="left", expand=True)
        button(controls, "Next  →", lambda: move(1), PANEL).pack(side="right")

        def render():
            deck, i = state["deck"], state["i"]
            prompt, answer = self.prompt_and_answer(deck[i])
            flipped = state["flipped"]
            bg = CARD_BACK if flipped else CARD
            for w in (card, side, text):
                w.config(bg=bg)
            front_label = "TERM" if self.answer_with.get() == "definition" else "DEFINITION"
            back_label = "DEFINITION" if front_label == "TERM" else "TERM"
            side.config(text=back_label if flipped else front_label)
            body = answer if flipped else prompt
            text.config(text=body, font=(FONT, 16 if len(body) > 160 else 20))
            counter.config(text=f"{i + 1} / {len(deck)}")
            set_progress((i + 1) / len(deck))

        def flip(_=None):
            state["flipped"] = not state["flipped"]
            render()

        def move(step):
            new_i = state["i"] + step
            if 0 <= new_i < len(state["deck"]):
                state["i"] = new_i
                state["flipped"] = False
                render()

        for w in (card, side, text):
            w.bind("<Button-1>", flip)

        def keys(e):
            if e.keysym in ("space", "Up", "Down"):
                flip()
            elif e.keysym == "Right":
                move(1)
            elif e.keysym == "Left":
                move(-1)
        self.key_handler = keys
        render()

    # ------------------------------------------------------------ Learn mode (multiple choice)

    def start_learn(self, cards):
        if len(cards) < 2:
            messagebox.showinfo("Learn", "Need at least 2 cards for multiple choice.")
            return
        self.clear_body()
        queue = self.ordered(cards)
        state = {"queue": queue, "total": len(queue), "mastered": 0,
                 "first_try_wrong": [], "answered": False, "missed_this": set()}

        top = tk.Frame(self.body, bg=BG)
        top.pack(fill="x")
        counter = tk.Label(top, bg=BG, fg=TEXT, font=(FONT, 12, "bold"))
        counter.pack(side="left")
        set_progress = self.progress_bar(self.body)

        qframe = tk.Frame(self.body, bg=PANEL, padx=24, pady=20)
        qframe.pack(fill="both", expand=True)
        tk.Label(qframe, text="Choose the matching answer", bg=PANEL, fg=MUTED,
                 font=(FONT, 10, "bold")).pack(anchor="w")
        qtext = tk.Label(qframe, bg=PANEL, fg=TEXT, font=(FONT, 16), justify="left",
                         wraplength=820)
        qtext.pack(anchor="w", pady=(8, 16), fill="x")
        qframe.bind("<Configure>", lambda e: qtext.config(wraplength=max(300, e.width - 60)))

        options_frame = tk.Frame(qframe, bg=PANEL)
        options_frame.pack(fill="both", expand=True)
        options_frame.bind("<Configure>", lambda e: [w.config(wraplength=max(300, e.width - 40))
                                                     for w in option_widgets])
        feedback = tk.Label(qframe, bg=PANEL, fg=TEXT, font=(FONT, 11, "bold"))
        feedback.pack(anchor="w", pady=(8, 0))
        next_btn = button(qframe, "Continue  (Enter)", lambda: advance())
        tk.Label(self.body, text="Press 1-4 to answer, Enter to continue", bg=BG,
                 fg=MUTED, font=(FONT, 9)).pack(pady=(8, 0))

        option_widgets = []

        def render():
            if not state["queue"]:
                return finish()
            state["answered"] = False
            card = state["queue"][0]
            prompt, answer = self.prompt_and_answer(card)
            counter.config(text=f"Mastered {state['mastered']} / {state['total']}")
            set_progress(state["mastered"] / state["total"])
            qtext.config(text=prompt)
            feedback.config(text="")
            next_btn.pack_forget()

            pool = list({self.prompt_and_answer(c)[1] for c in self.cards} - {answer})
            choices = random.sample(pool, min(3, len(pool))) + [answer]
            random.shuffle(choices)
            state["choices"], state["answer"] = choices, answer

            for w in options_frame.winfo_children():
                w.destroy()
            option_widgets.clear()
            for n, choice in enumerate(choices):
                b = tk.Label(options_frame, text=f"{n + 1}.  {choice}", bg=BG, fg=TEXT,
                             font=(FONT, 11), justify="left", anchor="w", padx=14, pady=10,
                             wraplength=800, cursor="hand2")
                b.pack(fill="x", pady=4)
                b.bind("<Button-1>", lambda e, k=n: pick(k))
                option_widgets.append(b)
            state["question_no"] = state.get("question_no", 0) + 1

        def pick(k):
            if state["answered"] or k >= len(state["choices"]):
                return
            state["answered"] = True
            card = state["queue"][0]
            correct = state["choices"][k] == state["answer"]
            for n, w in enumerate(option_widgets):
                if state["choices"][n] == state["answer"]:
                    w.config(bg=GOOD)
                elif n == k:
                    w.config(bg=BAD)
            if correct:
                feedback.config(text="Correct!", fg=GOOD)
                state["queue"].pop(0)
                state["mastered"] += 1
                q = state["question_no"]
                self.after(700, lambda: render() if state["question_no"] == q else None)
            else:
                feedback.config(text="Not quite — you'll see this one again.", fg=BAD)
                if id(card) not in state["missed_this"]:
                    state["missed_this"].add(id(card))
                    state["first_try_wrong"].append(card)
                # Re-insert a few positions later
                state["queue"].pop(0)
                state["queue"].insert(min(len(state["queue"]), 3), card)
                next_btn.pack(anchor="e", pady=(8, 0))

        def advance():
            if state["answered"]:
                render()

        def finish():
            missed = state["first_try_wrong"]
            self.show_results(
                f"Done! {state['total'] - len(missed)} of {state['total']} right on the first try.",
                missed,
                [("Practice missed cards", lambda: self.start_learn(missed)) if len(missed) >= 2 else None,
                 ("Restart all", lambda: self.start_learn(cards))])

        def keys(e):
            if e.char in "1234" and e.char:
                pick(int(e.char) - 1)
            elif e.keysym == "Return":
                advance()
        self.key_handler = keys
        render()

    # ------------------------------------------------------------ Write mode

    def start_write(self, cards):
        self.clear_body()
        state = {"deck": self.ordered(cards), "i": 0, "correct": 0, "missed": [], "checked": False}

        top = tk.Frame(self.body, bg=BG)
        top.pack(fill="x")
        counter = tk.Label(top, bg=BG, fg=TEXT, font=(FONT, 12, "bold"))
        counter.pack(side="left")
        score = tk.Label(top, bg=BG, fg=MUTED, font=(FONT, 11))
        score.pack(side="right")
        set_progress = self.progress_bar(self.body)

        frame = tk.Frame(self.body, bg=PANEL, padx=24, pady=20)
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Type the answer", bg=PANEL, fg=MUTED,
                 font=(FONT, 10, "bold")).pack(anchor="w")
        qtext = tk.Label(frame, bg=PANEL, fg=TEXT, font=(FONT, 16), justify="left", wraplength=820)
        qtext.pack(anchor="w", pady=(8, 16), fill="x")
        frame.bind("<Configure>", lambda e: (qtext.config(wraplength=max(300, e.width - 60)),
                                             reveal.config(wraplength=max(300, e.width - 60))))

        entry = tk.Entry(frame, font=(FONT, 14), bg=BG, fg=TEXT, insertbackground=TEXT,
                         relief="flat")
        entry.pack(fill="x", ipady=8)
        feedback = tk.Label(frame, bg=PANEL, font=(FONT, 12, "bold"))
        feedback.pack(anchor="w", pady=(12, 0))
        reveal = tk.Label(frame, bg=PANEL, fg=TEXT, font=(FONT, 12), justify="left", wraplength=820)
        reveal.pack(anchor="w", pady=(4, 0), fill="x")

        btns = tk.Frame(frame, bg=PANEL)
        btns.pack(fill="x", side="bottom", pady=(12, 0))
        check_btn = button(btns, "Check  (Enter)", lambda: check())
        check_btn.pack(side="right")
        dont_know = button(btns, "Don't know", lambda: check(give_up=True), PANEL)
        dont_know.pack(side="right", padx=8)
        override_btn = button(btns, "I was right", lambda: override(), GOOD)
        tk.Label(self.body, text="Enter: check / next", bg=BG, fg=MUTED,
                 font=(FONT, 9)).pack(pady=(8, 0))

        def render():
            if state["i"] >= len(state["deck"]):
                return finish()
            state["checked"] = False
            prompt, _ = self.prompt_and_answer(state["deck"][state["i"]])
            qtext.config(text=prompt)
            counter.config(text=f"{state['i'] + 1} / {len(state['deck'])}")
            score.config(text=f"Correct: {state['correct']}    Missed: {len(state['missed'])}")
            set_progress(state["i"] / len(state["deck"]))
            entry.config(state="normal")
            entry.delete(0, "end")
            entry.focus_set()
            feedback.config(text="")
            reveal.config(text="")
            override_btn.pack_forget()
            check_btn.config(text="Check  (Enter)")

        def check(give_up=False):
            if state["checked"]:
                state["i"] += 1
                return render()
            state["checked"] = True
            card = state["deck"][state["i"]]
            _, answer = self.prompt_and_answer(card)
            given = entry.get()
            entry.config(state="disabled")
            if not give_up and is_close_enough(given, answer):
                state["correct"] += 1
                feedback.config(text="Correct!", fg=GOOD)
                reveal.config(text=f"Answer: {answer}")
            else:
                state["missed"].append(card)
                feedback.config(text="Study this one:" if give_up or not given.strip()
                                else f"Incorrect — you wrote: {given}", fg=BAD)
                reveal.config(text=f"Answer: {answer}")
                if given.strip() and not give_up:
                    override_btn.pack(side="left")
            check_btn.config(text="Next  (Enter)")
            score.config(text=f"Correct: {state['correct']}    Missed: {len(state['missed'])}")

        def override():
            if state["missed"] and state["missed"][-1] is state["deck"][state["i"]]:
                state["missed"].pop()
                state["correct"] += 1
            state["i"] += 1
            render()

        def finish():
            self.show_results(
                f"You got {state['correct']} of {len(state['deck'])} correct.",
                state["missed"],
                [("Retry missed cards", lambda: self.start_write(state["missed"])),
                 ("Restart all", lambda: self.start_write(cards))])

        entry.bind("<Return>", lambda e: check())
        self.key_handler = lambda e: check() if e.keysym == "Return" else None
        render()

    # ------------------------------------------------------------ results screen

    def show_results(self, headline, missed, actions):
        self.clear_body()
        tk.Label(self.body, text="Round complete", bg=BG, fg=MUTED,
                 font=(FONT, 11, "bold")).pack(anchor="w")
        tk.Label(self.body, text=headline, bg=BG, fg=TEXT,
                 font=(FONT, 20, "bold")).pack(anchor="w", pady=(4, 16))

        row = tk.Frame(self.body, bg=BG)
        row.pack(fill="x", pady=(0, 16))
        for item in actions:
            if item is None:
                continue
            label, cmd = item
            if label.lower().startswith(("study missed", "practice missed", "retry missed")) and not missed:
                continue
            button(row, label, cmd).pack(side="left", padx=(0, 8))
        button(row, "Home", self.show_home, PANEL).pack(side="left")

        if not missed:
            tk.Label(self.body, text="Nothing missed — nice work!", bg=BG, fg=GOOD,
                     font=(FONT, 14)).pack(anchor="w")
            return

        tk.Label(self.body, text=f"Cards to review ({len(missed)})", bg=BG, fg=TEXT,
                 font=(FONT, 12, "bold")).pack(anchor="w", pady=(0, 6))
        container = tk.Frame(self.body, bg=BG)
        container.pack(fill="both", expand=True)
        canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
        sb = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        win = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win, width=e.width))
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-e.delta / 120), "units")
                        if canvas.winfo_exists() else None)

        for c in missed:
            f = tk.Frame(inner, bg=PANEL, padx=14, pady=10)
            f.pack(fill="x", pady=4)
            tk.Label(f, text=c["term"], bg=PANEL, fg=TEXT, font=(FONT, 11, "bold"),
                     wraplength=280, justify="left", width=32, anchor="nw").pack(side="left", anchor="n")
            tk.Label(f, text=c["definition"], bg=PANEL, fg=TEXT, font=(FONT, 10),
                     wraplength=560, justify="left", anchor="w").pack(side="left", fill="x", padx=(12, 0))


if __name__ == "__main__":
    app = FlashcardApp(sys.argv[1:])
    app.mainloop()
