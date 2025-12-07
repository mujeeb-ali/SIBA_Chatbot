"""Unit tests for core chatbot functions."""
import sys
import os
sys.path.insert(0, 'code')

# Ensure API key for LLM tests
os.environ.setdefault('GEMINI_API_KEY', 'test-key-placeholder')

import unittest
import numpy as np
from chatbot import UniversityChatbot


class TestSimilarityScoring(unittest.TestCase):
    """Test that similarity scores are properly normalized."""
    
    def setUp(self):
        self.bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=False)
    
    def test_scores_in_range(self):
        """All scores should be in [0, 1] range."""
        test_questions = [
            "What is the fee for BS Mathematics?",
            "How can I apply?",
            "Tell me about scholarships",
            "Random unrelated question xyz123",
        ]
        
        for q in test_questions:
            answer, score = self.bot.find_best_match(q)
            self.assertGreaterEqual(score, 0.0, f"Score {score} < 0 for question: {q}")
            self.assertLessEqual(score, 1.0, f"Score {score} > 1 for question: {q}")
    
    def test_exact_match_high_score(self):
        """Exact matches from dataset should have high scores."""
        # Get a question from the dataset
        sample_q = self.bot.df.iloc[0]['question']
        answer, score = self.bot.find_best_match(sample_q)
        self.assertGreater(score, 0.7, f"Exact match score {score} should be > 0.7")
    
    def test_unrelated_low_score(self):
        """Completely unrelated questions should have low scores."""
        unrelated = "zxcvbnm qwertyuiop asdfghjkl"
        answer, score = self.bot.find_best_match(unrelated)
        self.assertLess(score, 0.5, f"Unrelated question score {score} should be < 0.5")


class TestGeneralQuestionDetection(unittest.TestCase):
    """Test general vs university question classification."""
    
    def setUp(self):
        self.bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=False)
    
    def test_university_questions_detected(self):
        """University-specific questions should NOT be flagged as general."""
        university_qs = [
            "What is the fee for BS Mathematics?",
            "Can I apply in December?",
            "Tell me about Sukkur IBA scholarships",
            "Admission requirements for MBA",
        ]
        
        for q in university_qs:
            is_gen = self.bot._is_general_question(q)
            self.assertFalse(is_gen, f"'{q}' should NOT be general")
    
    def test_general_questions_detected(self):
        """General questions should be flagged correctly."""
        general_qs = [
            "How can I improve my study habits?",
            "What is artificial intelligence?",
            "Tell me about climate change",
            "How does photosynthesis work?",
            "Hello! How are you?",
        ]
        
        for q in general_qs:
            is_gen = self.bot._is_general_question(q)
            self.assertTrue(is_gen, f"'{q}' should be general")


class TestDocumentIndex(unittest.TestCase):
    """Test document semantic index integration."""
    
    def setUp(self):
        self.bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=False)
    
    def test_doc_index_loaded(self):
        """Document index should load if files exist."""
        # This may be None if files don't exist (optional feature)
        if self.bot.doc_sentences is not None:
            self.assertIsInstance(self.bot.doc_sentences, list)
            self.assertGreater(len(self.bot.doc_sentences), 0)
    
    def test_doc_query_returns_list(self):
        """Document query should return a list."""
        results = self.bot._query_document_index("hostel facilities")
        self.assertIsInstance(results, list)


class TestPreprocessing(unittest.TestCase):
    """Test text preprocessing."""
    
    def setUp(self):
        self.bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=False)
    
    def test_lowercase(self):
        """Preprocessing should lowercase text."""
        result = self.bot._preprocess("HELLO WORLD")
        self.assertEqual(result, "hello world")
    
    def test_punctuation_removed(self):
        """Punctuation should be removed."""
        result = self.bot._preprocess("Hello, World!")
        self.assertEqual(result, "hello world")
    
    def test_greetings_normalized(self):
        """Greeting variations should be normalized."""
        variations = [
            "assalamualaikum",
            "assalamoalaikum",
            "salamalaikum",
        ]
        for v in variations:
            result = self.bot._preprocess(v)
            self.assertIn("salam", result.lower())


if __name__ == '__main__':
    unittest.main()
