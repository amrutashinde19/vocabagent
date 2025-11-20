import random
import uuid
from agents.vocab_agent import VocabularyAgent

class QuizAgent:
    def __init__(self):
        self.vocab_agent = VocabularyAgent()  # use VocabularyAgent to get word info
        self.words_list = ["happy", "learn", "success", "friendship", "knowledge", "clever", "awesome", "bright", "curious", "brave"]

    def create_quiz(self, count=5):
        quiz_out = []
        sample_words = random.sample(self.words_list, count)

        for w in sample_words:
            word_info = self.vocab_agent.get_word_info(w)
            correct_answer = word_info.get("meaning", "Meaning not found")

            # create 3 wrong options using synonyms if available, else random text
            distractors = word_info.get("synonyms", [])[:3]
            while len(distractors) < 3:
                distractors.append("A random phrase")

            options = [correct_answer] + distractors[:3]
            random.shuffle(options)

            qid = str(uuid.uuid4())[:8]
            quiz_out.append({
                "id": qid,
                "question": f"What is the meaning of '{w}'?",
                "options": options,
                "correct": correct_answer
            })
        return quiz_out
