exec(open('/tmp/claude-0/s/128741010367/scratchpad/wb/build.py').read())
A='#5b6e52'; T='#f0f1ef'; FOOT='@aufwaertsblick · Grenzen ohne Schuld'
d=pymupdf.open(SRC+'grenzen.pdf')
SICHER='<b>Wichtig für deine Sicherheit:</b> Die Sätze und der Gesprächsplan sind für Beziehungen gedacht, in denen ein Nein zwar unangenehm, aber nicht gefährlich ist. Wenn du Angst vor der Reaktion einer Person hast – weil sie dich bedroht, kontrolliert, einschüchtert oder schon einmal gewalttätig war –, plane bitte kein Grenzgespräch allein. Sprich zuerst mit einer Beratungsstelle, zum Beispiel dem Hilfetelefon „Gewalt gegen Frauen“ 116 016 oder dem Hilfetelefon „Gewalt an Männern“ 0800 123 99 00 (beide kostenlos und anonym).'

# S. 2: Sicherheitskasten
box(d[1],(57,632,538,722),SICHER,A,T,size=9.2,white_under=False)

# S. 6 (Tag 2): Fawn als Praxisbegriff kennzeichnen
redact_lines(d[5],(56,217,539,266))
html(d[5],pymupdf.Rect(56.7,216.5,538,276),'Viele Menschen haben früh gelernt: Lieb sein sichert Zuwendung. In Ratgebern und Beratung spricht man von „People Pleasing“ oder der Fawn-Reaktion (ein Begriff aus der Praxis, keine Diagnose): sich anpassen, um Konflikte zu vermeiden. Das war einmal klug. Heute darfst du neu entscheiden.',size=10,lh=1.42)

# S. 9 (Tag 5): Verweis auf die Nein-Leiter
box(d[8],(57,612,538,652),'<b>Welches Nein?</b> Nimm eine Stufe um 30 von deiner Nein-Leiter (Seite 4a). Klein anfangen ist kein Kneifen, sondern Training.',A,T)

# S. 16a (vor dem Gesprächsplan): Sicherheit + ausgefülltes Beispiel
p=new_page(d,16,A,'Werkzeug · Bevor du planst','Ein Beispiel für den Gesprächsplan',FOOT,'16a')
y=132
box(p,(57,y,538,y+92),SICHER,A,T,size=9.2,white_under=False)
y+=108
y=flow(p,y,'<p>So könnte ein ausgefüllter Plan nach dem DESC-Modell aussehen. Die Situation ist ausgedacht, die Struktur kannst du direkt übernehmen.</p>')
y=rows(p,y+4,[
 ['<b>1. Beschreiben</b>','„Wenn du mich nach 21 Uhr wegen der Arbeit anrufst …“'],
 ['<b>2. Ausdrücken</b>','„… fühle ich mich gehetzt, weil mir meine Abende mit der Familie wichtig sind.“'],
 ['<b>3. Wunsch</b>','„Ich wünsche mir, dass wir Dienstliches bis 18 Uhr klären. Für echte Notfälle bin ich per SMS erreichbar.“'],
 ['<b>4. Folge</b>','„Wenn es trotzdem passiert, gehe ich abends nicht mehr ans Telefon und melde mich am nächsten Morgen.“'],
 ['<b>Wann und wo</b>','Montag nach der Teambesprechung, unter vier Augen, nicht zwischen Tür und Angel.'],
 ['<b>Erster Satz</b>','„Hast du fünf Minuten? Mir ist etwas wichtig, das unsere Abende betrifft.“'],
],A,head=['Schritt','Beispiel'],split=160)
box(p,(57,y+10,538,y+60),'<b>Die andere Hälfte der Selbstbehauptung:</b> um etwas bitten. „Kannst du heute den Einkauf übernehmen? Ich bin erschöpft.“ Eine klare Bitte ist kein Fordern. Sie gibt dem anderen die Chance, dir zu helfen.',A,T,white_under=False)

# S. 4a (nach der Landkarte): Nein-Leiter
p=new_page(d,4,A,'Deine Nein-Leiter','Vom kleinen zum großen Nein',FOOT,'4a')
y=flow(p,132,'<p>Grenzen wachsen Stufe für Stufe, wie bei jedem Training. Schreib acht Situationen auf, vom leichten bis zum schweren Nein. Gib jeder eine Zahl für die Anspannung von 0 (ganz leicht) bis 100 (sehr schwer). <b>Starte bei einer Stufe um 30.</b> Geh erst weiter, wenn sie sich zweimal gut angefühlt hat.</p>')
y=rows(p,y+4,[
 ['<span style="color:#6e6e73">Beispiel · 10</span>','Den Kassenbon nicht mitnehmen, obwohl die Verkäuferin ihn hinhält.'],
 ['<span style="color:#6e6e73">Beispiel · 30</span>','Einer Kollegin sagen: „Heute schaffe ich das nicht mehr, morgen gern.“'],
 ['<span style="color:#6e6e73">Beispiel · 60</span>','Der Freundin absagen, ohne eine Ausrede zu erfinden.'],
 ['<span style="color:#6e6e73">Beispiel · 90</span>','Der Familie sagen, dass ich Weihnachten nur einen Tag komme.'],
],A,head=['Stufe','So könnte es aussehen'],split=150)
y+=14
y=flow(p,y,'<b>Meine Leiter</b>',size=10.5)
for i in range(8,0,-1):
    y+=6
    p.draw_rect(pymupdf.Rect(57,y,79,y+22),color=hx(A),fill=None,width=0.8)
    html(p,pymupdf.Rect(57,y+5,79,y+20),f'<div style="text-align:center;color:{A};font-weight:bold">{i}</div>',size=9,lh=1.2)
    p.draw_rect(pymupdf.Rect(90,y+21,470,y+21.7),color=None,fill=hx('#cfccc7'))
    p.draw_rect(pymupdf.Rect(482,y+21,538,y+21.7),color=None,fill=hx('#cfccc7'))
    html(p,pymupdf.Rect(482,y+3,538,y+14),'<span style="color:#6e6e73">0–100</span>',size=7,lh=1.2)
    y+=24
box(p,(57,y+12,538,y+50),'Stufe 8 ganz oben, Stufe 1 ganz unten. Die Tage 5 bis 10 greifen immer wieder auf deine Leiter zurück.',A,T,white_under=False)

d.subset_fonts(); d.save(OUT+'AufwaertsBlick_Workbook_Grenzen-ohne-Schuld_v3.pdf',garbage=3,deflate=True)
print('ok',len(d))
