"""Exercise observable validator failures using real temporary skill packages."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('package_validator', Path(__file__).resolve().parents[1] / 'scripts' / 'validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / 'skills' / 'sample-skill'
        self.skill.mkdir(parents=True)
        self.entry = self.skill / 'SKILL.md'
        self.base = '---\nname: sample-skill\ndescription: Analyze a concrete request.\n---\n\n# Instructions\nRead related input.\n'
        self.entry.write_text(self.base, encoding='utf-8')

    def check_error(self, fragment):
        self.assertTrue(any(fragment in error for error in validator.validate(self.root)))

    def test_valid_independent_package(self):
        (self.skill / 'references').mkdir()
        (self.skill / 'references' / 'guide.md').write_text('Reference', encoding='utf-8')
        self.entry.write_text(self.base + '\nRead [guide](references/guide.md).\n', encoding='utf-8')
        self.assertEqual(validator.validate(self.root), [])

    def test_missing_entry(self):
        self.entry.unlink()
        self.check_error('SKILL.md missing')

    def test_name_mismatch(self):
        self.entry.write_text(self.base.replace('name: sample-skill', 'name: another-skill'), encoding='utf-8')
        self.check_error('name must match')

    def test_empty_description(self):
        self.entry.write_text(self.base.replace('Analyze a concrete request.', '""'), encoding='utf-8')
        self.check_error('description must be')

    def test_duplicate_yaml_key(self):
        self.entry.write_text(self.base.replace('description:', 'name: sample-skill\ndescription:'), encoding='utf-8')
        self.check_error('cannot parse')

    def test_malformed_yaml(self):
        self.entry.write_text(self.base.replace('name: sample-skill', 'name: [unterminated'), encoding='utf-8')
        self.check_error('cannot parse')

    def test_missing_inline_link(self):
        self.entry.write_text(self.base + '[guide](references/missing.md)\n', encoding='utf-8')
        self.check_error('target missing')

    def test_reference_link_and_code_example(self):
        (self.skill / 'guide.md').write_text('guide', encoding='utf-8')
        self.entry.write_text(self.base + '[guide][g]\n[g]: guide.md\n```md\n[example](missing.md)\n```\n', encoding='utf-8')
        self.assertEqual(validator.validate(self.root), [])

    def test_undefined_reference(self):
        self.entry.write_text(self.base + '[guide][absent]\n', encoding='utf-8')
        self.check_error('undefined Markdown')

    def test_malformed_url_is_reported(self):
        self.entry.write_text(self.base + '[bad](https://[)\n', encoding='utf-8')
        self.check_error('malformed Markdown link')

    def test_escaping_link(self):
        self.entry.write_text(self.base + '[escape](../../../outside.md)\n', encoding='utf-8')
        self.check_error('escapes repository')

    def test_cross_package_link(self):
        (self.root / 'shared.md').write_text('shared', encoding='utf-8')
        self.entry.write_text(self.base + '[shared](../../shared.md)\n', encoding='utf-8')
        self.check_error('outside its independent package')

    def test_secret_detection_redacts_content(self):
        value = 'test-only-' + 'x' * 24
        self.entry.write_text(self.base + '\napi_key = "' + value + '"\n', encoding='utf-8')
        errors = validator.validate(self.root)
        self.assertTrue(any('potential credential' in error for error in errors))
        self.assertTrue(all(value not in error for error in errors))

    def test_external_denylist(self):
        marker = 'private-test-' + 'marker'
        self.entry.write_text(self.base + marker, encoding='utf-8')
        self.assertEqual(validator.validate(self.root), [])
        self.assertTrue(any('denylist match' in error for error in validator.validate(self.root, [marker])))

    def test_invalid_encoding(self):
        self.entry.write_bytes(b'\xff\xfe')
        self.check_error('UTF-8')


if __name__ == '__main__':
    unittest.main()
