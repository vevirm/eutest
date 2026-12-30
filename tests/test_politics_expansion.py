import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from eu_monitor.config import load_config
from eu_monitor.feeds import FeedItem
from eu_monitor.pipeline import _feed_candidate
from eu_monitor.util import read_json


ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2026, 12, 30, 9, 52, 17, tzinfo=timezone.utc)
ORIGINAL_IDS = {
    'security_nis2', 'security_cyber_resilience', 'security_hybrid_threats', 'security_defence',
    'money_eu_budget', 'money_recovery_and_ukraine', 'money_ecb_and_eurostat', 'research_horizon',
    'research_era_and_open_science', 'research_foresight', 'research_careers', 'industry_policy',
    'industry_eurostat', 'digital_laws', 'energy_climate', 'enlargement',
}
NEW_IDS = {
    'democracy_rule_of_law', 'migration_asylum', 'jobs_social_rights', 'public_health',
    'agriculture_food_fisheries', 'regions_cohesion', 'trade_economic_security',
    'foreign_policy_sanctions', 'justice_home_affairs', 'tax_competition',
    'transport_infrastructure', 'environment_circular_economy', 'education_youth',
    'institutions_citizens', 'consumer_rights', 'data_protection_rights', 'media_culture',
    'civil_protection_preparedness',
}


def candidate(query, title, summary):
    item = FeedItem(
        item_id='fixture-' + query['id'],
        title=title,
        url='https://commission.europa.eu/fixture',
        summary=summary,
        published_raw='2026-12-30T09:52:17Z',
        published=NOW,
        fields={'title': title, 'summary': summary},
    )
    return _feed_candidate(
        item,
        {'id': 'commission_presscorner', 'publisher': 'European Commission'},
        query,
        run_id='fixture-run',
        retrieved_at='2026-12-30T09:52:17Z',
        mode='offline_fixture',
        now=NOW,
    )


class PoliticsExpansionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = load_config(ROOT / 'config')
        cls.queries = {query['id']: query for query in cls.config['queries']}
        cls.fixture = read_json(ROOT / 'tests' / 'fixtures' / 'politics_precision.json')

    def test_original_queries_are_preserved_and_new_queries_are_feed_only(self):
        self.assertEqual(set(self.queries), ORIGINAL_IDS | NEW_IDS)
        self.assertEqual(len(self.queries), 34)
        for qid in NEW_IDS:
            query = self.queries[qid]
            self.assertEqual(query['channels'], ['feed'], qid)
            self.assertNotIn('openalex', query, qid)
            self.assertTrue(query['required_groups'], qid)
            self.assertTrue(query['references'], qid)
            for reference in query['references']:
                self.assertTrue(reference['url'].startswith('https://'), qid)
                self.assertTrue(reference['validation'].startswith((
                    'Full official page inspected',
                    'Official search result and snippet inspected',
                )), qid)
                self.assertIn('live-feed recall and precision validation pending', reference['validation'], qid)

    def phrases(self, query_id):
        return {
            phrase.casefold()
            for group in self.queries[query_id]['required_groups']
            for phrase in group
        }

    def test_audited_phrase_corrections_and_official_variants(self):
        present = {
            'democracy_rule_of_law': ['european democratic shield'],
            'migration_asylum': ['mandatory but flexible solidarity mechanism', 'security at external borders'],
            'public_health': ['joint clinical assessments'],
            'trade_economic_security': ['european economic security strategy', 'foreign investment screening regulation'],
            'foreign_policy_sanctions': ['eu-ukraine defence industrial partnership'],
            'tax_competition': ['european union customs authority'],
            'environment_circular_economy': ['nature restoration regulation', 'circular economy action plan'],
            'institutions_citizens': ['european ombudsman', 'plenary sitting'],
            'consumer_rights': ['empowering consumers for the green transition'],
            'media_culture': ['creative europe media programme'],
        }
        for qid, expected in present.items():
            self.assertTrue(set(expected) <= self.phrases(qid), qid)
        removed = {
            'migration_asylum': ['solidarity mechanism', 'external borders'],
            'foreign_policy_sanctions': ['eu-ukraine security and defence partnership'],
            'environment_circular_economy': ['circular economy package'],
            'institutions_citizens': ['european parliament plenary', 'eu ombudsman'],
            'consumer_rights': ['empowering consumers in the green transition'],
            'media_culture': ['media programme'],
        }
        for qid, unexpected in removed.items():
            self.assertFalse(set(unexpected) & self.phrases(qid), qid)

    def test_each_new_query_accepts_its_first_exact_phrase_in_one_sentence(self):
        for qid in sorted(NEW_IDS):
            query = self.queries[qid]
            phrase = query['required_groups'][0][0]
            outcome, record, _ = candidate(query, phrase, f'The offline fixture names {phrase} in one sentence.')
            self.assertEqual(outcome, 'main', qid)
            self.assertEqual(record['status'], 'source_bound', qid)
            self.assertTrue(record['evidence']['quotes'], qid)
            self.assertTrue(all(quote['source_substring_verified'] for quote in record['evidence']['quotes']), qid)

    def test_false_positive_fixtures_do_not_match(self):
        for case in self.fixture['negative_cases']:
            outcome, record, _ = candidate(self.queries[case['query_id']], case['title'], case['summary'])
            self.assertEqual(outcome, case['expected'], case['reason'])
            self.assertIsNone(record, case['reason'])

    def test_settings_and_source_register_are_unchanged_by_query_expansion(self):
        settings = self.config['settings']
        self.assertEqual(settings['workflow_timeout_minutes'], 25)
        self.assertEqual(settings['run_budget_minutes'], 20)
        self.assertEqual(settings['lookback_days'], 183)
        self.assertEqual(len(self.config['sources']), 14)
        self.assertEqual(sum(bool(source.get('enabled')) for source in self.config['sources']), 9)
        self.assertEqual(settings['openalex']['per_page'], 100)
        self.assertEqual(settings['openalex']['max_pages'], 20)


if __name__ == '__main__':
    unittest.main()
