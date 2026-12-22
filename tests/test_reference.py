import json
from pathlib import Path
import unittest
import check
import reference

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'curriculum.json').read_text())

class PublicContracts(unittest.TestCase):
    pass

def make_case(lesson, case):
    def test(self):
        failures = check.evaluate(getattr(reference, lesson['function']), [case])
        self.assertEqual(failures, [], '\n'.join(failures))
    return test

for lesson in MANIFEST['lessons']:
    for item in json.loads((ROOT / lesson['cases']).read_text()):
        setattr(PublicContracts, 'test_' + lesson['id'] + '_' + item['name'], make_case(lesson, item))

class CheckerIntegrity(unittest.TestCase):
    def test_wrong_implementation_is_rejected(self):
        first = MANIFEST['lessons'][0]
        cases = json.loads((ROOT / first['cases']).read_text())
        self.assertTrue(check.evaluate(lambda *args: None, [cases[0]]))

    def test_starter_is_a_visible_todo(self):
        for lesson in MANIFEST['lessons']:
            starter = check.load(ROOT / lesson['exercise'])
            first = json.loads((ROOT / lesson['cases']).read_text())[0]
            failures = check.evaluate(getattr(starter, lesson['function']), [first])
            self.assertTrue(failures)
            self.assertIn('TODO', failures[0])

    def test_unexpected_error_is_a_failure(self):
        def broken(*args):
            raise RuntimeError('synthetic implementation failure')
        self.assertTrue(check.evaluate(broken,[{'name':'unexpected','args':[],'expected':0}]))

    def test_error_contract_is_required(self):
        self.assertTrue(check.evaluate(lambda *args:0,[{'name':'must_reject','args':[],'raises':'ValueError'}]))

    def test_recursive_comparison_rejects_bad_shapes(self):
        self.assertFalse(check.same({'x':[1]}, {'x':[1,2]}))
        self.assertFalse(check.same(True, 1))
        self.assertFalse(check.same(float('nan'), 0))
        self.assertFalse(check.same({'extra':1}, {}))

class ContractProperties(unittest.TestCase):
    def test_batch_round_trip(self):
        for count in range(20):
            for size in range(1, 8):
                values = list(range(count))
                groups = reference.batches(values, size)
                self.assertEqual([x for group in groups for x in group], values)
                self.assertTrue(all(0 < len(group) <= size for group in groups))

    def test_split_is_disjoint_complete_and_local(self):
        import random
        random.seed(84)
        state = random.getstate()
        for count in range(2, 30):
            result = reference.split_indices(count, .3, 17)
            self.assertFalse(set(result['train']) & set(result['test']))
            self.assertEqual(sorted(result['train'] + result['test']), list(range(count)))
        self.assertEqual(random.getstate(), state)

    def test_records_are_not_mutated(self):
        record = {'id': ' a ', 'label': 1, 'score': .5, 'private': 'not projected'}
        result = reference.validate_records([record])
        self.assertEqual(record['id'], ' a ')
        self.assertNotIn('private', result[0])
        self.assertIsNot(result[0], record)

    def test_nonfinite_score_rejected(self):
        for value in [float('nan'), float('inf'), -float('inf')]:
            with self.assertRaises(ValueError):
                reference.validate_records([{'id':'a','label':0,'score':value}])
