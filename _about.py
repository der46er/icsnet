import re
"""About-us content. German = verbatim from https://www.icsnet.at/navigation/ueberuns.htm (checked 2026-12-09), English = translation.
render(lang) returns the page parts as HTML so _build.py can lay both languages in the same cell (no shift when switching)."""

# every list item is a string, or (parent, [children])
DE = dict(
    h1='Über uns', toc_label='Inhalt dieser Seite', jump='Springe zu',
    toc=[('ics', 'ICS - in eigener Sache'), ('data', 'Persönliche Daten'), ('intent', 'Intentionen'), ('comp', 'Unsere Kompetenz'),
         ('what', 'Was wir für Sie tun'), ('svc', 'Dienstleistung'), ('retail', 'Fachhandel'), ('know', 'KNOW-HOW')],
    ics_h='ICS - in eigener Sache',
    ics=['Die Firma <b>ICS</b> (<b>I</b>nnovative <b>C</b>omputer <b>S</b>ysteme) wurde im Jahre <b>1989</b> mit der Zielsetzung gegründet, <b>technisch anspruchsvolle Hard- und/oder Softwarelösungen am PC-Sektor</b> zu vermarkten.',
         'Durch <b>Kooperation</b> mit führenden Herstellern der Branche, sowie konsequente <b>Schulung und Weiterbildung</b> konnte von Beginn an eine stetige, dem jeweiligen Stand der Technik entsprechende <b>Weiterentwicklung</b> des <b>Leistungsspektrums</b>, der <b>Produktpalette</b> und des dazugehörigen <b>Know-Hows</b>, erreicht werden.',
         '<b>ICS</b> war und ist bemüht, in jedem Einzelfall, ein <b>Höchstmaß</b> an <b>technischer Kompetenz</b> und <b>Flexibilität</b>, sowie <b>Sorgfalt</b> und <b>persönlichem Engagement</b> für <b>Ihre spezifische Aufgabenstellung</b> aufzuwenden.',
         'Die Entwicklung führte demzufolge vom <b>Einzelplatz-PC</b> über <b>Single-LANs</b> bis hin zur <b>unternehmensweiten Vernetzung bzw. Kommunikation</b>.',
         'Im Sinne dieser <b>Grundsätze</b> verstehen wir insgesamt unser <b>unternehmerisches Handeln</b> und würden uns freuen, <b>Sie</b> als Interessenten, Kunden bzw. Kooperationspartner gewinnen zu können!'],
    data_h='Unsere persönlichen Daten', mail='E-Mail', since='Im Unternehmen seit', special='Spezialbereiche',
    people=[('martin-crop.jpg', 'Ing. Martin Außerwöger', 'Martin Außerwöger',
             ['Alleininhaber des Unternehmens (nicht protokolliertes Einzelunternehmen)', 'Absolvent der HTL f. Nachrichtentechnik in Linz / Leonding; Technischer Leiter', 'Im Unternehmen seit 1.4.1995'],
             'Windows Server und Client Betriebssysteme + BackOffice, Hard- / Softwarekonfiguration, Internet, Service, VB-Programmierung, Anwender-Support, Produkttests, Kommunikations- und Sicherheitssysteme für Internet- bzw. Standortverbindungen, Telefonanlagen',
             'm.ausserwoeger@icsnet.at'),
            ('andreas-crop.jpg', 'Andreas Ausserwöger', 'Andreas Ausserwöger',
             ['Techniker', 'Abgeschlossene Lehre als EDV-Techniker', 'Im Unternehmen seit 1.7.2007'],
             'Windows Server und Client Betriebssysteme + BackOffice, Hard- / Softwarekonfiguration, Implementierung, TroubleShooting, Pilotinstallationen, Produkttests',
             'a.ausserwoeger@icsnet.at'),
            ('josef-crop.jpg', 'Ing. Josef Außerwöger', 'Josef Außerwöger',
             ['Firmengründer (1989)', 'Absolvent der HTL f. Maschinenbau in Linz', '13 Jahre Industrieerfahrung als Entw. Ingenieur f. Zerstörungsfreie Prüfungen und Qual. Sicherung'],
             'Server Produkte, System-Engineering, fehlertolerante Hardware, Kommunikationskonzepte, Risikoanalysen, Router-Technologie; Softwarestrukturplanung',
             'j.ausserwoeger@icsnet.at')],
    intent_h='Unsere Intentionen',
    intent=['Aufgabenspezifisches Engineering u. Anwenderberatung', 'individuelle, persönliche Betreuung von der Problemstellung bis zur Lösung', 'Komplettlösungen aus einer Hand und mit klarer Verantwortung'],
    comp_h='Wo wir Kompetenz beweisen wollen', comp_p='Anspruchsvolle Konzepte / Lösungen in den Bereichen',
    comp=['PC-Hard- u. Software / EDV-Infrastruktur (strukturierte Verkabelung)', 'lokale u. unternehmensweite Netzwerke / fehlertolerante Server-Systeme', 'Kommunikation / Internet / Messaging'],
    what_h='Was wir konkret für Sie tun können',
    svc_h='Dienstleistung',
    svc=[('Projekt-Engineering', ['Problemanalyse / Systemplanung / Konzeption', 'Pflichtenhefterstellung', 'Projektrealisierung u. -abnahme']),
         'Erprobung, Installation, Inbetriebnahme', 'Kundenbetreuung, -beratung, -schulung', 'Systemservice / Störungsbehebung', 'Kundenberatung bei Reklamationen',
         'Risikoanalysen / Störfallsimulation u. -training', 'Planung, Installation, Abnahme von strukturierten Verkabelungssystemen',
         ('Kommunikationslösungen', ['Wählmodem / ISDN', 'Remote-PC / Remote-LAN, Server-to-Server Kommunikation (Router, Access-Server)', 'Messaging Systeme', 'Internet (aktiv / passiv)']),
         'SQL-Datenbankkonzeption u. Management', 'Client-Server-Lösungen'],
    retail_h='Fachhandel',
    retail=["Marken-PC's u. Serversysteme führender Hersteller", 'kundenspezifische Konfiguration von fehlertoleranten Serversystemen', 'Hardwarekomponenten u. Peripherie verschiedenster Hersteller',
            'Netzwerk- u. Verkabelungskomponenten', 'Qualitätszubehör bzw. Systemerweiterungen', 'Kommunikations-Hardware', 'Netzwerkbetriebssysteme', 'Kommunikations-Software',
            'Standard-Software', 'Internet-Software', ('Sicherheitssysteme', ['UPS', 'Backup Hard- u. Software', 'Firewall, Viruswall, VPN Hard- u. Software'])],
    know_h='Spezifisches KNOW-HOW',
    know=[('Windows Server und Client Betriebssysteme', ['Installation / Konfiguration', 'Optimierung der Betriebsparameter', 'Fehleranalyse / -behebung']),
          ('MS BackOffice Produkte', ['Exchange Server + Frontend', 'Internet Information Server + Tools', 'SQL-Server']),
          ('Kommunikations- und Sicherheitssysteme', ['Anwenderberatung / Systemanalyse', 'Installation / Konfiguration', 'Fehleranalyse / -behebung', 'Internet- bzw. Standortverbindungen',
                                                      'Backup / Schutz der Backup Systeme / automatische Restore-Tests', 'Firewall / Viruswall / VPN', 'Telefonanlagen für KMU']),
          ('Analyse / Dokumentation bestehender Systeme', ['Herstück-Komponenten', 'Ersatzteil-Listen', 'Environment (Serverraum, Stromversorgung)']),
          ('Netzwerkplanung / -management', ['Ablage- u. Archivierungsorganisation', 'Installationskonzeption (z.B. logische Laufwerke, Verz. Strukturen)', 'Betriebs- u. Notfallkonzepte (z.B. Backup-Zyklen)']),
          ('Netzwerkverkabelung', ['Planung', 'Ausführung / Projektkoordination', 'Abnahme / Messung', 'Fehleranalyse']),
          ('vorbeugendes Krisenmanagement / Störfallsimulation an Netzwerksystemen', ['Risikoanalysen am Gesamt- bzw. an Teilsystemen', 'Erstellung von Störfallszenarien', 'Operator-Training für effiziente Störfallvorbeugung bzw. -behebung'])],
)

