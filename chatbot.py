
import string
import difflib
from intents_data import INTENTS, FALLBACK


class UniversityChatbot:
    """Rule-based chatbot supporting new students, current students, and graduates."""

    def __init__(self, memory_limit=5, role=None):
        """Initialize role, memory list, and memory capacity."""
        self.role = None
        self.memory = []
        self.memory_limit = memory_limit
        if role:
            self.set_role(role)

    def set_role(self, role):
        """Update active user role ('new', 'current', 'graduate')."""
        role = role.strip().lower()
        if role not in {"new", "current", "graduate"}:
            raise ValueError("Invalid role. Use: new, current, or graduate.")
        self.role = role
        return f"Role set to [{self.role.upper()}]."

    def clean_tokens(self, text):
        """Lowercase text, strip punctuation, and split into words."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string.")
        return text.lower().translate(str.maketrans("", "", string.punctuation)).split()

    def match_score(self, token, kw):
        """1.0 for exact match, 0.8 for fuzzy match >= 0.8 (spelling tolerance), else 0."""
        if token == kw:
            return 1.0
        if len(token) >= 4 and difflib.SequenceMatcher(None, token, kw).ratio() >= 0.8:
            return 0.8
        return 0.0

    def get_response(self, user_input):
        """Find best intent, update conversation memory, and return formatted reply."""
        if not isinstance(user_input, str) or not user_input.strip():
            return "Please enter a valid question."
        if user_input.strip().isdigit():
            return "Please type a question, not just numbers."

        cmd = user_input.strip().lower()
        if cmd == "history":
            return "\n".join(f"{i+1}. {m['user']} -> {m['intent']}"
                             for i, m in enumerate(self.memory)) or "Empty history."
        if cmd.startswith("role "):
            try:
                return self.set_role(cmd.split(" ", 1)[1])
            except ValueError as e:
                return str(e)
              
        tokens = self.clean_tokens(user_input)
        best_intent, best_key, best_conf = None, None, 0.0

        for name, data in INTENTS.items():
            hits, first_pos = 0.0, None
            for pos, t in enumerate(tokens):
                s = max(self.match_score(t, kw) for kw in data["keywords"])
                if s:
                    hits += s
                    first_pos = pos if first_pos is None else first_pos
            if hits > 0:
                score = hits + (0.5 if data["role"] == self.role else 0.0)
                key = (score, -first_pos)
                if best_key is None or key > best_key:
                    best_key, best_intent = key, name
                    best_conf = min(100.0, round(hits / len(tokens) * 100, 1))

        if not best_intent:
            self._save_memory(user_input, "fallback")
            return f"{FALLBACK} (Confidence: 0.0%)"

        info = INTENTS[best_intent]
        prefix = (f"[For {info['role']} students] "
                  if self.role and info["role"] not in ("all", self.role) else "")
        self._save_memory(user_input, best_intent)
        return f"{prefix}{info['response']} (Confidence: {best_conf}%)"
         
    def _save_memory(self, user_msg, intent):
        """Keep only the last N conversation turns."""
        self.memory.append({"user": user_msg, "intent": intent})
        if len(self.memory) > self.memory_limit:
            self.memory.pop(0)

  
def evaluate_accuracy(bot=None):
    """Run sample queries and print accuracy percentage (Bonus: Accuracy Report)."""
    samples = [
        ("tuition fees", "new", "tuition"), ("documents to apply", "new", "documents"),
        ("register courses", "current", "registration"), ("drop a course", "current", "add_drop"),
        ("calculate gpa", "current", "gpa"), ("lost id card", "current", "lost_id"),
        ("graduation certificate", "graduate", "grad_cert"), ("official transcript", "graduate", "transcript"),
        ("office location", "all", "office"), ("thank you", "all", "thanks"),
    ]
    test_bot = UniversityChatbot()
    correct = 0
    for q, r, expected in samples:
        if r != "all":
            test_bot.set_role(r)
        test_bot.get_response(q)
        if test_bot.memory[-1]["intent"] == expected:
            correct += 1
        else:
            print(f"  MISS: '{q}' -> {test_bot.memory[-1]['intent']} (expected {expected})")
    acc = correct / len(samples) * 100
    print(f"Accuracy Report: {correct}/{len(samples)} ({acc:.1f}%)")
    return acc


def main():
    """Run interactive CLI loop."""
    bot = UniversityChatbot()
    print("Welcome to the FUE University!")
    roles = {"1": "new", "2": "current", "3": "graduate"}
    try:
        while True:
            choice = input("Select status [1] New [2] Current [3] Graduate: ").strip()
            try:
                print(bot.set_role(roles.get(choice, choice)))
                break
            except ValueError as e:
                print(e)

        print("Commands: 'history', 'role <new/current/graduate>', 'eval', 'exit'\n")
        while True:
            msg = input("You: ")
            low = msg.strip().lower()
            if low in {"exit", "quit", "bye", "goodbye"}:
                print("Bot:", bot.get_response("bye"))
                break
            if low == "eval":
                evaluate_accuracy()
                continue
            print("Bot:", bot.get_response(msg), "\n")
    except (KeyboardInterrupt, EOFError):
        print("\nBot: Goodbye!")


if __name__ == "__main__":
    main()
