import pytest


evdev = pytest.importorskip("evdev")

from plover.oslayer.linux import keyboardcontrol_uinput as uinput


class DummyUInput:
    def __init__(self, *args, **kwargs):
        pass

    def write(self, *args, **kwargs):
        pass

    def syn(self):
        pass


def _make_emulation(monkeypatch):
    monkeypatch.setattr(uinput.util, "find_ecodes_by_regex", lambda pattern: {})
    monkeypatch.setattr(uinput, "UInput", DummyUInput)
    monkeypatch.setattr(uinput, "process_iter", lambda: [])
    return uinput.KeyboardEmulation()


def test_programmer_dvorak_layer2_mapping(monkeypatch):
    kb = _make_emulation(monkeypatch)
    kb._update_layout("programmer-dvorak")

    keycode, mods = kb._get_key("1")
    assert keycode == uinput.e.KEY_5
    assert mods == [uinput.e.KEY_LEFTSHIFT]

    keycode, mods = kb._get_key("!")
    assert keycode == uinput.e.KEY_MINUS
    assert mods == []

    keycode, mods = kb._get_key("~")
    assert keycode == uinput.e.KEY_GRAVE
    assert mods == [uinput.e.KEY_LEFTSHIFT]


def test_qwerty_no_layer2_mapping(monkeypatch):
    kb = _make_emulation(monkeypatch)
    kb._update_layout("qwerty")

    keycode, mods = kb._get_key("1")
    assert keycode == uinput.e.KEY_1
    assert mods == []

    keycode, mods = kb._get_key("!")
    assert keycode is None
    assert mods == []

    keycode, mods = kb._get_key("A")
    assert keycode == uinput.e.KEY_A
    assert mods == [uinput.e.KEY_LEFTSHIFT]
