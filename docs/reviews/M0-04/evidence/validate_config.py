"""Validate the M0-04 review example, not an application runtime config."""
from pathlib import Path
import json
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

def validate_config(value, schema=None):
    if schema is None:
        schema = json.loads((ROOT / 'config/single_school.schema.json').read_text('utf-8'))
    Draft202012Validator.check_schema(schema)
    errors = list(Draft202012Validator(schema).iter_errors(value))
    if errors:
        raise ValueError('; '.join(f'{"/".join(map(str,e.absolute_path))}: {e.message}' for e in errors))
    if value['limits']['page_default'] > value['limits']['page_max']:
        raise ValueError('page_default exceeds page_max')
    t = value['transport']
    if not (t['connect_timeout_seconds'] < t['read_timeout_seconds'] <= t['total_deadline_seconds']):
        raise ValueError('connect/read/total timeout ordering is invalid')
    if t['server_deadline_seconds'] >= t['total_deadline_seconds']:
        raise ValueError('server deadline must be below the client total budget')
    s = value['security']
    if s['access_token_ttl_seconds'] >= s['refresh_absolute_ttl_seconds']:
        raise ValueError('access lifetime must be below refresh absolute lifetime')
    return True

if __name__ == '__main__':
    import sys
    value = json.loads(Path(sys.argv[1]).read_text('utf-8'))
    validate_config(value)
    print('M0-04 review configuration valid; deployment is not authorized')
