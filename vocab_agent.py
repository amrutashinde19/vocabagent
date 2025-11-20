# agents/vocab_agent.py

import requests
from deep_translator import GoogleTranslator
import random
from nltk.corpus import wordnet
import nltk

# Make sure WordNet data is downloaded
nltk.download('wordnet')
nltk.download('omw-1.4')

class VocabularyAgent:
    def __init__(self):
        self.translator = GoogleTranslator(source='en', target='mr')

    def get_synonyms_antonyms(self, word):
        synonyms = set()
        antonyms = set()

        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonyms.add(lemma.name())
                if lemma.antonyms():
                    antonyms.update(a.name() for a in lemma.antonyms())

        return list(synonyms)[:10], list(antonyms)[:10]

    def get_word_info(self, word):
        try:
            # ----------------- English meaning -----------------
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
            response = requests.get(url)
            data = response.json()

            if isinstance(data, list):
                meaning = data[0]['meanings'][0]['definitions'][0].get('definition', 'Not found')
                example = data[0]['meanings'][0]['definitions'][0].get('example', '')
            else:
                meaning = "Not found"
                example = ""

            # ----------------- Marathi translation -----------------
            try:
                marathi = self.translator.translate(meaning)
            except:
                marathi = ''

            # ----------------- Synonyms & Antonyms using WordNet -----------------
            synonyms, antonyms = self.get_synonyms_antonyms(word)

            return {
                "meaning": meaning,
                "marathi": marathi,
                "synonyms": synonyms or ["No synonyms found"],
                "antonyms": antonyms or ["No antonyms found"],
                "example": example or "No example available"
            }

        except Exception as e:
            return {
                "meaning": f"Error: {str(e)}",
                "marathi": "",
                "synonyms": [],
                "antonyms": [],
                "example": ""
            }

    def daily_words(self, count=3):
        sample_words = ["happy", "learn", "success", "friendship", "knowledge"]
        return [self.get_word_info(w) for w in random.sample(sample_words, count)]
