#!/usr/bin/env python3
"""Summarize failed/error test results from chord-test-all JSON output."""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

INPUT = Path('/home/calum/dev/chorais/test-all-output.json')


def walk(obj):
    if isinstance(obj, dict):
        yield obj
        for value in obj.values():
            yield from walk(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from walk(value)


def first_value(record, names):
    for name in names:
        for key, value in record.items():
            if key.lower() == name:
                if isinstance(value, (str, int, float)):
                    return str(value)
    return ''


def text_for(record):
    parts = []
    for key, value in record.items():
        if key.lower() in {'stdout', 'stderr', 'error', 'errors', 'message', 'traceback', 'failure', 'reason', 'details', 'output'}:
            if isinstance(value, str):
                parts.append(value)
            elif isinstance(value, list):
                parts.extend(str(x) for x in value)
            elif isinstance(value, dict):
                parts.append(json.dumps(value, ensure_ascii=False))
    return '\n'.join(x for x in parts if x).strip()


def classify(message):
    checks = [
        ('ImportError', r'\b(?:ImportError|ModuleNotFoundError)\b'),
        ('AttributeError', r'\bAttributeError\b'),
        ('AssertionError', r'\bAssertionError\b|\bassert(?:ion)?\b'),
        ('TypeError', r'\bTypeError\b'),
        ('NameError', r'\bNameError\b'),
        ('KeyError', r'\bKeyError\b'),
        ('IndexError', r'\bIndexError\b'),
        ('FileNotFoundError', r'\bFileNotFoundError\b'),
        ('ValueError', r'\bValueError\b'),
        ('RuntimeError', r'\bRuntimeError\b'),
        ('SyntaxError', r'\bSyntaxError\b'),
        ('PermissionError', r'\bPermissionError\b'),
        ('TimeoutError', r'\bTimeoutError\b|\btimeout\b'),
    ]
    for label, pattern in checks:
        if re.search(pattern, message, re.I):
            return label
    return 'Other'


def example(message):
    lines = [re.sub(r'\s+', ' ', line).strip() for line in message.splitlines() if line.strip()]
    # Prefer the most diagnostic line, while retaining useful output for non-traceback failures.
    for line in reversed(lines):
        if re.search(r'(Error|Exception|assert|failed|expected|actual|cannot|could not)', line, re.I):
            return line[:500]
    return (lines[-1] if lines else '(no stdout/stderr message)')[:500]


def main():
    data = json.loads(INPUT.read_text())
    records = []
    seen = set()
    status_names = {'status', 'result', 'outcome', 'state'}
    file_names = {'file', 'test_file', 'testfile', 'path', 'filename', 'test_path', 'testpath'}
    for record in walk(data):
        status = ''
        for key, value in record.items():
            if key.lower() in status_names and isinstance(value, str):
                candidate = value.lower()
                if candidate in {'failed', 'failure', 'error'}:
                    status = 'error' if candidate == 'error' else 'failed'
                    break
        if not status:
            continue
        # Ignore timeout records explicitly, even if their details contain another status.
        raw = json.dumps(record, ensure_ascii=False).lower()
        if 'timeout' in raw and not re.search(r'\b(?:failed|failure|error)\b', raw):
            continue
        file_name = next((str(v) for k, v in record.items() if k.lower() in file_names and isinstance(v, (str, int))), '(unknown test file)')
        msg = text_for(record)
        key = (status, file_name, msg)
        if key not in seen:
            seen.add(key)
            records.append((status, file_name, msg))

    by_type = defaultdict(list)
    by_file = defaultdict(list)
    patterns = Counter()
    for status, file_name, msg in records:
        category = classify(msg)
        ex = example(msg)
        by_type[category].append((file_name, status, ex))
        by_file[file_name].append((category, status, ex))
        patterns[(category, ex)] += 1

    print(f'Analyzed: {INPUT}')
    print(f'Total failures and errors: {len(records)}')
    print(f'  Failed: {sum(s == "failed" for s, _, _ in records)}')
    print(f'  Error:  {sum(s == "error" for s, _, _ in records)}')
    print('\nBREAKDOWN BY ERROR TYPE')
    for category, items in sorted(by_type.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f'  {category}: {len(items)}')

    print('\nAFFECTED TEST FILES GROUPED BY ERROR CATEGORY')
    for category, items in sorted(by_type.items(), key=lambda x: (-len(x[1]), x[0])):
        grouped = defaultdict(list)
        for file_name, status, ex in items:
            grouped[file_name].append(status)
        print(f'\n[{category}] ({len(items)} result(s), {len(grouped)} file(s))')
        for file_name in sorted(grouped):
            counts = Counter(grouped[file_name])
            suffix = ', '.join(f'{n} {s}' for s, n in sorted(counts.items()))
            print(f'  {file_name} ({suffix})')

    print('\nFAILURES GROUPED BY TEST FILE')
    for file_name in sorted(by_file):
        print(f'\n{file_name}: {len(by_file[file_name])}')
        for category, status, ex in by_file[file_name]:
            print(f'  [{status}/{category}] {ex}')

    print('\nTOP 10 MOST COMMON ERROR PATTERNS')
    if not patterns:
        print('  No failures/errors found.')
    for (category, ex), count in patterns.most_common(10):
        print(f'  {count}x [{category}] {ex}')


if __name__ == '__main__':
    main()
