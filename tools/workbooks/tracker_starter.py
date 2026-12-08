exec(open('/tmp/claude-0/s/128741010367/scratchpad/wb/build.py').read())
import re
# ---------- Tracker ohne Jahreszahl ----------
A='#3e5c78'; T='#eef1f4'
d=pymupdf.open(SRC+'tracker.pdf')
def strip_year(txt,i,c):
    # Ziffern von 2027/2028 samt Leerzeichen davor entfernen (normal und gesperrt geschrieben)
    flat=txt.replace(' ','')
    for m in re.finditer(r'(2 ?0 ?2 ?[78])',txt):
        if m.start()-1<=i<m.end(): return True
    return False
for pn in range(len(d)):
    pg=d[pn]
    if pn==18: continue
    redact_chars(pg,strip_year)
# Titelseite: "Tracker 2027" -> "Tracker" (Jahr entfernt), Untertitel bleibt
pg=d[0]
r=pg.search_for('19 Seiten')[0]
pg.add_redact_annot(r,fill=False);pg.apply_redactions(images=0,graphics=0)
html(pg,pymupdf.Rect(r.x0-8,r.y0-1.6,r.x1+8,r.y1+4),'<div style="text-align:center;color:#18181a;letter-spacing:0.3pt">20 Seiten</div>',size=8.4,lh=1.2)
# Seite 2: Grammatik
pg=d[1]
for r in pg.search_for('Es ersetzt'):
    pg.add_redact_annot(r,fill=False)
pg.apply_redactions(images=0,graphics=0)
r=d[1].search_for('Selbstreflexion.')[0]
html(d[1],pymupdf.Rect(r.x1+1.2,r.y0-1.0,r.x1+60,r.y1+3),'Er ersetzt',size=9.0,lh=1.2)
# Seite 19: Jahresrückblick + Impressum
pg=d[18]
redact_chars(pg,lambda t,i,c: ('Gewohnheits-Tracker' in t and strip_year(t,i,c)))
redact_lines(pg,(56,88,540,117))
html(pg,pymupdf.Rect(56.7,88,540,120),'<span style="font-family:T;font-weight:bold">Was du dieses Jahr geschafft hast</span>',size=21,lh=1.2)
redact_lines(pg,(68,410,300,427))
html(pg,pymupdf.Rect(68.9,410.5,400,427),'<b>Was ich mir fürs nächste Jahr erlaube:</b>',size=10.5,lh=1.2)
redact_lines(pg,(72,562,530,620))
html(pg,pymupdf.Rect(74,563,528,622),'Zitat auf der Titelseite aus „Trotz allem – aufwärts“ (Selbstcoaching-Buch von AufwärtsBlick); der Hinweis auf das Buch ist Eigenwerbung. © AufwärtsBlick 2026. Nur zur persönlichen Nutzung, Weitergabe der Datei nicht gestattet. Bonus im Paket „Leiser Kritiker + Grenzen ohne Schuld“.',size=8.2,lh=1.45,extra='*{color:#3a3a3d}')
# Neue Seite 2a: Gewohnheiten aus deinen Workbooks
p=new_page(d,2,A,'Ideen aus deinen Workbooks','Gewohnheiten, die zu den Heften passen',' @aufwaertsblick · Gewohnheits-Tracker','2a')
y=flow(p,132,'<p>Der Tracker ist für jedes Jahr gedacht: Trag oben einfach Monat und Jahr ein. Wenn du mit den Workbooks arbeitest, passen diese kleinen Gewohnheiten gut dazu:</p>')
y=rows(p,y+4,[
 ['<b>1 Zeile Kritiker-Tagebuch</b>','Abends ein Auslöser und wie laut der Kritiker war (Leiser Kritiker, Seite 19).'],
 ['<b>Selbstmitgefühls-Pause</b>','Einmal am Tag, wenn es schwer wird: wahrnehmen, verbinden, freundlich sein (Leiser Kritiker, Seite 21).'],
 ['<b>Ein Brückensatz</b>','Morgens deinen Satz von Tag 12 einmal laut sagen.'],
 ['<b>Ein kleines Nein pro Woche</b>','Eine Stufe von deiner Nein-Leiter (Grenzen ohne Schuld, Seite 4a).'],
 ['<b>Eine Bitte äußern</b>','Einmal pro Woche um etwas bitten, statt alles allein zu machen.'],
 ['<b>Grenz-Protokoll</b>','Eine Zeile: Wo wurde heute meine Grenze berührt? (Grenzen ohne Schuld, Seite 18).'],
],A,head=['Gewohnheit','So geht es'],split=190)
box(p,(57,y+12,538,y+52),'Wähle höchstens drei davon. Kleine Gewohnheiten, die du wirklich machst, wirken mehr als viele, die du nur planst.',A,T,white_under=False)
d.set_metadata({**d.metadata,'title':'Gewohnheits-Tracker – AufwärtsBlick'})
d.subset_fonts(); d.save(OUT+'AufwaertsBlick_Bonus_Gewohnheits-Tracker_v3.pdf',garbage=3,deflate=True)
print('tracker',len(d))

# ---------- Starter-Set: Wegweiser ----------
A='#b8612a'; T='#f8f0eb'
d=pymupdf.open(SRC+'starter.pdf')
p=new_page(d,10,A,'Deine Auswertung · Wie geht es weiter?','Was dein Mini-Check dir sagt','@aufwaertsblick · 7 Tage Selbstwert-Impulse','10a')
y=flow(p,132,'<p>Schau dir deinen Mini-Check auf Seite 3 an. Welche Aussage hat sich am wenigsten bewegt oder liegt noch unter 5? Dort lohnt es sich weiterzumachen. Das ist kein Urteil, sondern ein Wegweiser.</p>')
y=rows(p,y+4,[
 ['<b>„Ich spreche freundlich mit mir …“</b> oder <b>„Ich weiß, was ich meinem Kritiker antworten kann“</b> ist niedrig','Dein innerer Kritiker hat noch viel Raum. Das Workbook <b>„Leiser Kritiker“</b> führt dich in 14 Tagen vom Erkennen bis zu neuen Sätzen, die du dir wirklich glaubst.'],
 ['<b>„Ich traue mich, auch mal Nein zu sagen“</b> oder <b>„Ich nehme mir Zeit für mich …“</b> ist niedrig','Du gibst gerade mehr, als dir guttut. Das Workbook <b>„Grenzen ohne Schuld“</b> begleitet dich in 10 Tagen vom ersten kleinen Nein bis zum schwierigen Gespräch.'],
 ['<b>Alle Werte sind gestiegen</b>','Schön! Bleib dran: Mach Tag 1 bis 7 noch einmal mit anderen Situationen. Wiederholung macht aus Übungen Gewohnheiten.'],
],A,head=['Wenn …','… dann passt'],split=250)
box(p,(57,y+12,538,y+66),'Die Workbooks findest du auf <b>aufwaertsblick.netlify.app</b> unter „Workbooks“. Dort kannst du in jedes Heft hineinblättern, bevor du dich entscheidest. Und egal, wie du weitermachst: Schon ein Punkt mehr im Mini-Check ist ein echter Schritt.',A,T,white_under=False)
d.subset_fonts(); d.save(OUT+'AufwaertsBlick_Starter-Set_7-Tage-Selbstwert-Impulse_v4.pdf',garbage=3,deflate=True)
print('starter',len(d))
