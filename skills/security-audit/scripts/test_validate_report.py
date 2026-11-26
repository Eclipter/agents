import unittest

from validate_report import validate_report


class ReportTest(unittest.TestCase):
    def test_checks_coverage_links_and_evidence_for_unresolved_findings(self):
        unit = {
            'id': 'settings-admin',
            'entry_point': 'settings',
            'boundary': 'administrator',
            'control': 'gateway role check',
            'source_refs': ['routes.py:10'],
            'status': 'blocked',
            'notes': 'Effective gateway policy unavailable.',
        }
        ledger = {
            'target': '/workspace/service',
            'source_ref': None,
            'scope': 'Settings routes',
            'profile': 'standard',
            'units': [unit],
        }
        finding = {
            'id': 'settings-gateway-policy',
            'coverage_ids': [unit['id']],
            'source_refs': unit['source_refs'],
            'status': 'needs_validation',
            'claim': 'The handler relies on the gateway for its role check.',
            'verification': 'The checked-in route delegates the check to the gateway.',
            'missing_evidence': 'Effective gateway policy.',
        }

        validate_report(ledger, [finding])
        with self.assertRaisesRegex(ValueError, 'unknown coverage ID'):
            validate_report(ledger, [dict(finding, coverage_ids=['missing'])])
        with self.assertRaisesRegex(ValueError, 'only confirmed findings can carry severity'):
            validate_report(ledger, [dict(finding, severity='high')])


if __name__ == '__main__':
    unittest.main()