EN = dict(
    h1='About us', toc_label='On this page', jump='Jump to',
    toc=[('ics', 'ICS – in our own words'), ('data', 'Personal details'), ('intent', 'Our intentions'), ('comp', 'Our competence'),
         ('what', 'What we can do for you'), ('svc', 'Services'), ('retail', 'Specialist retail'), ('know', 'KNOW-HOW')],
    ics_h='ICS – in our own words',
    ics=['The company <b>ICS</b> (<b>I</b>nnovative <b>C</b>omputer <b>S</b>ystems) was founded in <b>1989</b> with the aim of marketing <b>technically demanding hardware and/or software solutions in the PC sector</b>.',
         'Through <b>cooperation</b> with leading manufacturers in the industry, and consistent <b>training and further education</b>, we have been able from the very beginning to achieve a steady <b>further development</b>, in line with the current state of the art, of our <b>range of services</b>, our <b>product range</b> and the associated <b>know-how</b>.',
         '<b>ICS</b> has always striven, and still strives, to put a <b>maximum</b> of <b>technical competence</b> and <b>flexibility</b>, as well as <b>care</b> and <b>personal commitment</b>, into <b>your specific task</b> in every single case.',
         'As a result, our development has led from the <b>stand-alone PC</b> through <b>single LANs</b> to <b>company-wide networking and communication</b>.',
         'In the spirit of these <b>principles</b> we understand all of our <b>business conduct</b>, and we would be delighted to win <b>you</b> as a prospect, customer or cooperation partner!'],
    data_h='Our personal details', mail='E-mail', since='With the company since', special='Specialist areas',
    people=[('martin-crop.jpg', 'Ing. Martin Außerwöger', 'Martin Außerwöger',
             ['Sole owner of the company (unregistered sole proprietorship)', 'Graduate of the HTL for telecommunications engineering in Linz / Leonding; technical director', 'With the company since 1 April 1995'],
             'Windows server and client operating systems + BackOffice, hardware / software configuration, internet, service, VB programming, user support, product tests, communication and security systems for internet and site connections, phone systems',
             'm.ausserwoeger@icsnet.at'),
            ('andreas-crop.jpg', 'Andreas Ausserwöger', 'Andreas Ausserwöger',
             ['Technician', 'Completed apprenticeship as an IT technician', 'With the company since 1 July 2007'],
             'Windows server and client operating systems + BackOffice, hardware / software configuration, implementation, troubleshooting, pilot installations, product tests',
             'a.ausserwoeger@icsnet.at'),
            ('josef-crop.jpg', 'Ing. Josef Außerwöger', 'Josef Außerwöger',
             ['Company founder (1989)', 'Graduate of the HTL for mechanical engineering in Linz', '13 years of industrial experience as a development engineer for non-destructive testing and quality assurance'],
             'Server products, system engineering, fault-tolerant hardware, communication concepts, risk analyses, router technology; software structure planning',
             'j.ausserwoeger@icsnet.at')],
    intent_h='Our intentions',
    intent=['Task-specific engineering and user consulting', 'individual, personal support from the problem statement to the solution', 'Complete solutions from a single source with clear responsibility'],
    comp_h='Where we want to prove our competence', comp_p='Demanding concepts / solutions in the areas of',
    comp=['PC hardware and software / IT infrastructure (structured cabling)', 'local and company-wide networks / fault-tolerant server systems', 'Communication / internet / messaging'],
    what_h='What we can do for you in concrete terms',
    svc_h='Services',
    svc=[('Project engineering', ['Problem analysis / system planning / design', 'Drawing up of specifications', 'Project realisation and acceptance']),
         'Testing, installation, commissioning', 'Customer support, consulting, training', 'System service / troubleshooting', 'Customer advice on complaints',
         'Risk analyses / incident simulation and training', 'Planning, installation, acceptance of structured cabling systems',
         ('Communication solutions', ['Dial-up modem / ISDN', 'Remote PC / remote LAN, server-to-server communication (routers, access servers)', 'Messaging systems', 'Internet (active / passive)']),
         'SQL database design and management', 'Client-server solutions'],
    retail_h='Specialist retail',
    retail=['Brand-name PCs and server systems from leading manufacturers', 'Customer-specific configuration of fault-tolerant server systems', 'Hardware components and peripherals from a wide range of manufacturers',
            'Network and cabling components', 'Quality accessories and system extensions', 'Communication hardware', 'Network operating systems', 'Communication software',
            'Standard software', 'Internet software', ('Security systems', ['UPS', 'Backup hardware and software', 'Firewall, viruswall, VPN hardware and software'])],
    know_h='Specific KNOW-HOW',
    know=[('Windows server and client operating systems', ['Installation / configuration', 'Optimisation of operating parameters', 'Error analysis / troubleshooting']),
          ('MS BackOffice products', ['Exchange Server + front end', 'Internet Information Server + tools', 'SQL Server']),
          ('Communication and security systems', ['User consulting / system analysis', 'Installation / configuration', 'Error analysis / troubleshooting', 'Internet and site connections',
                                                  'Backup / protection of the backup systems / automatic restore tests', 'Firewall / viruswall / VPN', 'Phone systems for SMEs']),
          ('Analysis / documentation of existing systems', ['Component lists', 'Spare-parts lists', 'Environment (server room, power supply)']),
          ('Network planning / management', ['Filing and archiving organisation', 'Installation concept (e.g. logical drives, directory structures)', 'Operating and emergency concepts (e.g. backup cycles)']),
          ('Network cabling', ['Planning', 'Execution / project coordination', 'Acceptance / measurement', 'Error analysis']),
          ('Preventive crisis management / incident simulation on network systems', ['Risk analyses of the whole system or of parts of it', 'Creation of incident scenarios', 'Operator training for efficient incident prevention and resolution'])],
)


