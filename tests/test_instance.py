"""--instance gives each timer its own cache and ledger folder."""
from conftest import ola

LOAD = next(getattr(ola, n) for n in dir(ola) if n.startswith("load_config"))


def test_no_instance_keeps_the_default_folder(monkeypatch):
    monkeypatch.setattr(ola.sys, "argv", ["orbit_and_launch_alert.py"])
    cfg = LOAD({"OLA_CACHE_DIR": "/data/ola_cache"})
    assert cfg.cache_dir == "/data/ola_cache" and not cfg.errors


def test_instance_appends_the_name(monkeypatch):
    monkeypatch.setattr(ola.sys, "argv", ["orbit_and_launch_alert.py", "--instance", "meshtastic"])
    cfg = LOAD({"OLA_CACHE_DIR": "/data/ola_cache"})
    assert cfg.cache_dir == "/data/ola_cache_meshtastic" and not cfg.errors


def test_bad_instance_is_reported(monkeypatch):
    monkeypatch.setattr(ola.sys, "argv", ["orbit_and_launch_alert.py", "--instance=a b"])
    cfg = LOAD({"OLA_CACHE_DIR": "/data/ola_cache"})
    assert any("--instance" in e for e in cfg.errors)
