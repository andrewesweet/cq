"""Tests for Claude Code plugin structure and marketplace manifest."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugins" / "cq-bash"
PYTHON_PLUGIN_DIR = ROOT / "plugins" / "cq-python"
CLAUDE_DIR = ROOT / ".claude"


class TestSymlinkIntegrity:
    """Verify .claude/ artifacts are symlinks into the plugin."""

    def test_bash_check_skill_is_symlink(self):
        link = CLAUDE_DIR / "skills" / "bash-check"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_dir(), f"{link} target does not exist"
        assert PLUGIN_DIR in link.resolve().parents or link.resolve().parent == PLUGIN_DIR

    def test_bash_review_skill_is_symlink(self):
        link = CLAUDE_DIR / "skills" / "bash-review"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_dir(), f"{link} target does not exist"
        assert PLUGIN_DIR in link.resolve().parents or link.resolve().parent == PLUGIN_DIR

    def test_post_write_hook_is_symlink(self):
        link = CLAUDE_DIR / "hooks" / "post_write.py"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_file(), f"{link} target does not exist"
        assert PLUGIN_DIR in link.resolve().parents


class TestPluginManifest:
    """Validate plugins/cq-bash/.claude-plugin/plugin.json."""

    def test_plugin_manifest_exists(self):
        manifest = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        assert manifest.is_file()

    def test_plugin_manifest_valid(self):
        manifest = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        data = json.loads(manifest.read_text())
        assert "name" in data
        assert "version" in data
        assert "description" in data


class TestMarketplaceManifest:
    """Validate .claude-plugin/marketplace.json at repo root."""

    def test_marketplace_manifest_exists(self):
        manifest = ROOT / ".claude-plugin" / "marketplace.json"
        assert manifest.is_file()

    def test_marketplace_manifest_valid(self):
        manifest = ROOT / ".claude-plugin" / "marketplace.json"
        data = json.loads(manifest.read_text())
        assert "name" in data
        assert "owner" in data
        assert "plugins" in data
        assert isinstance(data["plugins"], list)
        assert len(data["plugins"]) > 0

    def test_marketplace_plugin_sources_exist(self):
        manifest = ROOT / ".claude-plugin" / "marketplace.json"
        data = json.loads(manifest.read_text())
        for plugin in data["plugins"]:
            source = ROOT / plugin["source"]
            assert source.is_dir(), f"Plugin source {plugin['source']} does not exist"


class TestPluginSelfContained:
    """Plugin directory should not contain symlinks pointing outside of it."""

    def test_no_external_symlinks(self):
        plugin_resolved = PLUGIN_DIR.resolve()
        for path in PLUGIN_DIR.rglob("*"):
            if path.is_symlink():
                target = path.resolve()
                assert str(target).startswith(str(plugin_resolved)), f"Symlink {path} points outside plugin: {target}"


class TestHooksJson:
    """Validate plugin hooks configuration."""

    def test_hooks_json_uses_plugin_root_variable(self):
        hooks_file = PLUGIN_DIR / "hooks" / "hooks.json"
        data = json.loads(hooks_file.read_text())
        commands = [
            hook["command"]
            for hook_group in data["hooks"].values()
            for entry in hook_group
            for hook in entry.get("hooks", [])
            if "command" in hook
        ]
        assert any("${CLAUDE_PLUGIN_ROOT}" in cmd for cmd in commands), (
            "hooks.json should reference ${CLAUDE_PLUGIN_ROOT}"
        )


class TestPythonSymlinkIntegrity:
    """Verify .claude/ Python artifacts are symlinks into the plugin."""

    def test_python_check_skill_is_symlink(self):
        link = CLAUDE_DIR / "skills" / "python-check"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_dir(), f"{link} target does not exist"
        assert PYTHON_PLUGIN_DIR in link.resolve().parents or link.resolve().parent == PYTHON_PLUGIN_DIR

    def test_python_review_skill_is_symlink(self):
        link = CLAUDE_DIR / "skills" / "python-review"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_dir(), f"{link} target does not exist"
        assert PYTHON_PLUGIN_DIR in link.resolve().parents or link.resolve().parent == PYTHON_PLUGIN_DIR

    def test_post_write_python_hook_is_symlink(self):
        link = CLAUDE_DIR / "hooks" / "post_write_python.py"
        assert link.is_symlink(), f"{link} is not a symlink"
        assert link.resolve().is_file(), f"{link} target does not exist"
        assert PYTHON_PLUGIN_DIR in link.resolve().parents


class TestPythonPluginManifest:
    """Validate plugins/cq-python/.claude-plugin/plugin.json."""

    def test_plugin_manifest_exists(self):
        manifest = PYTHON_PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        assert manifest.is_file()

    def test_plugin_manifest_valid(self):
        manifest = PYTHON_PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        data = json.loads(manifest.read_text())
        assert "name" in data
        assert "version" in data
        assert "description" in data


class TestPythonPluginSelfContained:
    """Python plugin directory should not contain symlinks pointing outside of it."""

    def test_no_external_symlinks(self):
        plugin_resolved = PYTHON_PLUGIN_DIR.resolve()
        for path in PYTHON_PLUGIN_DIR.rglob("*"):
            if path.is_symlink():
                target = path.resolve()
                assert str(target).startswith(str(plugin_resolved)), f"Symlink {path} points outside plugin: {target}"


class TestPythonHooksJson:
    """Validate Python plugin hooks configuration."""

    def test_hooks_json_uses_plugin_root_variable(self):
        hooks_file = PYTHON_PLUGIN_DIR / "hooks" / "hooks.json"
        data = json.loads(hooks_file.read_text())
        commands = [
            hook["command"]
            for hook_group in data["hooks"].values()
            for entry in hook_group
            for hook in entry.get("hooks", [])
            if "command" in hook
        ]
        assert any("${CLAUDE_PLUGIN_ROOT}" in cmd for cmd in commands), (
            "hooks.json should reference ${CLAUDE_PLUGIN_ROOT}"
        )
