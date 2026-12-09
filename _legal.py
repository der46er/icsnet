# Legal texts, taken one to one from the old site (navigation/impressum.htm, datenschutz.htm, Stand Mai 2018).
# The old mirror had lost its umlauts (U+FFFD); they are restored from context, wording unchanged.
# Mini markup: "# " = h2, "## " = h3, "- " = list item, other lines = paragraph (a blank line ends a block).
import html, re

IMPRESSUM = '''ICS – Ing. Martin Außerwöger<br>Stadlergutweg 46/2, A-4040 Linz<br><br>Tel.: +43 (732) 700680-0<br>Web: <a href="https://www.icsnet.at">www.icsnet.at</a><br>Mail: <a href="mailto:office@icsnet.at">office@icsnet.at</a><br><br>UID-Nr.: ATU72504257

Für genauere Infos bitte hier klicken: <a target="_blank" rel="noopener" href="https://www.wkoecg.at/Web/Ecg.aspx?FirmaID=5af0c857-7a31-4c3c-ae7e-dcb42c6db69e">WKO E-Commerce-Gesetz-Information (ECG)</a>

Alle anderen hier erwähnten Produkt- und Firmennamen sind Marken der jeweiligen Eigentümer bzw. Hersteller. Wir übernehmen keine Haftung für die Inhalte externer Links.
'''

CONTACT = '''<b>ICS – Ing. Martin Außerwöger</b><br>Stadlergutweg 46/2<br>4040 Linz<br>Tel.: +43 (732) 700680-0<br>E-Mail: <a href="mailto:Datenschutz@ICSnet.at">Datenschutz@ICSnet.at</a>'''

