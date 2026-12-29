import pytest
from PyQt6 import QtCore, QtWidgets


@pytest.fixture(scope="module")
def french_app(tmp_path_factory):
    # Importing qbirthday creates its data directories.
    with pytest.MonkeyPatch.context() as patch:
        data_dir = tmp_path_factory.mktemp("data")
        patch.setattr(
            QtCore.QStandardPaths, "writableLocation", lambda _: str(data_dir)
        )
        from qbirthday.paths import QM_FILES_DIR

    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(
        ["qbirthday", "-platform", "offscreen"]
    )
    translator = QtCore.QTranslator()
    assert translator.load(str(QM_FILES_DIR / "qbirthday_fr"))
    assert app.installTranslator(translator)
    yield app
    app.removeTranslator(translator)


def test_about_description(french_app):
    from qbirthday.aboutdialog import AboutDialog

    dialog = AboutDialog(None)
    assert dialog.descLabel.text() == "Rappel d'anniversaire"


def test_missing_library_tooltip(french_app, tmp_path, monkeypatch):
    from qbirthday import preferencesdialog
    from qbirthday.backends import BackendDescription

    mysql = BackendDescription("MySQL", "MySQL database", None, "mysqlclient")
    monkeypatch.setattr(preferencesdialog, "BACKENDS", [mysql])
    settings = QtCore.QSettings(
        str(tmp_path / "settings.ini"), QtCore.QSettings.Format.IniFormat
    )
    dialog = preferencesdialog.PreferencesDialog(settings, None)
    checkbox = dialog.bcknd_chkbx["MySQL"]
    assert not checkbox.isEnabled()
    assert checkbox.toolTip() == "La bibliothèque mysqlclient n'est pas installée."
