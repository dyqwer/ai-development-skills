"""Read-only package checks; see docs/validation.md for scope and limits."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit('Missing PyYAML. Install requirements-dev.txt with your Python interpreter.')


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        try:
            duplicate = key in result
        except TypeError:
            raise yaml.YAMLError('non-scalar YAML key')
        if duplicate:
            raise yaml.YAMLError('duplicate YAML key')
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
FIELDS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
TEXT_SUFFIXES = {'.md', '.py', '.yaml', '.yml', '.json', '.txt', '.mdc'}
IGNORED = {'.git', '.venv', 'venv', '__pycache__', '.pytest_cache'}
SECRET_RULES = [
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    re.compile(r'(?im)^\s*(?:api[_-]?key|access[_-]?token|password|secret)\s*[:=]\s*[\'\"][A-Za-z0-9_+/.=-]{16,}[\'\"]'),
    re.compile(r'https?://(?:localhost|127\.0\.0\.1|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)(?=[:/\s]|$)', re.I),
]


def inside(path, root):
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def prose(text):
    """Remove fenced and inline code before interpreting Markdown links."""
    result, marker, length = [], None, 0
    for line in text.splitlines():
        fence = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
        if fence:
            run, rest = fence.groups()
            if marker is None:
                marker, length = run[0], len(run)
            elif run[0] == marker and len(run) >= length and not rest.strip():
                marker = None
            result.append('')
        elif marker is None:
            result.append(re.sub(r'(`+).*?\1', '', line))
    return '\n'.join(result)


def markdown_targets(text):
    clean = prose(text)
    definitions = {}
    normalize = lambda label: ' '.join(label.lower().split())
    for label, destination in re.findall(r'^\s{0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+)', clean, re.M):
        definitions[normalize(label)] = destination.strip('<>')
    for destination in re.findall(r'!?\[[^\]\n]*\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+[\'\"][^\n]*?[\'\"])?\s*\)', clean):
        yield destination.strip('<>')
    for label, reference in re.findall(r'!?\[([^\]\n]+)\]\[([^\]\n]*)\]', clean):
        key = normalize(reference or label)
        yield definitions.get(key, '\x00undefined-reference')
    # Defined shortcut references; ordinary bracketed prose is not a link.
    for label in re.findall(r'(?<!!)\[([^\]\n]+)\](?![(:\[])', clean):
        if normalize(label) in definitions:
            yield definitions[normalize(label)]


def validate(root, forbidden=()):
    root = Path(root).resolve()
    errors = []
    def fail(path, message):
        errors.append('{}: {}'.format(path.relative_to(root).as_posix(), message))
    skills = root / 'skills'
    if not skills.is_dir():
        return ['skills: directory missing']
    packages = sorted(p for p in skills.iterdir() if p.is_dir())
    if not packages:
        errors.append('skills: no skill packages')
    for package in packages:
        entry = package / 'SKILL.md'
        if package.is_symlink() or not inside(package.resolve(), root):
            fail(package, 'skill must be a local directory, not a symlink')
            continue
        if not entry.is_file():
            fail(package, 'SKILL.md missing')
            continue
        try:
            text = entry.read_text(encoding='utf-8')
            match = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
            if not match:
                fail(entry, 'YAML frontmatter delimiters missing')
                continue
            data = yaml.load(match.group(1), Loader=UniqueLoader)
            if not isinstance(data, dict):
                fail(entry, 'frontmatter must be a mapping')
                continue
            if set(data) - FIELDS:
                fail(entry, 'unsupported frontmatter fields')
            name = data.get('name')
            if not isinstance(name, str) or not NAME.fullmatch(name) or len(name) > 64 or name != package.name:
                fail(entry, 'name must match directory and Agent Skills naming rules')
            for field, limit in [('description', 1024), ('compatibility', 500)]:
                value = data.get(field)
                if (field == 'description' or field in data) and (not isinstance(value, str) or not value.strip() or len(value) > limit):
                    fail(entry, '{} must be a nonempty string, max {} characters'.format(field, limit))
            for field in ('license', 'allowed-tools'):
                if field in data and (not isinstance(data[field], str) or not data[field].strip()):
                    fail(entry, '{} must be a nonempty string'.format(field))
            metadata = data.get('metadata', {})
            if not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items()):
                fail(entry, 'metadata must map strings to strings')
            if not text[match.end():].strip():
                fail(entry, 'instruction body is empty')
            if len(text.splitlines()) > 500:
                fail(entry, 'entrypoint exceeds repository limit of 500 lines')
        except (OSError, UnicodeError, yaml.YAMLError) as exc:
            fail(entry, 'cannot parse UTF-8 YAML ({})'.format(type(exc).__name__))
    for path in sorted(root.rglob('*')):
        if any(part in IGNORED for part in path.relative_to(root).parts):
            continue
        if path.is_symlink():
            fail(path, 'symlinks are not supported in distributable source')
            continue
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError):
            fail(path, 'cannot read UTF-8 text')
            continue
        if '\ufffd' in text:
            fail(path, 'replacement character found; check encoding')
        if any(rule.search(text) for rule in SECRET_RULES):
            fail(path, 'potential credential or private endpoint; inspect locally (content redacted)')
        if any(literal.casefold() in text.casefold() for literal in forbidden):
            fail(path, 'external denylist match (content redacted)')
        if path.suffix.lower() != '.md':
            continue
        if re.search(r'(?im)^\s*\[TODO:[^\n]*\]\s*$', prose(text)):
            fail(path, 'unfinished scaffold placeholder')
        for target in markdown_targets(text):
            if target.startswith('\x00'):
                fail(path, 'undefined Markdown reference link')
                continue
            try:
                parsed = urlsplit(target)
            except ValueError:
                fail(path, 'malformed Markdown link destination')
                continue
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve()
            if not inside(destination, root):
                fail(path, 'local Markdown link escapes repository')
            elif not destination.exists():
                fail(path, 'local Markdown link target missing')
            elif 'skills' in path.relative_to(root).parts:
                package = root / 'skills' / path.relative_to(root).parts[1]
                if not inside(destination, package):
                    fail(path, 'skill link depends on files outside its independent package')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--denylist', type=Path, help='External UTF-8 JSON array of private literals; never committed')
    args = parser.parse_args()
    forbidden = []
    if args.denylist:
        try:
            forbidden = json.loads(args.denylist.read_text(encoding='utf-8'))
            if not isinstance(forbidden, list) or any(not isinstance(v, str) or not v.strip() for v in forbidden):
                raise ValueError('invalid list')
        except (OSError, UnicodeError, ValueError):
            parser.error('denylist must be a readable JSON array of nonempty strings')
    errors = validate(args.root, forbidden)
    for error in errors:
        print(error)
    print('{}: {} issue(s)'.format('FAIL' if errors else 'PASS', len(errors)))
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