DATENSCHUTZ = '''Wir freuen uns sehr, dass Sie sich für ein Angebot aus dem Hause ICS – Ing. Martin Außerwöger interessieren und bedanken uns für Ihr Interesse am Unternehmen, seinen Produkten und Dienstleistungen.

Der Schutz Ihrer Privatsphäre und Ihrer persönlichen Daten ist uns ein wichtiges Anliegen. Um Ihnen ein möglichst hohes Maß an Transparenz und Sicherheit zu gewährleisten, informiert Sie unsere nachstehende Datenschutzerklärung über Art, Umfang und Zweck der Erhebung, Nutzung und Verarbeitung der durch uns erfassten Informationen und Daten.

# Unsere Datenschutz-Grundsätze

Wir gehen mit den uns übertragenen Daten vertrauensvoll und verantwortungsbewusst um und beachten die gesetzlichen Bestimmungen zum Datenschutz und hierbei speziell der EU-Datenschutzgrundverordnung (DSGVO), des Datenschutzgesetzes (DSG) und des Telekommunikationsgesetzes (TKG).

Personenbezogene Daten werden von uns nur in dem Umfang erhoben, in dem Sie sie uns mit Ihrer Kenntnis zur Verfügung stellen.

Wir verkaufen, verleihen oder verschenken Ihre personenbezogenen Daten nicht. Eine Weitergabe an Dritte erfolgt ohne Ihre Einwilligung nur dann, wenn wir hierzu gesetzlich berechtigt oder verpflichtet sind.

Wir verwenden Sicherheitstechnologien auf dem aktuellen Stand der Technik, um Ihre Daten vor Missbrauch zu schützen.

Wir sind bemüht Ihnen eine sichere, reibungslose, effiziente und persönliche Nutzer-Erfahrung zur bieten.

# Personenbezogene Daten

Personenbezogene Daten werden ausschließlich unter Beachtung der gesetzlichen Vorschriften der Datenschutzgrundverordnung (DSGVO), des Datenschutzgesetzes (DSG) sowie des Telekommunikationsgesetzes (TKG) erhoben und gespeichert.

Wir speichern und verwenden Ihre personenbezogenen Daten auf Grund eines Auftrages, einer gesetzlichen Verpflichtung, für individuellen Produktsupport und, falls gewünscht, für unsere Newsletter und Produktinformationen.

Wir geben Ihre personenbezogenen Daten nicht an Dritte weiter. Ausgenommen hiervon sind unsere Dienstleistungspartner, die zur Vertragserfüllung Ihre Daten benötigen. Darüber hinaus verwenden wir Ihre personenbezogenen Daten ausschließlich, um unsere Leistungen mit Ihnen abzurechnen und etwaige Ansprüche geltend zu machen und durchzusetzen. Eine Weitergabe Ihrer Daten an Dritte erfolgt nur, wenn und soweit wir dazu gesetzlich verpflichtet sind oder es zur Geltendmachung und Durchsetzung unserer Rechte und Forderungen erforderlich ist.

# Erhebung, Verarbeitung und Nutzung von personenbezogenen Daten

Wir erheben, verarbeiten und nutzen personenbezogene Daten ohne weitergehende Einwilligung ausschließlich für die Vertragserfüllung sowie auf Grundlage von gesetzlichen Verpflichtungen. Ihre personenbezogenen Daten werden außerhalb der Vertragserfüllung ohne Ihre Einwilligung nicht an Dritte weitergegeben. Wir erheben und verarbeiten personenbezogene Daten zu folgenden Zwecken:

- Erfüllung von Verträgen über Lieferungen und Leistungen
- Speicherung von Daten und Anfertigen von Sicherungskopien gemäß Vertrag
- Anlage und Verwaltung von Benutzerkennungen und Zugriffsrechten gemäß Vertrag
- Personal-, Kunden-, Interessenten- und Lieferantenverwaltung

## Arten personenbezogener Daten

Die Art der verarbeiteten personenbezogenen Daten ergibt sich aus dem bestehenden Vertragsverhältnis und aus dem erteilten Einzelauftrag. Ergänzend hierzu gilt folgende Beschreibung der Art der verarbeitenden personenbezogenen Daten:

- Zugangsdaten, Benutzerkennzeichen und Kennwörter
- Kunden- und Interessentendaten
- Mitarbeiterdaten
- Kommunikationsdaten (E-Mail, Fax, Brief, etc.)
- Aufzeichnung von Daten über die Leistungserbringung
- Anwenderdaten

## Kategorien betroffener Personen

- Kunden
- Lieferanten
- Dienstleister
- Partner, Dritte
- Sonstige Geschäftspartner
- Bewerber
- Mitarbeiter
- Systembenutzer

# Informationen bezüglich Transparenz und Ihrer Rechte

## Rechtsgrundlagen der Verarbeitung Ihrer personenbezogenen Daten

Die Rechtmäßigkeit der Verarbeitung Ihrer personenbezogenen Daten durch unser Unternehmen basiert im Wesentlichen auf den Erfordernissen zur Erfüllung eines Vertrages, wie dies beispielsweise bei Verarbeitungsvorgängen der Fall ist, die für eine Lieferung von Waren oder die Erbringung einer sonstigen Leistung oder Gegenleistung notwendig sind. Gleiches gilt für Verarbeitungsvorgänge, die zur Durchführung vorvertraglicher Maßnahmen erforderlich sind, etwa Anfragen zu unseren Produkten oder Leistungen. Unser Unternehmen unterliegt rechtlichen Verpflichtung durch welche eine Verarbeitung von personenbezogenen Daten erforderlich wird, wie beispielsweise die Erfüllung steuerlicher Pflichten. Daneben berufen wir uns auf Ihre ausdrückliche Einwilligung zur Verarbeitung der Sie betreffenden personenbezogenen Daten. Sofern eine Interessenabwägung ergibt, dass Ihre Rechte zum Schutz der personenbezogenen Daten nicht überwiegen, kann eine Verarbeitung auch in unserem berechtigten Interesse erfolgen. Dies ist beispielsweise der Fall bei einer Anfrage über ein Kontaktformular, da die Datenverarbeitung erforderlich ist, um Ihre Anfrage zu bearbeiten.

## Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung

Sie können Auskunft über Ihre bei uns gespeicherten Daten oder Berichtigung, Sperrung und Löschung Ihrer gespeicherten Daten und deren Verarbeitung verlangen. Sofern einer Löschung gesetzliche, vertragliche oder handels- bzw. steuerrechtliche Aufbewahrungsfristen oder sonstige gesetzlich verankerte Gründe entgegenstehen, werden Ihre Daten nicht gelöscht, sondern mit einem Sperrvermerk versehen.

## Recht auf Widerruf

Sie haben das Recht, jederzeit gegen die Verarbeitung Sie betreffende personenbezogener Daten Widerspruch einzulegen. Wir verarbeiten die personenbezogenen Daten im Falle des Widerspruchs nicht mehr, es sei denn, wir können zwingende Gründe für die Verarbeitung nachweisen, die entgegen Ihren Interessen, Rechten und Freiheiten überwiegen, oder die Verarbeitung dient der Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen. Dieses Recht schließt Ihr Recht auf Widerruf einer datenschutzrechtlichen Einwilligung ein, die Sie uns für die Verarbeitung erteilt haben.

## Recht auf Datenübertragbarkeit

Sie haben das Recht, die Sie betreffenden personenbezogenen Daten, welche Sie uns bereitgestellt haben und deren Verarbeitung auf einer Einwilligung oder einem Vertrag beruht und mithilfe automatisierter Verfahren erfolgt, in einem strukturierten, gängigen und maschinenlesbaren Format zu erhalten und übermittelt zu bekommen. Soweit dies technisch machbar ist und sofern hiervon nicht die Rechte und Freiheiten anderer Personen beeinträchtigt werden, können Sie erwirken, dass die personenbezogenen Daten direkt von uns an einen anderen Verantwortlichen übermittelt werden.

## Routinemäßige Löschung und Sperrung von personenbezogenen Daten

Wir verarbeiten und speichern personenbezogene Daten von Ihnen nur für den Zeitraum, der zur Erreichung des Speicherungszwecks erforderlich ist oder sofern dies durch den Europäischen Richtlinien- und Verordnungsgeber oder einen anderen Gesetzgeber in Gesetzen oder Vorschriften, welchen wir unterliegen, vorgesehen wurde.

Entfällt der Speicherungszweck oder läuft eine vom Europäischen Richtlinien- und Verordnungsgeber oder einem anderen zuständigen Gesetzgeber vorgeschriebene Speicherfrist ab, werden die personenbezogenen Daten routinemäßig und entsprechend den gesetzlichen Vorschriften gesperrt oder gelöscht.

## Automatisierte Entscheidungsfindung (Profiling)

Profiling ist jede Art der automatisierten Verarbeitung personenbezogener Daten, die darin besteht, dass diese personenbezogenen Daten verwendet werden, um bestimmte persönliche Aspekte, die sich auf eine natürliche Person beziehen, zu bewerten, insbesondere, um Aspekte bezüglich Arbeitsleistung, wirtschaftlicher Lage, Gesundheit, persönlicher Vorlieben, Interessen, Zuverlässigkeit, Verhalten, Aufenthaltsort oder Ortswechsel dieser natürlichen Person zu analysieren oder vorherzusagen.

Wir nutzen Ihre Daten nicht für eine automatische Entscheidungsfindung oder für Profiling im Sinne des Art 22 DSGVO.

## Geltendmachung Ihrer Rechte

Für die Wahrnehmung der Betroffenenrechte kontaktieren Sie uns bitte unter:

@CONTACT

## Recht auf Beschwerde bei einer Aufsichtsbehörde

Wenn Sie der Ansicht sind, dass die Verarbeitung der Sie betreffenden personenbezogenen Daten gegen geltendes Datenschutzrecht verstößt, können Sie das Recht auf Beschwerde bei einer Aufsichtsbehörde wahrnehmen.

<b>Aufsichtsbehörde für die Einhaltung datenschutzrechtlicher Bestimmungen in Österreich:</b>

Österreichische Datenschutzbehörde<br>Wickenburggasse 8-10<br>1080 Wien<br>Tel.: +43 (1) 53115-202525<br>Fax: +43 (1) 53115-202690<br>E-Mail: <a href="mailto:dsb@dsb.gv.at">dsb@dsb.gv.at</a><br>Web: <a href="http://www.dsb.gv.at">http://www.dsb.gv.at/</a>

# Einbindung von Diensten und Inhalten Dritter

Es kann vorkommen, dass innerhalb unseres Onlineangebotes Inhalte Dritter, wie zum Beispiel Videos von YouTube, Kartenmaterial von Google-Maps, RSS-Feeds oder Grafiken von anderen Webseiten, eingebunden werden. Dies setzt immer voraus, dass die Anbieter dieser Inhalte (nachfolgend bezeichnet als „Dritt-Anbieter") die IP-Adresse der Nutzer wahrnehmen. Denn ohne die IP-Adresse, könnten sie die Inhalte nicht an den Browser des jeweiligen Nutzers senden. Die IP-Adresse ist damit für die Darstellung dieser Inhalte erforderlich. Wir bemühen uns, nur solche Inhalte zu verwenden, deren jeweilige Anbieter die IP-Adresse lediglich zur Auslieferung der Inhalte verwenden, jedoch haben wir keinen Einfluss darauf, falls die Dritt-Anbieter die IP-Adresse z.B. für statistische Zwecke speichern.

# Sicherheit und Vertraulichkeit

Bei Supportanfragen ermöglichen wir Ihnen, die zum Zwecke der Bearbeitung Ihrer Supportanfrage erforderlichen Daten in einem dem aktuellen Stand der Technik entsprechenden Verschlüsselungsverfahren gesichert an uns zu übermitteln. Auf Wunsch übersenden wir Ihnen in besonderen Fällen (z.B., wenn Sie uns zur Bearbeitung Ihrer Supportanfrage besonders vertrauliche Daten übermitteln) zu Ihrem Schutz auch gerne eine schriftliche Verpflichtungserklärung zur Wahrung der Vertraulichkeit und zur Beachtung des Datenschutzes zu. Wenden Sie sich hierzu bei Bedarf bitte an unseren Support oder unseren Beauftragten für Datenschutz.

# Sicherstellung der Betriebssicherheit

Serverbetriebssystem, Webserver und Anwendungsprogramme erheben und speichern automatisch Informationen in sogenannten Log-Dateien und ermöglichen uns damit, Fehlverhalten von Systemen und Anwendungen sowie sicherheitsrelevante Vorfälle frühzeitig zu erkennen und entsprechende Maßnahmen einleiten zu können. Diese Protokolle enthalten u.U. auch personenbezogene Daten, wie z.B. Anmeldeinformationen, welche oft zur Eingrenzung von Fehlerzuständen nötig sind. Protokolldaten werden ausschließlich zum Zwecke der Datenschutzkontrolle, der Datensicherung oder zur Sicherung eines ordnungsgemäßen Betriebs einer Datenverarbeitungsanlage aufgezeichnet. Keinesfalls werden Protokolldaten zur Verhaltens- oder Leistungskontrolle ausgewertet.

Die Protokolldaten werden im Sinne der Datenminimierung je nach Erfordernis, spätestens aber nach sechs Monaten gelöscht, sofern keine gesetzlichen Anforderungen dem entgegenstehen.

# Remote-Unterstützung / Fernwartung / Daten- und Protokollanalyse

Für die Unterstützung der Mitarbeiter-/innen des Auftraggebers kann es sein, dass sich ein/e autorisierte/r Mitarbeiter-/in des Auftragsnehmers mittels eines Fernwartungstools auf eines oder mehrere Ihrer Systeme verbindet. Für eine ordnungsgemäße Abwicklung sind folgende Regeln festgelegt:

- Vor Beginn der Sitzung wird der Kunde darauf hingewiesen, dass der Bildschirm ab dem Zeitpunkt der Freischaltung übertragen wird und sämtliche nicht mit der Unterstützung in Zusammenhang stehenden Dokumente zu speichern und Anwendungen zu schließen sind.
- Der Fernwartungszugang ist nur nach Freischaltung durch den Mitarbeiter / die Mitarbeiterin des Auftraggebers möglich und der Kunde kann die durchgeführten Tätigkeiten mitverfolgen.
- Besondere Tätigkeiten sowie Beiziehung von dritten Parteien, wie z.B. eines Supportmitarbeiters des Herstellers, werden durch das Vier-Augen-Prinzip abgesichert.
- Eine Übertragung von Daten des Auftraggebers findet nur nach vorhergehender Zustimmung des Auftraggebers statt. Wenn gewünscht, kann vorab eine schriftliche Verpflichtungserklärung zur Wahrung der Vertraulichkeit und zur Beachtung des Datenschutzes übermittelt werden. Solche zur Fehleranalyse bzw. Fehlerbehebung zur Verfügung gestellten Daten, werden sofort nach der Verarbeitung wieder vernichtet.
- Die Protokollierung des Zugriffs (Datum, Uhrzeit, Dauer) erfolgt in der Fernwartungssoftware.
- Im CRM-System des Auftragnehmers werden die durchgeführten Arbeiten erfasst und mit Informationen über Datum und Uhrzeit, Dauer und Name des durchführenden Mitarbeiters bzw. der Mitarbeiterin protokolliert.
- Eine Aufzeichnung von Sitzungen wird nicht durchgeführt.

# Datenerhebung und -speicherung Website

Beim Aufruf unseres Internetauftritts wird eine Verbindung mit unserem Server hergestellt. Erfasst und gespeichert werden dabei die Zugriffspfade der Seiten, der Zeitpunkt der Verbindungsherstellung sowie Ihre derzeitige IP-Adresse zur Abwehr von Angriffen sowie zur Erkennung von Störungen und Problemen. Während Ihres Besuchs auf unseren Internetseiten können Daten („Cookies") auf Ihrem Computer gespeichert werden, die Ihnen die Nutzung unseres Angebots erleichtern. Wir verwenden diese Daten weder um Sie zu identifizieren noch um mit Ihnen in Kontakt zu treten.

Unsere Website benutzt derzeit keine Cookies.

# Verwendung von Cookies

Cookies sind kleine Dateien, die es ermöglichen, auf dem Zugriffsgerät der Nutzer (PC, Smartphone o.ä.) spezifische, auf das Gerät bezogene Informationen zu speichern. Sie dienen zum einem der Benutzerfreundlichkeit von Webseiten und damit den Nutzern (z.B. Speicherung des Warenkorbes während des Bestellvorganges). Zum anderen dienen sie dazu, die statistischen Daten der Webseitennutzung zu erfassen und sie zwecks Verbesserung des Angebotes analysieren zu können. Als Nutzer können Sie auf den Einsatz der Cookies Einfluss nehmen. Die meisten Browser verfügen über eine Option, mit der das Speichern von Cookies eingeschränkt oder komplett verhindert wird. Allerdings wird darauf hingewiesen, dass die Nutzung und insbesondere der Nutzungskomfort ohne Cookies eingeschränkt werden.

Sie können viele Online-Anzeigen-Cookies von Unternehmen über die US-amerikanische Seite<br><a href="http://www.aboutads.info/choices/">http://www.aboutads.info/choices/</a> oder die EU-Seite<br><a href="http://www.youronlinechoices.com/uk/your-ad-choices/">http://www.youronlinechoices.com/uk/your-ad-choices/</a> verwalten.

Eine deutschsprachige Alternative finden Sie hier:<br><a href="http://www.meine-cookies.org/cookies_verwalten/praeferenzmanager-beta.html">http://www.meine-cookies.org/cookies_verwalten/praeferenzmanager-beta.html</a>

# Verwendung von Webanalyse-Tools

Wir möchten unsere Dienste ständig verbessern, auf dem aktuellsten Stand der Technik halten und Ihnen ein sicheres, reibungsloses, effizientes und persönliches Nutzer-Erlebnis bieten. Wir werten zu diesem Zweck nach Maßgabe der folgenden Punkte allgemeine Informationen wie z.B. die Anzahl und Dauer der Aufrufe unserer Internetseiten und die hierzu verwendeten Internet-Browser aus.

Unsere Website benutzt derzeit keine Webanalyse-Tools.

# Änderung der Datenschutzerklärung

Bitte beachten Sie, dass diese Datenschutzhinweise jederzeit unter Beachtung der geltenden Datenschutzvorschriften geändert werden können. Es gilt immer die zum Zeitpunkt Ihres Besuchs abrufbare Fassung.

Falls Sie noch Fragen haben, können Sie uns gerne unter folgender Adresse kontaktieren:

@CONTACT

Stand: Mai 2018
'''


def render(src):
    out, items = [], []
    def flush():
        if items:
            out.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'); items.clear()
    for blk in src.replace('@CONTACT', CONTACT).strip().split('\n\n'):
        lines = blk.split('\n')
        if all(l.startswith('- ') for l in lines):
            items.extend(l[2:] for l in lines)
            continue
        flush()
        if blk.startswith('## '): out.append(f'<h3>{blk[3:]}</h3>')
        elif blk.startswith('# '): out.append(f'<h2>{blk[2:]}</h2>')
        else: out.append(f'<p>{blk}</p>')
    flush()
    return '\n'.join(out)
