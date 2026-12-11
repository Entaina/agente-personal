"""Integrity checks for the Markdown package; not an app integration test."""
from pathlib import Path
import hashlib
import json
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "AIOS/skills"
BASELINE = json.loads((ROOT / "tests/baseline-2.0.0.json").read_text())


def frontmatter(path):
    text = path.read_text()
    assert text.startswith("---\n"), f"Missing frontmatter: {path}"
    return yaml.safe_load(text.split("---", 2)[1])


class PackageIntegrity(unittest.TestCase):
    def test_startup_files_are_identical(self):
        agents = (ROOT / "AGENTS.md").read_bytes()
        self.assertTrue(agents.strip())
        self.assertEqual(agents, (ROOT / "CLAUDE.md").read_bytes())

    def test_skill_metadata(self):
        paths = list(SKILLS.glob("*/SKILL.md"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(skill=path.parent.name):
                data = frontmatter(path)
                self.assertEqual(data["name"], path.parent.name)
                self.assertRegex(data["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(data["name"]), 64)
                self.assertIsInstance(data["description"], str)
                self.assertTrue(data["description"].strip())
                self.assertLessEqual(len(data["description"]), 1024)
                self.assertIsInstance(data.get("metadata", {}), dict)

    def test_system_skills_resolve(self):
        for path in (ROOT / "AIOS/systems").glob("*.md"):
            for name in frontmatter(path).get("skills", "").split(","):
                name = name.strip()
                if name:
                    with self.subTest(system=path.name, skill=name):
                        self.assertTrue((SKILLS / name / "SKILL.md").is_file())

    def test_skill_map_covers_canonical_skills(self):
        content = (ROOT / "AIOS/mapa-skills.md").read_text()
        for path in SKILLS.glob("*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                self.assertIn(path.parent.name, content)

    def test_explicit_aios_file_references_resolve(self):
        paths = list((ROOT / "AIOS").rglob("*.md"))
        paths += [ROOT / name for name in ("AGENTS.md", "CLAUDE.md", "ME.md", "INSTALL.md")]
        count = 0
        for path in paths:
            for reference in re.findall(r"`(AIOS/[^`\n]+\.md)`", path.read_text()):
                if any(marker in reference for marker in ("{", "<", "*", "…")):
                    continue  # Template paths are intentionally not concrete files.
                count += 1
                with self.subTest(file=path.relative_to(ROOT), target=reference):
                    self.assertTrue((ROOT / reference).is_file(), reference)
        self.assertGreater(count, 0)

    def test_version_has_changelog_and_migration(self):
        version = re.search(r"`(\d+\.\d+\.\d+)`", (ROOT / "AIOS/VERSION.md").read_text())[1]
        changelog = (ROOT / "CHANGELOG.md").read_text()
        self.assertEqual(version, re.search(r"^## \[([^]]+)\]", changelog, re.M)[1])
        self.assertTrue((ROOT / "migrations" / f"{version}.md").is_file())

    def test_migration_originals_are_pristine(self):
        directory = ROOT / "migrations/2.1.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(BASELINE["originals"]))
        for relative, digest in BASELINE["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_code_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.1.0.json").read_text())
        directory = ROOT / "migrations/2.2.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_quick_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.2.0.json").read_text())
        directory = ROOT / "migrations/2.3.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_windows_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.3.0.json").read_text())
        directory = ROOT / "migrations/2.3.1/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_quick_timezone_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.3.1.json").read_text())
        directory = ROOT / "migrations/2.3.2/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_pokm_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.3.2.json").read_text())
        directory = ROOT / "migrations/2.4.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_rename_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.4.0.json").read_text())
        directory = ROOT / "migrations/2.4.1/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_cowork_review_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.4.1.json").read_text())
        directory = ROOT / "migrations/2.5.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_discarded_proposals_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.5.2.json").read_text())
        directory = ROOT / "migrations/2.6.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_cloud_work_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.6.0.json").read_text())
        directory = ROOT / "migrations/2.7.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_cloud_close_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.7.0.json").read_text())
        directory = ROOT / "migrations/2.7.1/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_adoption_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.7.1.json").read_text())
        directory = ROOT / "migrations/2.8.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_copilot_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.8.0.json").read_text())
        directory = ROOT / "migrations/2.9.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_copilot_instructions_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.9.0.json").read_text())
        directory = ROOT / "migrations/2.9.1/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_copilot_guide_keeps_memory_out_of_project_context(self):
        guide = (ROOT / "AIOS/microsoft-copilot.md").read_text()
        for expected in ("Contexto del proyecto", "Misma conversación", "Permitir siempre cargar archivos nuevos", "Para Pendientes", "episodic/sesiones/AAAA-MM-DD.md", "ZIP"):
            with self.subTest(expected=expected):
                self.assertIn(expected, guide)
        self.assertIn("AIOS/microsoft-copilot.md", (ROOT / "AIOS/mapa-contenido.md").read_text())
        self.assertIn("AIOS/microsoft-copilot.md", (ROOT / "AIOS/entornos-locales.md").read_text())

    def test_adoption_default_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.9.1.json").read_text())
        directory = ROOT / "migrations/2.9.2/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_adoption_skill_is_on_by_default(self):
        skill = (SKILLS / "nivel-adopcion/SKILL.md").read_text()
        system = (ROOT / "AIOS/systems/learning-system.md").read_text()
        self.assertIn("activo: no", system)
        self.assertIn("activado de serie", skill.lower())
        self.assertIn("desactiva el seguimiento de adopción", skill)
        self.assertIn("avisado: sí", skill)
        self.assertIn("Microsoft 365 Copilot", skill)
        self.assertIn("No crees `episodic/adopcion/` en la migración", (ROOT / "migrations/2.9.2.md").read_text())
        self.assertIn("No crees `episodic/adopcion/`", (ROOT / "migrations/2.8.0.md").read_text())
        self.assertFalse((ROOT / "episodic/adopcion").exists())
        for reference in ("references/rubrica.md", "references/formatos.md"):
            with self.subTest(reference=reference):
                self.assertIn(reference, skill)
                self.assertTrue((SKILLS / "nivel-adopcion" / reference).is_file())

    def test_claude_cloud_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.9.2.json").read_text())
        directory = ROOT / "migrations/2.10.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_cowork_task_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.10.0.json").read_text())
        directory = ROOT / "migrations/2.10.1/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_reorganize_migration_originals_are_pristine(self):
        baseline = json.loads((ROOT / "tests/baseline-2.10.1.json").read_text())
        directory = ROOT / "migrations/2.11.0/originals"
        actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
        self.assertEqual(actual, set(baseline["originals"]))
        for relative, digest in baseline["originals"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((directory / relative).read_bytes()).hexdigest(), digest)

    def test_projects_and_areas_can_be_reorganized(self):
        manager = (ROOT / "AIOS/skills/project-manager/SKILL.md").read_text()
        for expected in ("**Reorganizar la cartera**", "## Archivo o carpeta", "**Subáreas.**", "README.md", "propuestas-descartadas.md"):
            with self.subTest(expected=expected):
                self.assertIn(expected, manager)
        self.assertIn("**Reajuste de la estructura**", (ROOT / "AIOS/skills/project-learner/SKILL.md").read_text())
        self.assertIn("dos formas válidas", (ROOT / "AIOS/skills/project-janitor/SKILL.md").read_text())
        self.assertIn("area: {área madre", (ROOT / "AIOS/Templates/area-template.md").read_text())

    def test_cowork_coach_creates_the_review(self):
        guide = (ROOT / "AIOS/claude-nube.md").read_text()
        self.assertIn("**Cowork: créala tú**", guide)
        self.assertIn("**Claude Code en la nube: no la crees tú**", guide)
        self.assertIn("Configurar manualmente", guide)
        self.assertIn("créala tú desde esta conversación del Proyecto", (ROOT / "INSTALL.md").read_text())

    def test_claude_cloud_guide_is_wired(self):
        guide = (ROOT / "AIOS/claude-nube.md").read_text()
        for expected in ("Claude Docs", "birthName", "bloque de código `yaml`", "episodic/sesiones/AAAA-MM-DD.md", "list_events", "Coach · ", "Configurar manualmente", "Automático", "episodic/adopcion/", "da el enlace al usuario en cuanto exista"):
            with self.subTest(expected=expected):
                self.assertIn(expected, guide)
        for relative in ("AIOS/mapa-contenido.md", "AIOS/entornos-locales.md", "INSTALL.md", "UPDATE.md", "README.md"):
            with self.subTest(file=relative):
                self.assertIn("claude-nube.md" if relative != "INSTALL.md" else "AIOS/claude-nube.md", (ROOT / relative).read_text())
        self.assertIn("2.10.0 va después de 2.9.2", (ROOT / "UPDATE.md").read_text())

    def test_cloud_reviews_let_adoption_write(self):
        for relative in ("AIOS/chatgpt-work-web.md", "AIOS/claude-nube.md"):
            with self.subTest(file=relative):
                self.assertIn("si el seguimiento de adopción está activo", (ROOT / relative).read_text())

    def test_test_names_are_unique(self):
        names = re.findall(r"^    def (test_\w+)", (ROOT / "tests/test_package.py").read_text(), re.M)
        self.assertEqual(len(names), len(set(names)))

    def test_previous_migrations_remain_unchanged(self):
        for relative, digest in BASELINE["historical_migrations"].items():
            with self.subTest(file=relative):
                self.assertEqual(hashlib.sha256((ROOT / relative).read_bytes()).hexdigest(), digest)


if __name__ == "__main__":
    unittest.main()
