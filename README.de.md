[English documentation](README.md)

*Bitte vergebe einen* :star: *falls du diese Integration nützlich findest!* :blush:

# LED Control for Shelly

![LED Control for Shelly Banner](docs/banner.png)

[![Im Katalog des Home-Assistant-Marketplace gelistet](https://img.shields.io/badge/Marketplace-Im%20Katalog-2e7d32?logo=homeassistant&logoColor=white)](https://github.com/hacs/default/pull/15805)
[![Gemeldete Home-Assistant-Installationen](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Fcustom_integrations.json&query=%24.led_control_for_shelly.total&label=Nutzung&suffix=%20Installationen&logo=homeassistant&logoColor=white&cacheSeconds=15600)](https://analytics.home-assistant.io/integrations/)
[![Aktuelles Release](https://img.shields.io/github/v/release/jan-brinkmann/ha-led-control-for-shelly?label=release)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/releases/latest)
![Commits seit dem letzten Release](https://img.shields.io/github/commits-since/jan-brinkmann/ha-led-control-for-shelly/latest)
[![Monatliche Commit-Aktivität](https://img.shields.io/github/commit-activity/m/jan-brinkmann/ha-led-control-for-shelly)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/commits/main)
[![Status der Marketplace-Validierung](https://img.shields.io/github/actions/workflow/status/jan-brinkmann/ha-led-control-for-shelly/validate.yml?branch=main&label=Validate&logo=github&logoColor=white)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/actions/workflows/validate.yml)

Mit **LED Control for Shelly** steuerst du die Status-LEDs kompatibler Shelly-Steckdosen in Home Assistant. Je nach Modell kannst du die Anzeige schalten, Farbe und Helligkeit einstellen oder den Nachtmodus planen. Die Integration arbeitet lokal und ergänzt die Shelly- und Z-Wave-JS-Integrationen von Home Assistant.

## Funktionen

- Status-LED ein- und ausschalten, auch über Dashboards, Szenen und Automatisierungen.
- LED-Anzeige nach Leistungsaufnahme oder Ein/Aus-Zustand der Steckdose wählen.
- Eigene Farben und Helligkeiten für die eingeschaltete und ausgeschaltete Steckdose festlegen.
- Nachtmodus planen, um die LED nachts zu dimmen oder auszuschalten.
- Aktuelle LED-Helligkeit und Nachtmodus-Status anzeigen, mit Helligkeitsverlauf in Home Assistant.

## Unterstützte Geräte

| Shelly-Modell | LED-Funktionen |
| --- | --- |
| Plus Plug S (v1 und v2), Plus Plug UK, Plug S (MTR) Gen3, AZ Plug, Outdoor Plug S Gen3, Plug M Gen3, Plug US Gen4 | Ein/Aus, Anzeige nach Leistungsaufnahme oder Schaltzustand, RGB und Helligkeit pro Relaiszustand, Nachtmodus mit Zeitplan, Helligkeits- und Nachtmodus-Sensoren. |
| Plug PM Gen3 | Ein/Aus, Anzeige nach Leistungsaufnahme oder benutzerdefinierter Farbe, Helligkeit, Nachtmodus mit Zeitplan und die zugehörigen Sensoren. Die dauerhaft aktive Steckdose hat ein RGB- und Helligkeitsprofil. |
| Plug, Plug E, Plug S, Plug US (Gen1) | Getrennte Ein/Aus-Steuerung der Netzwerk- und Schaltzustandsanzeige, je nach verfügbaren Firmware-Einstellungen. |
| Wave Plug S, Wave Plug UK, Wave Plug US, Wave Outdoor Plug S, einschließlich LR-Varianten | Ein/Aus und Dimmen, wenn Z-Wave JS für LED-Parameter 105 den Bereich 0–100 % meldet. Der Wave Plug S benötigt mindestens Firmware 11.04, der Wave Plug UK mindestens 12.00. |

Plus Plug IT, Plus Plug US und Plug CN Gen3 haben Status-LEDs. Die öffentlichen Shelly-APIs dokumentieren für diese Geräte keine LED-Steuerung.

<!-- ha-marketplace:exclude-start -->

## Installation

### Über den Marketplace

LED Control for Shelly ist im Marketplace-Katalog verfügbar. Du kannst die Integration ohne GitHub-Anmeldung installieren.

[![LED Control for Shelly im Home Assistant Marketplace öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=jan-brinkmann&repository=ha-led-control-for-shelly&category=integration)

1. Öffne in Home Assistant **Einstellungen → Marketplace** und suche nach **LED Control for Shelly**.
2. Öffne **LED Control for Shelly**, wähle **Installieren** und bestätige die Installation. Wenn Home Assistant einen Neustart anfordert, führe ihn aus.

Wenn du LED Control for Shelly bereits per Link hinzugefügt hast, verwendet der Marketplace dafür automatisch den Katalogeintrag.

### Manuelle Installation

1. Lade das Quellcode-Archiv der [neuesten Version](https://github.com/jan-brinkmann/ha-led-control-for-shelly/releases/latest) herunter und entpacke es.
2. Kopiere den Ordner `custom_components/led_control_for_shelly` in den Ordner `custom_components` deiner Home-Assistant-Konfiguration.
3. Starte Home Assistant neu.

<!-- ha-marketplace:exclude-end -->

## Einrichtung

1. Wenn der Marketplace nach der Installation den Einrichtungsdialog öffnet, fahre mit den folgenden Schritten für dein Gerät fort. Andernfalls öffne **Einstellungen → Geräte & Dienste → Integration hinzufügen** und wähle **LED Control for Shelly**.
2. Gib für eine WLAN-Steckdose den lokalen Hostnamen oder die IP-Adresse ein. Wenn der Anmeldeschutz aktiv ist, gib die Zugangsdaten des Geräts ein. Der Standardbenutzername ist `admin`.
3. Binde eine Wave-Steckdose zuerst in **Z-Wave JS** ein. Wähle dann in LED Control for Shelly **Wave-Steckdose (Z-Wave JS)** und anschließend das gekoppelte Gerät.

Wiederhole die Einrichtung für jeden weiteren Shelly. Geräte werden manuell hinzugefügt.

Um die Adresse oder Zugangsdaten eines WLAN-Shellys zu ändern, öffne **Einstellungen → Geräte & Dienste → LED Control for Shelly** und wähle im Drei-Punkte-Menü des Eintrags **Neu konfigurieren**. Lass das Passwortfeld leer, um das gespeicherte Passwort weiterzuverwenden. Hast du den Anmeldeschutz am Shelly deaktiviert, wähle **Gespeicherte Zugangsdaten entfernen**. Home Assistant prüft die Verbindungsdaten und lädt den bestehenden Eintrag neu. Entitäten und Automatisierungen bleiben erhalten.

## Verwendung

Öffne das Gerät unter **Einstellungen → Geräte & Dienste → LED Control for Shelly**. Die Bedienelemente kannst du auch in Dashboards, Szenen und Automatisierungen nutzen.

| Bedienelement | Was du damit machst |
| --- | --- |
| **Status-LED** | LED-Anzeige ein- oder ausschalten. Bei Wave-Steckdosen lässt sich hier auch die Helligkeit einstellen. |
| **Netzwerk-LED / Schaltzustands-LED** | Die jeweilige Anzeige bei einer Gen1-Steckdose aktivieren oder deaktivieren. Der Zustand zeigt die Einstellung an. |
| **LED-Anzeigemodus** | **Leistungsaufnahme** oder **Schaltzustand** wählen. Die Auswahl aktiviert die LED-Anzeige. |
| **LED-Farbe bei Relais an / aus** oder **Benutzerdefinierte LED-Farbe** | Farbe und Helligkeit im jeweiligen Anzeigemodus einstellen. Beim Plug PM Gen3 gibt es ein Profil im Modus **Benutzerdefinierte Farbe**. |
| **Helligkeit Normalbetrieb** | Helligkeit außerhalb des Nachtmodus von 0 bis 100 % einstellen. Im Modus **Schaltzustand** gilt die Änderung für den aktuellen Ein/Aus-Zustand der Steckdose. |
| **Nachtmodus nutzen** | Zeitplan für den Nachtmodus aktivieren. |
| **Beginn / Ende Nachtmodus** und **Helligkeit Nachtmodus** | Zeitfenster und Helligkeit festlegen. Bei 0 % bleibt die LED während des Nachtmodus aus. |
| **Nachtmodus aktiv** | Prüfen, ob der geplante Nachtmodus gerade aktiv ist. |
| **Dimmwert Status-LED** | Aktuelle Helligkeit in Prozent einschließlich Nachtmodus und den Verlauf ansehen. |

Im Modus **Leistungsaufnahme** wählt Shelly die Farbe automatisch. Bei Geräten mit Relais erlischt die Leistungsanzeige, wenn das Relais ausgeschaltet ist. Beim Plug PM Gen3 ist die Steckdose dauerhaft aktiv.

Der Nachtmodus richtet sich nach der lokalen Uhrzeit des Shelly und kann über Mitternacht laufen. **Dimmwert Status-LED** wird aus den Geräteeinstellungen und dem Gerätezustand berechnet.

Wenn du auch die offizielle Shelly-Integration nutzt, zeigt Home Assistant einen separaten Geräteeintrag für die LED-Steuerung. Das ist normal.

## Hilfe

- **Keine Verbindung?** Prüfe, ob der Shelly online und seine Weboberfläche aus dem Netzwerk von Home Assistant erreichbar ist.
- **Anmeldung fehlgeschlagen?** Prüfe das Gerätepasswort und nutze die erneute Anmeldung in Home Assistant, wenn sie angeboten wird.
- **Nachtmodus-Status unbekannt?** Prüfe, ob die Uhrzeit des Shelly korrekt eingestellt ist.
- **Einstellungen in der Shelly-Weboberfläche geändert?** Sie werden automatisch in Home Assistant übernommen; bei verzögerter Aktualisierung kann das bis zu fünf Minuten dauern.

Technische Hintergründe findest du unter [Technische Entscheidungen](docs/architecture.md) (Englisch).

## Haftungsausschluss

Dies ist ein unabhängiges, inoffizielles Open-Source-Projekt, das von der Community entwickelt wird.

Es steht in keiner Verbindung zur Shelly Group, zum Home-Assistant-Projekt oder zur Open Home Foundation und wird von ihnen weder empfohlen noch gesponsert oder unterstützt.

Diese benutzerdefinierte Integration ist eigenständig und ersetzt die offizielle Shelly-Integration für Home Assistant nicht.

Alle Produktnamen und Marken gehören ihren jeweiligen Eigentümern. Die Namen „Shelly“ und „Home Assistant“ werden ausschließlich verwendet, um auf die Kompatibilität hinzuweisen und den vorgesehenen Einsatzzweck dieser Software zu beschreiben.

## Lizenz

Dieses Projekt wird unter der [MIT-Lizenz](LICENSE) veröffentlicht. Sie erlaubt
insbesondere die private und kommerzielle Nutzung, Änderung, Weiterentwicklung und
Weitergabe. Bei Kopien oder wesentlichen Teilen der Software müssen der
Copyright-Hinweis und der Lizenztext erhalten bleiben.

Teile dieses Projekts wurden mit Unterstützung generativer KI, darunter OpenAI
Codex, erstellt und anschließend menschlich geprüft und weiterbearbeitet. Daraus
entstehen keine zusätzlichen Einschränkungen gegenüber der MIT-Lizenz.
