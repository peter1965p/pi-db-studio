"""Bedienung des Selbst-Updates: im Hintergrund prüfen, vor dem Einspielen fragen, danach neu starten."""
from PySide6.QtCore import QThread, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QMessageBox

from .. import __version__, update


class _Arbeit(QThread):
    fertig = Signal(object, str)

    def __init__(self, tun, eltern):
        super().__init__(eltern)
        self.tun = tun

    def run(self):
        try:
            self.fertig.emit(self.tun(), "")
        except Exception as e:  # noqa: BLE001 – Netz oder git dürfen das Programm nicht stören
            self.fertig.emit(None, str(e)[:300])


def suchen(fenster, laut: bool = False):
    """laut: von Hand ausgelöst, dann auch „ist aktuell“ und Fehler zeigen."""
    if getattr(fenster, "update_arbeit", None) and fenster.update_arbeit.isRunning():
        return

    def gefunden(angaben, fehler):
        if fehler:
            return QMessageBox.information(fenster, "Update", f"Suche nicht möglich: {fehler}") if laut else None
        if not angaben:
            return QMessageBox.information(fenster, "Update", f"Version {__version__} ist aktuell.") if laut else None
        wie = update.art()
        frage = f"Version {angaben['version']} ist da (installiert: {__version__}).\n\n{angaben['notizen'][:600]}\n\n"
        frage += "Release-Seite öffnen?" if wie == "seite" else "Jetzt einspielen?"
        if QMessageBox.question(fenster, "Update", frage) != QMessageBox.StandardButton.Yes:
            return
        if wie == "seite":
            return QDesktopServices.openUrl(QUrl(update.SEITE))
        einspielen(fenster, angaben, wie)

    fenster.update_arbeit = _Arbeit(update.pruefen, fenster)
    fenster.update_arbeit.fertig.connect(gefunden)
    fenster.update_arbeit.start()


def einspielen(fenster, angaben, wie):
    def fertig(befehl, fehler):
        if fehler:
            return QMessageBox.warning(fenster, "Update", fehler)
        fenster.neustart = befehl
        fenster.close()
        QApplication.instance().quit()

    fenster.update_arbeit = _Arbeit(lambda: update.aktualisieren(angaben, wie), fenster)
    fenster.update_arbeit.fertig.connect(fertig)
    fenster.update_arbeit.start()
