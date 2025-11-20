import os, json
try:
    from openai import OpenAI
except Exception:
    OpenAI = None

class LLMTask:
    def __init__(self):
        self.api_key = os.getenv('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')
        if OpenAI and self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
            except Exception:
                self.client = None
        else:
            self.client = None

    def _sample_word(self, word):
        return {
            "word": word,
            "meaning_en": f"Sample meaning of '{word}' in simple English.",
            "meaning_mr": f"'{word}' चा मराठीत साधा अर्थ (नमुना).",
            "pronunciation": f"/{word[:3]}-pron/",
            "example_simple": f"This is a simple example using {word}.",
            "example_advanced": f"An advanced example that uses {word} in context.",
            "synonyms": [f"{word}_syn1", f"{word}_syn2"],
            "antonyms": [f"{word}_ant1"]
        }

    def get_vocab_data(self, word):
        if self.client:
            prompt = f"""Generate vocabulary details for: {word}
            Return JSON only with keys:
            word, meaning_en, meaning_mr, pronunciation, example_simple, example_advanced, synonyms, antonyms
            """
            try:
                resp = self.client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role":"user","content":prompt}],
                    max_tokens=400
                )
                text = resp.choices[0].message.content
                return json.loads(text)
            except Exception:
                return self._sample_word(word)
        else:
            return self._sample_word(word)

    def get_daily_words(self, count=3):
        # If no LLM, return a fixed list of sample words
        base = ['serendipity','ephemeral','candid','meticulous','fortitude','lucid','tenacious','vibrant','diligent']
        out = []
        for i in range(min(count, len(base))):
            out.append(self._sample_word(base[i]))
        return out

    def generate_quiz(self, count=5):
        if self.client:
            prompt = f"""Generate a vocabulary quiz of {count} questions.
            Return JSON list where each item has:
            id, question, options, correct
            """
            try:
                resp = self.client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role":"user","content":prompt}],
                    max_tokens=800
                )
                text = resp.choices[0].message.content
                return json.loads(text)
            except Exception:
                return None
        else:
            return None
