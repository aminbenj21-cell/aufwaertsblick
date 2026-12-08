exec(open('/tmp/claude-0/s/128741010367/scratchpad/wb/build.py').read())
A='#a0674b'; T='#f6f1ee'; FOOT='@aufwaertsblick · Leiser Kritiker'
d=pymupdf.open(SRC+'kritiker.pdf')

# Tag 3 (S. 6): Hinweis zum Aufhören
box(d[5],(57,612,538,668),'<b>Wenn alte Erinnerungen hochkommen:</b> Du darfst jederzeit aufhören. Schreib nur so viel, wie sich gerade gut anfühlt, und mach morgen mit Tag 4 weiter. Wird es sehr schwer, sprich mit einem vertrauten Menschen oder ruf die TelefonSeelsorge an (0800 111 0 111).',A,T)

# Tag 4 (S. 7): Quelle korrekt wiedergeben
redact_lines(d[6],(56,217,539,266))
html(d[6],pymupdf.Rect(56.7,216.5,538,276),'Studien zu Selbstgesprächen (Kross u. a., 2014) zeigen: Wer in schweren Momenten mit sich in der zweiten oder dritten Person spricht („Du schaffst das, Anna“ statt „Ich schaffe das“), bleibt oft ruhiger. Einen ähnlichen Abstand nutzt man in der Beratung, wenn der Kritiker einen Namen bekommt: Er wird zu <i>einer</i> Stimme in dir, nicht zur Wahrheit über dich.',size=10,lh=1.42)

# Tag 12 (S. 15): Glaubwürdigkeits-Check und Brückensätze
box(d[14],(57,720,538,790),'<b>Glaubst du den Satz?</b> Gib jedem Satz eine Zahl von 0 bis 10. Liegt er unter 4, mach ihn kleiner – als <b>Brückensatz</b>: statt „Ich bin wertvoll“ zum Beispiel „Ich lerne gerade, dass mein Wert nicht von heute abhängt.“ Ein Satz, den du dir zu 5 von 10 glaubst, hilft mehr als einer, gegen den sich alles in dir sträubt.',A,T,size=9.4,white_under=False)

# Tag 13 (S. 16): Widerstand
box(d[15],(57,560,538,612),'<b>Wenn sich Widerstand meldet</b> („Das stimmt doch gar nicht“): Geh zurück zu einem Brückensatz von Tag 12. Ungewohnt ist normal. Gegen einen Satz anzukämpfen ist ein Zeichen, dass er noch zu groß ist.',A,T)

# Neue Seite 3a: So könnte es aussehen (ausgefüllte Beispiele, eins pro Etappe)
p=new_page(d,3,A,'Beispiel · So könnte es aussehen','So könnte ein ausgefüllter Tag aussehen',FOOT,'3a')
y=flow(p,132,'<p>Viele bleiben an leeren Feldern hängen: „Mache ich das richtig?“ Hier siehst du, wie Einträge aussehen können. Deine dürfen kürzer, länger oder ganz anders sein. Es gibt kein Richtig oder Falsch.</p>')
y=rows(p,y+6,[
 ['<b>Erkennen</b><br/><span style="color:#6e6e73">Tag 2</span>','<b>Situation:</b> Meeting, mein Vorschlag wurde übergangen.<br/><b>Er sagt:</b> „Siehst du, du hast nichts Wichtiges zu sagen.“<br/><b>Danach:</b> den Rest der Sitzung geschwiegen.<br/><b>Von früher:</b> Ja, aus der Schule, beim Melden.'],
 ['<b>Verstehen</b><br/><span style="color:#6e6e73">Tag 5</span>','<b>Kritiker-Satz:</b> „Mach dich nicht wichtig.“<br/><b>Wovor will er mich schützen?</b> Davor, ausgelacht zu werden.<br/><b>Was braucht dieser Anteil?</b> Sicherheit.<br/><b>Schutz ohne Kleinmachen:</b> Ich bespreche meinen Vorschlag vorher mit einer Kollegin, dann bin ich nicht allein damit.'],
 ['<b>Antworten</b><br/><span style="color:#6e6e73">Tag 8</span>','<b>Kritiker:</b> „Das war wieder peinlich.“<br/><b>Fürsorge antwortet:</b> „Es war ungewohnt, nicht peinlich. Ich habe etwas gesagt, das mir wichtig war. Das darf sich wackelig anfühlen.“'],
 ['<b>Neu sprechen</b><br/><span style="color:#6e6e73">Tag 12</span>','<b>Großer Satz:</b> „Ich bin wertvoll.“ Glaube: 2 von 10.<br/><b>Brückensatz:</b> „Ich übe gerade, mich nicht an einem schlechten Tag zu messen.“ Glaube: 6 von 10.'],
],A,head=['Etappe','Beispiel (ausgedacht, zur Orientierung)'])
box(p,(57,y+10,538,y+62),'<b>Tipp:</b> Halbe Sätze und Stichworte reichen. Wichtig ist nur, dass du die Stimme des Kritikers und deine eigene Antwort auseinanderhältst.',A,T,white_under=False)
d.subset_fonts(); d.save(OUT+'AufwaertsBlick_Workbook_Leiser-Kritiker_v3.pdf',garbage=3,deflate=True)
print('ok',len(d))
