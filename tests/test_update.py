import hashlib
import io
import json
import tarfile

import pytest

from dbstudio import update


def test_nur_neuere_version():
    antwort = lambda _: json.dumps({"tag_name": "v0.8.0", "assets": []}).encode()
    assert update.pruefen(antwort, "0.7.0")["version"] == "v0.8.0"
    assert update.pruefen(antwort, "0.8.0") is None


def test_installationsart(tmp_path):
    programm = tmp_path / "VisualDeathDBStudio" / "VisualDeathDBStudio"
    programm.parent.mkdir()
    assert update.art({}, False, "linux", str(programm), tmp_path) == "seite"
    (tmp_path / ".git").mkdir()
    assert update.art({}, False, "linux", str(programm), tmp_path) == "git"
    assert update.art({"APPIMAGE": "/x"}, True, "linux", str(programm), tmp_path) == "appimage"
    assert update.art({}, True, "linux", str(programm), tmp_path) == "archiv"
    assert update.art({}, True, "win32", str(programm), tmp_path) == "seite"
    (programm.parent / "unins000.exe").touch()
    assert update.art({}, True, "win32", str(programm), tmp_path) == "setup"


def test_pruefsumme():
    angaben = {"dateien": {"p": "u-p", "s": "u-s"}}
    gut = {"u-p": b"inhalt", "u-s": (hashlib.sha256(b"inhalt").hexdigest() + "  p\n").encode()}
    assert update.geprueft(angaben, "p", "s", gut.__getitem__) == b"inhalt"
    schlecht = dict(gut, **{"u-p": b"anders"})
    with pytest.raises(RuntimeError):
        update.geprueft(angaben, "p", "s", schlecht.__getitem__)


def test_appimage_und_archiv_ersetzen(tmp_path):
    ziel = tmp_path / "x.AppImage"
    ziel.write_bytes(b"alt")
    update.appimage_ersetzen(b"neu", ziel)
    assert ziel.read_bytes() == b"neu" and ziel.stat().st_mode & 0o111

    ordner = tmp_path / "VisualDeathDBStudio"
    ordner.mkdir()
    (ordner / "VisualDeathDBStudio").write_bytes(b"alt")
    puffer = io.BytesIO()
    with tarfile.open(fileobj=puffer, mode="w:gz") as t:
        info = tarfile.TarInfo("VisualDeathDBStudio/VisualDeathDBStudio")
        info.size = 3
        t.addfile(info, io.BytesIO(b"neu"))
    update.archiv_ersetzen(puffer.getvalue(), ordner)
    assert (ordner / "VisualDeathDBStudio").read_bytes() == b"neu"
    assert (tmp_path / "VisualDeathDBStudio.alt" / "VisualDeathDBStudio").read_bytes() == b"alt"
