import argparse
import json
import re
from pathlib import Path


def require(condition, location, message):
    if not condition:
        raise ValueError(f'{location}: {message}')


def nonempty_text(value):
    return isinstance(value, str) and bool(value.strip())


def require_text_fields(record, location, fields):
    for field in fields:
        require(nonempty_text(record.get(field)), location, f'{field} must be nonempty text')


def unique_records(records, location, fields):
    require(isinstance(records, list), location, 'expected a list')
    seen = set()
    for index, record in enumerate(records):
        item_location = f'{location}[{index}]'
        require(isinstance(record, dict), item_location, 'expected an object')
        require_text_fields(record, item_location, ('id', *fields))
        record_id = record['id']
        require(record_id not in seen, item_location, f'duplicate ID {record_id!r}')
        seen.add(record_id)
        yield record, item_location


def require_source_refs(record, location, evidence_required):
    refs = record.get('source_refs')
    require(isinstance(refs, list), location, 'source_refs must be a list')
    require(not evidence_required or refs, location, 'source evidence is required')
    for ref in refs:
        require(isinstance(ref, str) and re.fullmatch(r'.+:[1-9][0-9]*', ref),
                location, 'source references must use path:line')


def validate_report(ledger, findings):
    require(isinstance(ledger, dict), 'ledger', 'expected an object')
    require_text_fields(ledger, 'ledger', ('target', 'scope', 'profile'))
    require('source_ref' in ledger and (ledger['source_ref'] is None or
            nonempty_text(ledger['source_ref'])), 'ledger', 'expected a source_ref or null')
    require(ledger['profile'] in ('quick', 'standard', 'deep'), 'ledger', 'unknown profile')

    unit_statuses = {}
    for unit, location in unique_records(
        ledger.get('units'), 'ledger.units', ('entry_point', 'boundary', 'control', 'status', 'notes')
    ):
        status = unit['status']
        require(status in ('reviewed', 'blocked', 'deferred', 'out_of_scope'),
                location, f'unknown coverage status {status!r}')
        require_source_refs(unit, location, evidence_required=status == 'reviewed')
        unit_statuses[unit['id']] = status

    for finding, location in unique_records(findings, 'findings', ('status', 'claim', 'verification')):
        require_source_refs(finding, location, evidence_required=True)
        coverage_ids = finding.get('coverage_ids')
        require(isinstance(coverage_ids, list) and coverage_ids, location, 'coverage_ids must be a nonempty list')
        for unit_id in coverage_ids:
            require(isinstance(unit_id, str) and unit_id in unit_statuses,
                    location, f'unknown coverage ID {unit_id!r}')
            require(unit_statuses[unit_id] != 'out_of_scope', location, f'coverage unit {unit_id!r} is out of scope')
        require(len(set(coverage_ids)) == len(coverage_ids), location, 'duplicate coverage IDs')

        status = finding['status']
        require(status in ('confirmed', 'needs_validation', 'rejected'), location, f'unknown verdict {status!r}')
        if status == 'confirmed':
            require(finding.get('severity') in ('critical', 'high', 'medium', 'low'), location, 'expected a severity')
            require_text_fields(finding, location, ('fix',))
        else:
            require('severity' not in finding, location, 'only confirmed findings can carry severity')
        if status == 'needs_validation':
            require_text_fields(finding, location, ('missing_evidence',))


def main():
    parser = argparse.ArgumentParser(description='Validate the coverage ledger and findings for a source audit.')
    parser.add_argument('report_directory', type=Path)
    report_dir = parser.parse_args().report_directory
    try:
        ledger = json.loads((report_dir / 'coverage-ledger.json').read_text(encoding='utf-8'))
        findings = json.loads((report_dir / 'findings.json').read_text(encoding='utf-8'))
        validate_report(ledger, findings)
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f'{error}\n')
    print('Coverage ledger and findings are valid.')


if __name__ == '__main__':
    main()
