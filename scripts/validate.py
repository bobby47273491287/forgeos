"""Validate source configuration without installing or changing the host OS."""
import argparse
import ast
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-key', action='store_true')
    args = parser.parse_args()
    recipe = yaml.safe_load((ROOT / 'recipes/recipe.yml').read_text())
    assert recipe['name'] == 'forgeos'
    assert recipe['base-image'] == 'ghcr.io/ublue-os/bazzite'
    assert isinstance(recipe['image-version'], str)
    modules = recipe['modules']
    assert modules[-1]['type'] == 'signing'
    for module in modules:
        if module['type'] == 'files':
            for item in module['files']:
                assert (ROOT / 'files' / item['source']).is_dir()
                assert item['destination'] == '/'
        if module['type'] == 'script':
            for script in module['scripts']:
                assert (ROOT / 'files/scripts' / script).is_file()
        if module['type'] == 'os-release':
            assert 'ID' not in module['properties'], 'Preserve upstream OS compatibility ID'
    for name in ('forgeos', 'forgeos-hub'):
        source = ROOT / 'files/system/usr/bin' / name
        ast.parse(source.read_text(encoding='utf-8'), filename=str(source))
    for source in ROOT.rglob('*.py'):
        ast.parse(source.read_text(encoding='utf-8'), filename=str(source))
    for source in (ROOT / '.github/workflows').glob('*.yml'):
        workflow = yaml.safe_load(source.read_text())
        assert 'jobs' in workflow
        assert 'on' in workflow or True in workflow  # YAML 1.1 interprets on as a boolean.
    for source in (ROOT / 'files').rglob('*'):
        if source.is_file() and '__pycache__' not in source.parts and source.suffix not in ('.png', '.jpg'):
            assert b'\r\n' not in source.read_bytes(), f'Linux payload must use LF: {source}'
    key = ROOT / 'cosign.pub'
    if args.require_key:
        assert key.is_file(), 'Generate cosign.pub and configure SIGNING_SECRET; see docs/BUILD.md'
        assert 'BEGIN PUBLIC KEY' in key.read_text(), 'Invalid public-key PEM'
    print('Source configuration and Python syntax checks passed (not an image build).')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, OSError, yaml.YAMLError) as error:
        print(f'Validation failed: {error}', file=sys.stderr)
        raise SystemExit(1)
