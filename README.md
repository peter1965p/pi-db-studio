<div align="center">

<img src="dbstudio/icon.png" width="96" alt="Visual Death DB Studio">

# Visual Death DB Studio

**Ein Datenbank-Studio für alles zwischen der einen Tabelle und dem ganzen Server – mit KI, die fragt, bevor sie etwas tut.**

PostgreSQL · MySQL/MariaDB · SQL Server · SQLite · DuckDB · Microsoft Access (Import)

[![Release](https://img.shields.io/github/v/release/peter1965p/visual-death-db-studio?color=f5a623&label=Release)](https://github.com/peter1965p/visual-death-db-studio/releases/latest)
![Linux](https://img.shields.io/badge/Linux-AppImage%20%C2%B7%20tar.gz-4c8dff)
![Windows](https://img.shields.io/badge/Windows-Setup%20%C2%B7%20portabel-4c8dff)
![Python](https://img.shields.io/badge/Python-3.12%2B-f5a623)
[![Lizenz](https://img.shields.io/badge/Lizenz-MIT-lightgrey)](LICENSE)

![Datenbank](docs/datenbank.png)

[**Herunterladen**](#installation) · [Funktionen](#was-visual-death-db-studio-kann) · [KI](#ki--deine-wahl-dein-schema-deine-daten) · [Sicherheit](#sicherheit) · [Aus dem Quellcode](#aus-dem-quellcode) · [Web-Oberfläche](#web-oberfläche-und-rest-api)

</div>

---

## Installation

<table align="center">
<tr>
<td align="center" width="260">
<img src="docs/img/tux.svg" alt="Tux, der Linux-Pinguin" height="88"><br>
<b>Linux</b><br>
<sub>Ubuntu · Debian · Fedora · Arch · openSUSE · Mint …</sub><br><br>
<a href="https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Linux-x86_64.AppImage"><img src="https://img.shields.io/badge/AppImage-herunterladen-f5a623?style=for-the-badge" alt="AppImage herunterladen"></a>
</td>
<td align="center" width="260">
<img src="docs/img/fenster.svg" alt="Fenster mit Gardinen" height="88"><br>
<b>Windows</b><br>
<sub>Windows 10 und 11</sub><br><br>
<a href="https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Windows-Setup.exe"><img src="https://img.shields.io/badge/Setup.exe-herunterladen-4c8dff?style=for-the-badge" alt="Setup.exe herunterladen"></a>
</td>
</tr>
</table>

Python muss nicht installiert sein. Alle Dateien jeder Version: **[Releases](https://github.com/peter1965p/visual-death-db-studio/releases)**.

| System | Datei | So geht's |
|---|---|---|
| **Windows 10/11** | [`VisualDeathDBStudio-Windows-Setup.exe`](https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Windows-Setup.exe) | Installer mit Startmenü-Eintrag, auf Wunsch ohne Admin-Rechte |
| Windows portabel | [`VisualDeathDBStudio-Windows-x64-portabel.zip`](https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Windows-x64-portabel.zip) | entpacken, `VisualDeathDBStudio.exe` starten – z. B. vom USB-Stick |
| **Linux** (Ubuntu, Debian, Fedora, Arch, openSUSE, Mint …) | [`VisualDeathDBStudio-Linux-x86_64.AppImage`](https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Linux-x86_64.AppImage) | `chmod +x VisualDeathDBStudio-*.AppImage && ./VisualDeathDBStudio-*.AppImage` |
| Linux zum Entpacken | [`VisualDeathDBStudio-Linux-x86_64.tar.gz`](https://github.com/peter1965p/visual-death-db-studio/releases/latest/download/VisualDeathDBStudio-Linux-x86_64.tar.gz) | entpacken, `VisualDeathDBStudio/VisualDeathDBStudio` starten |

Prüfsummen liegen als `SHA256SUMS-*.txt` daneben. Jedes Paket wird beim Bauen automatisch mit einem Selbsttest gestartet (Treiber, Oberfläche, Vorlagen) – erst dann kommt es ins Release.

> **Windows meldet „Der Computer wurde durch Windows geschützt“?** Das Programm ist (noch) nicht signiert. „Weitere Informationen“ → „Trotzdem ausführen“.

> **AppImage startet nicht?** Auf manchen Systemen fehlt `libfuse2` (Ubuntu 22.04+: `sudo apt install libfuse2`) – oder einfach das tar.gz nehmen.

---

## Was Visual Death DB Studio kann

### Verbindungen, Baum und Daten

![Verbindungen](docs/verbindungen.png)

- **Fünf Datenbanken in einer Oberfläche**, Verbindungen als Karten mit Farbmarkierung (rot = produktiv), Schreibschutz je Verbindung, TLS
- **Serverbaum:** Mit einem PostgreSQL-Server verbunden, siehst du **alle Datenbanken** auf einmal – aufklappbar bis zur Tabelle. Neue Datenbank anlegen, umbenennen, löschen (mit Folgen-Analyse: Größe, Tabellen, offene Verbindungen)
- **Datenraster** mit Seiten, Sortierung, Filter, Bearbeiten direkt in der Zelle – gesammelt und in **einer** Transaktion übernommen
- **Passwörter nur im Schlüsselbund** des Systems, nie in einer Datei; gleiche Anmeldung für mehrere Datenbanken wird wiederverwendet

### SQL-Editor

![SQL-Editor](docs/sql-editor.png)

Tabs, Hervorhebung, Autovervollständigung (`tabelle.` → Spalten), Strg+Enter, mehrere Anweisungen, EXPLAIN, Abbrechen, Verlauf. Läuft im Hintergrund – die Oberfläche friert nie ein. Schutzabfrage bei `UPDATE`/`DELETE` ohne `WHERE`, `DROP`, `TRUNCATE`.

### ER-Diagramm mit Folgen-Analyse

![Diagramm](docs/diagramm.png)

Krähenfuß-Notation, Zoom, automatische Anordnung, Stil wie EF Core. Tabellen, Spalten und Beziehungen **per Ziehen** anlegen – immer erst als DDL-Vorschau im passenden Dialekt. Vor jeder Schlüssel- oder Beziehungsänderung zeigt Visual Death DB Studio, **welche Datensätze ihren Bezugspunkt verlieren würden** – auch bei Beziehungen ohne Constraint. „Beziehungen vorschlagen“ findet fehlende Fremdschlüssel per Namensregel und KI.

### Neue Datenbanken aus Vorlagen – oder aus deinen Worten

![Vorlagen](docs/vorlagen.png)

- **Acht Vorlagen:** Online-Shop, CRM, Blog/CMS, Lager & Warenwirtschaft, Ticketsystem, Vereinsverwaltung, Personal & Zeiterfassung, Projekte & Aufgaben
- **KI-Entwurf:** Beschreib, was die Datenbank können soll – „Fahrradverleih mit Kunden, Rädern, Buchungen und Wartung“ – und bekomm ein normalisiertes Schema mit Beziehungen und Beispieldaten. Oder lass eine Vorlage anpassen („zusätzlich Lieferanten und Bewertungen“)
- Alles, was die KI liefert, wird **geprüft und bereinigt** (Namen, Typen, Verweise, Zyklen). Du siehst Tabellen, Beziehungen und **jede Zeile SQL** – änderbar – bevor irgendetwas angelegt wird
- SQL für PostgreSQL, MySQL/MariaDB, SQL Server, SQLite und DuckDB; Tabellen in Abhängigkeitsreihenfolge, Indizes auf Fremdschlüssel
- Im Serverbaum unter **„＋ Datenbank“**, in jeder bestehenden Datenbank per Rechtsklick auf ein Schema → **„Vorlage einspielen“**

### Server-Verwaltung

![Server](docs/server.png)

Angelehnt an die Administration der MySQL Workbench, für PostgreSQL und MySQL/MariaDB:

| Bereich | Was du siehst und tun kannst |
|---|---|
| **Status** | Version, Laufzeit, Verbindungen, Cache-Trefferquote, Transaktionen, Datenbanken nach Größe |
| **Client-Verbindungen** | Wer mit welcher Abfrage verbunden ist (alle 5 s aktuell) – Abfrage abbrechen, Verbindung trennen |
| **Benutzer und Rechte** | Rollen anlegen und bearbeiten, Passwort setzen, Zugriff je Datenbank, Löschen mit Folgen (Besitz, Verbindungen) |
| **Variablen** | Alle Servereinstellungen mit Suche, „nur geänderte“, Hinweis auf nötigen Neustart |
| **Sicherung** | SQL-Dump einer Datenbank per pg_dump bzw. mysqldump |

### Import, Export, Kopieren

- Export als CSV, JSON, Excel, SQL-INSERT; Import aus CSV, JSON, JSON Lines, Excel mit Vorschau und Spaltenzuordnung
- **Microsoft Access** (.mdb, .accdb) übernehmen – ohne Access und ohne Windows, mit echten Typen und Schlüsseln. Die Demo legt **Northwind** komplett an (8 Tabellen, 3.202 Zeilen, 9 klassische Abfragen als Views)
- **SQL-Dumps** (z. B. Supabase-Schema-Export) lauffähig machen und in einer Transaktion einspielen
- Tabellen **zwischen beliebigen Verbindungen kopieren**, Typen werden abgebildet

---

## KI – deine Wahl, dein Schema, deine Daten

Text → SQL, Abfrage erklären, optimieren (mit EXPLAIN-Plan), Fehler erklären, Beziehungen vorschlagen, Datenbanken entwerfen.

Beim ersten Mal fragt Visual Death DB Studio, **wie** du die KI nutzen willst – es wird nie still entschieden:

| Weg | Was nötig ist |
|---|---|
| **Claude-Abo (Pro oder Max)** | [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) installiert und angemeldet – kein API-Schlüssel |
| **Anthropic-API-Schlüssel** | Schlüssel eingeben, er landet im Schlüsselbund; Abrechnung je Anfrage |
| **Lokal mit Ollama** | Ein Modell in Ollama – dann verlässt nichts den Rechner |

An die KI geht standardmäßig **nur das Schema** (Tabellen, Spalten, Typen) bzw. deine Beschreibung – Datenzeilen nur, wenn du „Beispielzeilen mitsenden“ einschaltest. KI-SQL wird **nie** automatisch ausgeführt.

---

## Sicherheit

- Passwörter ausschließlich im Schlüsselbund des Betriebssystems (Linux Secret Service/KWallet, Windows-Anmeldeinformationen)
- PostgreSQL-Passwörter für Rollen gehen als **SCRAM-SHA-256-Verifier** an den Server – der Klartext erreicht ihn nie, auch nicht sein Log
- Schreibschutz je Verbindung sperrt alles Ändernde, auch in Server-Verwaltung und Vorlagen
- Rückfrage bei gefährlichen Anweisungen und auf „produktiv“ markierten Verbindungen
- Löschen von Datenbanken nur mit eingetipptem Namen; `postgres` und `template*` sind geschützt

---

## Aus dem Quellcode

```bash
git clone https://github.com/peter1965p/visual-death-db-studio.git
cd visual-death-db-studio
python3 -m venv venv && venv/bin/pip install -r requirements.txt
venv/bin/python -m dbstudio
```

Unter Windows: `py -m venv venv`, `venv\Scripts\pip install -r requirements.txt`, `venv\Scripts\python -m dbstudio`.

Nützlich: `python -m dbstudio --version`, `--selbsttest` (lädt alles ohne Fenster), `--verbindung '{"art": "sqlite", "datei": "…"}' --tabelle Kunden` (direkt verbinden – so öffnet [Visual Death Studio](https://github.com/peter1965p/visual-death-studio) Datenbanken in Visual Death DB Studio).

Pakete selbst bauen: `pip install pyinstaller && pyinstaller packaging/visual-death-db-studio.spec` → `dist/VisualDeathDBStudio/`. Die Releases baut `.github/workflows/release.yml` bei jedem Tag `v*` für Linux und Windows.

---

## Web-Oberfläche und REST-API

Dieselben Funktionen im Browser, für den eigenen Server – mit Anmeldung, HTTPS und einer **generischen REST-API mit Rechten**:

![Web-Oberfläche](docs/web-datenbank.png)

```bash
venv/bin/pip install -r requirements-web.txt

# dauerhaftes Datenverzeichnis, nur für dich lesbar
export DBSTUDIO_WEB_DATEN="$HOME/.local/share/dbstudio-web"
install -d -m 700 "$DBSTUDIO_WEB_DATEN"

# Schlüssel einmal erzeugen und aufbewahren (Dateirechte 600)
[ -f "$DBSTUDIO_WEB_DATEN/schluessel" ] || (umask 077; venv/bin/python -m dbstudio.web schluessel > "$DBSTUDIO_WEB_DATEN/schluessel")
export DBSTUDIO_SCHLUESSEL="$(cat "$DBSTUDIO_WEB_DATEN/schluessel")"

# Kennwort abfragen: es steht weder in der Befehlszeile noch im Verlauf
read -rsp 'Kennwort für admin: ' PW; echo
printf '%s\n' "$PW" | venv/bin/python -m dbstudio.web benutzer admin; unset PW

# für HTTPS zusätzlich DBSTUDIO_ZERTIFIKAT und DBSTUDIO_ZERT_SCHLUESSEL setzen
DBSTUDIO_PORT=8443 venv/bin/python -m dbstudio.web
```

REST: Unter „API & Rechte“ API-Schlüssel anlegen – je Schlüssel Verbindung, Tabelle, Rolle (Leser/Schreiber/Admin), gesperrte Spalten, Zeilenfilter, Rate-Limit; Schlüssel nur als Hash gespeichert.

```bash
curl -H "Authorization: Bearer pi_…" "https://<host>/rest/v1/<verbindung>/kunden?ort=eq.Osnabrück&order=name.asc"
```

Filter `spalte=op.wert` mit `eq, neq, gt, gte, lt, lte, like, is.null`; dazu `select`, `order`, `limit`, `offset`; Einzelzugriff `GET/PATCH/DELETE …/{tabelle}/{pk}`, Anlegen per `POST`. `/rest/v1/openapi.json` zeigt nur, was der Schlüssel darf.

---

## Updates

Beim Start sucht Visual Death DB Studio bei GitHub nach einer neueren Version; eingespielt wird erst nach deiner Zustimmung. Von Hand: „⟳ Version“ in der Seitenleiste. AppImage, Linux-Archiv, Windows-Installation und Git-Ordner aktualisieren sich selbst, die portable Windows-Fassung öffnet die Release-Seite.

---

## Tests

```bash
QT_QPA_PLATFORM=offscreen venv/bin/python -m pytest -q
```

SQLite, DuckDB und die Oberfläche laufen immer. PostgreSQL-, MySQL/MariaDB- und SQL-Server-Tests laufen gegen eine Test-Datenbank `dbstudio_test` (Hosts per `DBSTUDIO_TEST_PG_HOST`, `DBSTUDIO_TEST_MY_HOST`, `DBSTUDIO_TEST_MS_HOST`, Passwörter per Umgebung oder Schlüsselbund) und werden übersprungen, wenn keine erreichbar ist.

---

## Über das Projekt

Architektur und Konzept: **Peter Päffgen, Päffgen IT** – Datenbankentwicklung seit den Tagen von MS Access. Den Code schreibt die KI nach meinen Vorgaben. So entsteht heute Software.

Tux: Larry Ewing, erstellt mit The GIMP. Windows ist eine Marke von Microsoft; das Fenster ist eine eigene Zeichnung.

Die Access-Demo `dbstudio/demo/northwind.mdb` stammt aus den Testdaten des mdbtools-Projekts; Northwind selbst stellt Microsoft in `microsoft/sql-server-samples` unter MIT-Lizenz bereit.

Lizenz: [MIT](LICENSE)