EXP = True
MAIL = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'


def _ul(items, cls=''):
    li = ''.join(f'<li><b>{i[0]}</b>{_ul(i[1])}</li>' if isinstance(i, tuple) else f'<li>{i}</li>' for i in items)
    return f'<ul{" class=" + cls if cls else ""}>{li}</ul>'


def render(lang):
    d = DE if lang == 'de' else EN
    o = EN if lang == 'de' else DE
    T = lambda x, y: f'<div class="twin"><div>{x}</div><div aria-hidden="true" inert>{y}</div></div>'
    def parts(dd, p):
        f, n, alt, lines, spec, m = p
        yr = re.search(r'(19|20)\d\d', ' '.join(lines)).group(0)
        return (f'<p class="since">{dd["since"]} {yr}</p>' + (f'<p class="pm">{dd["mail"]}: <a href="mailto:{m}">{m}</a></p>' if EXP else ''), _ul(lines), f'<p class="sp"><b>{dd["special"]}:</b></p>',
                _ul(re.split(r'[,;] ', spec)), f'<a class="btn-mail" href="mailto:{m}">{dd["mail"]}: {m}</a>')
    cards = ''
    for pc, po in zip(d['people'], o['people']):
        a1, b1, c1, e1, g1 = parts(d, pc); a2, b2, c2, e2, g2 = parts(o, po)
        cards += (f'<article class="person"><div class="ph"><img src="../img/{pc[0]}" alt="{pc[1]}" width="120" height="120" loading="lazy"><div><h3>{pc[2]}</h3>{T(a1, a2)}</div></div>'
                  + T(b1, b2) + T(c1, c2) + T(e1, e2) + ('' if EXP else T(g1, g2))
                  + '</article>')
    people = cards
    return dict(
        jump_l=d['jump'],
        toc=''.join(f'<a href="#{k}">{t}</a>' for k, t in d['toc']),
        ics=f'<h2>{d["ics_h"]}</h2><div class="prose">' + ''.join(f'<p>{p}</p>' for p in d['ics']) + '</div>',
        data=f'<div class="twin"><div><h2>{d["data_h"]}</h2></div><div aria-hidden="true" inert><h2>{o["data_h"]}</h2></div></div><div class="team{" exp" if EXP else ""}">{people}</div>',
        intent=f'<h2>{d["intent_h"]}</h2>' + _ul(d['intent'], 'tl'),
        comp=f'<h2>{d["comp_h"]}</h2><p class="lead">{d["comp_p"]}</p>' + _ul(d['comp'], 'tl'),
        what=f'<h2>{d["what_h"]}</h2>',
        svc=f'<h3>{d["svc_h"]}</h3>' + _ul(d['svc'], 'nl'),
        retail=f'<h3>{d["retail_h"]}</h3>' + _ul(d['retail'], 'nl'),
        know=f'<h3>{d["know_h"]}</h3>' + _ul(d['know'], 'nl'),
    )
