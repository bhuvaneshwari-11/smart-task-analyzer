from django.test import SimpleTestCase
from .scoring import calculate_priority
from datetime import date

class ScoringTests(SimpleTestCase):
    def test_urgency_and_importance(self):
        t = {'title': 'a', 'due_date': '2025-01-01', 'importance': 10, 'estimated_hours': 2, 'dependencies': []}
        score, explanation = calculate_priority(t, now=date(2024,12,31))
        self.assertTrue(isinstance(score, int))
        self.assertIn('Urgency score', explanation)
