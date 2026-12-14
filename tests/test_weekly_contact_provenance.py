import json
import os
import unittest
from unittest.mock import patch
from api.week import current_week_pharmacy


class WeeklyContactProvenanceTests(unittest.TestCase):
    def test_unverified_contact_keeps_review_flags(self):
        record = {'HABRI': {'phone': '0535000000', 'address': 'Synthetic address', 'contactVerified': False}}
        with patch.dict(os.environ, {'WEEKLY_CONTACTS_JSON': json.dumps(record), 'VERIFIED_PHARMACY_PLACES_JSON': '{}'}):
            item = current_week_pharmacy('HABRI', 1, {})
        self.assertTrue(item['phoneNeedsReview'])
        self.assertTrue(item['addressNeedsReview'])
        self.assertFalse(item['locationVerified'])
        self.assertIn('independent confirmation', item['source'])

    def test_missing_contact_still_flagged(self):
        with patch.dict(os.environ, {'WEEKLY_CONTACTS_JSON': '{}', 'VERIFIED_PHARMACY_PLACES_JSON': '{}'}):
            item = current_week_pharmacy('HABRI', 1, {})
        self.assertTrue(item['phoneNeedsReview'])
        self.assertTrue(item['addressNeedsReview'])
