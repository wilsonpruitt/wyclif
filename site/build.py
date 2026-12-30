"""Build the Wyclif reading site (static HTML) from chunks/dialogus/*.md and GLOSSARY.md.

    cd ~/wyclif && .venv/bin/python site/build.py        -> site/dist/

Stdlib only. Design: site/DESIGN.md. Deploy is a separate, per-deploy-approved step.
"""
import html, json, os, re, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'site', 'dist')
SITE = 'https://wyclif.wrootpress.com'
OG_DESC = 'The Latin text of the Wyclif Society edition beside a new English translation, with notes, a glossary, and the page image behind every page.'

# One entry per translated work. use(name) points the module globals below at it before each work is built.
WORKS = {
    'dialogus': dict(n=38, editor='Pollard', name='Dialogus', year='1379', offset=31,
                     plate='https://archive.org/details/latinworks22wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*Dialogus\*,\s*(?:chapter \d+|Epilog(?:us|ue),? part \w+)\s*[:.]\s*'),
    'ecclesia': dict(n=159, editor='Loserth', name='De ecclesia', year='1378–79', offset=37,
                     plate='https://archive.org/details/latinworks10wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*De ecclesia\*,\s*chapter \d+,\s*part \d+\s*[:.]\s*',
                     sub='On the Church',
                     lede='''John Wyclif’s treatise on the church, written between early 1378 and early 1379, in the months after
Gregory XI’s bulls condemned his teaching and as the Great Schism opened. Wyclif settles what the church is before asking
what its bishops may claim of it, then takes up headship, membership, and the privileges and possessions that were being
fought over. The Latin of Johann Loserth’s edition (1886), with a new English translation and notes:
{chapters} chapters in {parts} parts, about {words:,} words of English.'''),
    'potestate-pape': dict(n=107, editor='Loserth', name='De potestate pape', year='1379', offset=61,
                     plate='https://archive.org/details/latinworks19wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*De potestate pape\*,\s*(?:chapter \d+|Compendium),\s*part \d+\s*[:.]\s*',
                     sub='On the Power of the Pope',
                     lede='''John Wyclif’s treatise on papal power, written in 1379, the ninth book of his <i>Summa theologie</i>.
Wyclif first settles what power is and in how many senses the word is said, then turns to Peter’s primacy, the pope as
vicar of Christ, papal election, the “caesarean” pope made by the endowment, and Antichrist, answering Richard FitzRalph
as he goes. The Latin of Johann Loserth’s edition (1907), with a new English translation and notes:
{chapters} chapters in {parts} parts, and the medieval summary that came down with the work, about {words:,} words of English.'''),
    'incarnacione': dict(n=61, editor='Harris', name='De benedicta incarnacione', year='c. 1363–67', offset=39,
                     plate='https://archive.org/details/latinworks03wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*De benedicta incarnacione\*,\s*(?:chapter \d+,\s*part \d+|prologue)\s*[:.]\s*',
                     sub='On the Blessed Incarnation',
                     lede='''John Wyclif’s treatise on the incarnation, an early work of the schools and the nearest of his surviving
writings to his lectures on the third book of the <i>Sentences</i>. Wyclif asks whether, and in what sense, the humanity the
Word assumed <i>is</i> Christ, and so whether Christ is a creature; answers from the fathers that it is; and sets the
“modern doctors”, Scotus and Thomas among them, beside the ancients until he can bring them into accord. The Latin of
Edward Harris’s edition (1886), with a new English translation and notes: a prologue and {chapters} chapters in {parts}
parts, about {words:,} words of English.'''),
    'eucharistia': dict(n=93, editor='Loserth', name='De eucharistia', year='before 1383', offset=71,
                     plate='https://archive.org/details/latinworks13wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*De eucharistia\*,\s*(?:chapter \d+,\s*part \d+|prologue,\s*part \d+|De eucharistia et penitencia,\s*chapter \d+|Questio ad fratres)\s*[:.]\s*',
                     sub='On the Eucharist',
                     lede='''John Wyclif’s treatise on the sacrament of the altar, the work in which he denies that the bread and wine
cease to be bread and wine, and which was condemned at Oxford. Wyclif asks what the consecrated host is, argues that
transubstantiation has no ground in scripture and that an accident cannot exist without its subject, and answers the
friars who taught the “modern” doctrine. The Latin of Johann Loserth’s edition (1892), with a new English translation
and notes: the medieval compendium that came down with the work, {chapters} chapters in {parts} parts, and, printed
after them, the short <i>De eucharistia et penitencia</i> and the <i>Questio ad fratres</i>; about {words:,} words of English.'''),
    'civ-dom-1': dict(n=124, editor='Poole', name='De civili dominio I', year='c. 1375–76', offset=39,
                     plate='https://archive.org/details/latinworks04wycl/page/n{leaf}/mode/1up',
                     title_re=r'^\*De civili dominio I\*,\s*(?:chapter \d+,\s*part \d+|prologue|Registrum,\s*part \d+)\s*[:.]\s*',
                     sub='On Civil Lordship, Book I',
                     lede='''John Wyclif’s treatise on lordship, the first book of <i>De civili dominio</i> and the third in the order of
his <i>Summa theologie</i>. Wyclif argues that all just lordship rests on grace: the unjust man, whatever he holds,
is lord of nothing, and the just man is lord of all; from this he draws the community of goods, the limits of civil
and church power, and the case for taking back the riches of a church that abuses them. Articles drawn from this book
were condemned by Gregory XI in 1377. The Latin of Reginald Lane Poole’s edition (1885), with a new English translation
and notes: a prologue and {chapters} chapters in {parts} parts, and the medieval register of chapters that came down with the
work, about {words:,} words of English.'''),
    'officio-regis': dict(n=58, editor='Pollard and Sayle', name='De officio regis', year='1379', offset=35,
                          plate='https://archive.org/details/latinworks18wycl/page/n{leaf}/mode/1up',
                          title_re=r'^\*De officio regis\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                          sub='On the Office of the King',
                          lede='''John Wyclif’s treatise on kingship, the eighth book of his <i>Summa theologie</i>, written in 1379 straight after
<i>De ecclesia</i>. Having treated the clergy, Wyclif turns to the king: his power is from God and grounded in scripture,
he is owed obedience and honour by clergy and laity alike, he governs the clergy’s temporal goods and may take back the
endowments of a clergy that abuses them, and he must maintain the study of theology. The Latin of Alfred W. Pollard and
Charles Sayle’s edition (1887), from two Vienna manuscripts, with a new English translation and notes: {chapters} chapters
in {parts} parts, about {words:,} words of English.'''),
    'apostasia': dict(n=63, editor='Dziewicki', name='De apostasia', year='c. 1380', offset=39,
                      plate='https://archive.org/details/latinworks01wycl/page/n{leaf}/mode/1up',
                      title_re=r'^\*De apostasia\*,\s*chapter \d+(?:,\s*"[^"]*")?,\s*part \d+\s*[:.]\s*',
                      sub='On Apostasy',
                      lede='''John Wyclif’s treatise on apostasy, the eleventh book of his <i>Summa theologie</i>. Apostasy is the breaking of the
league of the religion Christ instituted: Wyclif sets it beside simony and blasphemy as the three sins against the Trinity,
charges the private religions of the orders, above all the friars, with it, and from chapter VIII carries the charge over to
the eucharist, against those who hold the sacrament an accident without a subject. The Latin of Michael Henry Dziewicki’s
edition (1889), from six manuscripts, with a new English translation and notes: {chapters} chapters in {parts} parts, about
{words:,} words of English.'''),
    'civ-dom-2': dict(n=76, editor='Loserth', name='De civili dominio II', year='c. 1377', offset=7,
                      plate='https://archive.org/details/latinworks05wycl/page/n{leaf}/mode/1up',
                      title_re=r'^\*De civili dominio II\*,\s*(?:chapter \d+,\s*part \d+|Capitula,\s*part \d+)\s*[:.]\s*',
                      sub='On Civil Lordship, Book II',
                      lede='''The second book of John Wyclif’s <i>De civili dominio</i>, the fourth in the order of his <i>Summa theologie</i>:
a defence of one conclusion of the first, that temporal lords may lawfully take the wealth of clergy who habitually misuse it.
Wyclif answers an opponent who had attacked it, argues from English law and practice, holds that kings may correct bishops and
that a pope astray from the faith may be deposed, and then turns to what Christ’s counsels ask of everyone: whether the clergy
may go to law, judge, or fight, and with what face prelates counsel the king to invade France. The Latin of Johann Loserth’s
edition (1900), from the single Vienna manuscript, with a new English translation and notes: {chapters} chapters in {parts}
parts, and the manuscript’s table of chapters, about {words:,} words of English.'''),
    'civ-dom-3a': dict(n=99, editor='Loserth', name='De civili dominio III', year='c. 1377–78', offset=11,
                       plate='https://archive.org/details/latinworks06wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De civili dominio III\*,\s*chapter \d+,\s*part \d+\s*[:.]\s*',
                       sub='On Civil Lordship, Book III',
                       lede='''John Wyclif’s treatise on religion and the religious orders, the third book of <i>De civili dominio</i> and the
fifth in the order of his <i>Summa theologie</i>. It opens with what an order is, Christ as the head of every order, and
religion as the form by which a member of an order is called religious (the definition <i>De apostasia</i> sends its reader
to), and goes on to whether the clergy may hold civil lordship, tithes and endowment, begging, and the quarrel over
Christ’s poverty between John XXII, the friars and Richard FitzRalph. The Latin of the first volume of Johann Loserth’s
edition (1903), from the single Vienna manuscript, with a new English translation and notes: chapters I–XVIII of the
book’s twenty-seven, in {parts} parts, about {words:,} words of English.'''),    'civ-dom-3b': dict(n=77, editor='Loserth', name='De civili dominio III', year='c. 1377–78', offset=-355,
                       plate='https://archive.org/details/latinworks07wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De civili dominio III\*,\s*(?:chapter \d+,\s*part \d+|Capitula,\s*part \d+)\s*[:.]\s*',
                       sub='On Civil Lordship, Book III',
                       lede='''The second half of John Wyclif’s treatise on religion and the religious orders, the third book of
<i>De civili dominio</i> and the fifth in the order of his <i>Summa theologie</i>. It finishes the case on the clergy’s
endowment and the lords’ right to take back alms the religious abuse, then turns aside into a long treatise on sin:
that all of us on the way sin continually, how venial sin differs from mortal, original sin and Scotus’s account of it,
and whether Christ’s merit or the merits of the saints take any sin away without contrition. It ends with testaments,
executors and suffrages for the dead. The Latin of the second volume of Johann Loserth’s edition (1904), from the single
Vienna manuscript, with a new English translation and notes: chapters XIX–XXVII in {parts} parts, and the manuscript’s
table of chapters for the whole book, about {words:,} words of English.'''),
    'blasphemia': dict(n=71, editor='Dziewicki', name='De blasphemia', year='c. 1381', offset=43,
                       plate='https://archive.org/details/latinworks02wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De blasphemia\*,\s*chapter \d+,\s*part \d+\s*[:.]\s*',
                       sub='On Blasphemy',
                       lede='''John Wyclif’s treatise on blasphemy, the twelfth book of his <i>Summa theologie</i>, which follows
<i>De apostasia</i>. Blasphemy is the foolish detraction of the Lord’s honour, and its root, Wyclif argues, is in the Roman
curia. He follows it down through the church as twelve torturers, the horseleech’s daughters of Proverbs: the pope and the
cardinals, bishops, archdeacons and officials with excommunication and exacted confession, rural deans, the possessioned
religious and the friars, doorkeepers and pardoners. Written in 1381 or early 1382, it pleads for the rebels of that
summer’s rising and answers the Oxford condemnation of his teaching on the eucharist. The Latin of Michael Henry
Dziewicki’s edition (1893), from three manuscripts, with a new English translation and notes: {chapters} chapters in
{parts} parts, about {words:,} words of English.'''),
    # the first tract of Buddensieg's Polemical Works: each tract is its own work and page
    'fundatione-sectarum': dict(n=17, editor='Buddensieg', name='De fundatione sectarum', year='1383', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De fundatione sectarum\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Foundation of the Sects', tract=1,
                       card='What the New Testament says of the friars: a short tract against the “new sects”, from the summer of the Flanders crusade. Written in 1383;',
                       lede='''John Wyclif’s tract against the friars, written in the summer of 1383, while Bishop Despenser’s crusade was
failing in Flanders. Friends had asked him to show what scripture says of the friars, and to stop calling them names. He
answers that sharp speech can be owed in charity, and then reads the New Testament through, Paul, Peter, James, John and
Jude, for what it says of new “sects” set up beside the one sect of Christ. The Latin of Rudolf Buddensieg’s edition
(<i>Polemical Works</i> I, 1883), from seven manuscripts, with a new English translation and notes: {chapters} chapters,
about {words:,} words of English.'''),
    'ordinatione-fratrum': dict(n=5, editor='Buddensieg', name='De ordinatione fratrum', year='c. 1382–83', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De ordinatione fratrum\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Ordaining of the Friars', tract=2,
                       card='Did Christ ordain the friars? They say that they are old and useful, and that their critic is the novelty; Wyclif turns each point, and ends by asking whether a friar can be the king’s liege man. Written about 1382–83;',
                       lede='''John Wyclif’s short tract on whether Christ ordained the orders of friars. He lets the other side speak first:
the orders are old, holy and useful, and only their critic is new. He then turns each point against them, calls the friars back
to the one sect of Christ, and ends by asking whether men who hold of the pope alone can be the king’s liege men. The Latin of
Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from four manuscripts, with a new English translation and notes:
{chapters} chapters in {parts} parts, about {words:,} words of English.'''),
    'nova-praevaricantia': dict(n=8, editor='Buddensieg', name='De nova praevaricantia mandatorum', year='c. 1381', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De nova praevaricantia mandatorum\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the New Transgression of the Commandments', tract=3,
                       card='The ten commandments used as a measure: first for every Christian, then for the pope, the monks, the canons and the friars, with a last chapter on purgatory. Written about 1381;',
                       lede='''John Wyclif’s tract on the ten commandments. Whoever would enter heaven must keep them, he says, and so must
know them, in English if need be; and to break one is to break them all. He then holds them up, one by one, against the pope, the
monks, the canons and the friars, and in a last chapter, which also went about alone as a tract on purgatory, against simple
believers. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from the manuscripts at Vienna, with a new
English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'triplici-vinculo': dict(n=10, editor='Buddensieg', name='De triplici vinculo amoris', year='c. 1383', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De triplici vinculo amoris\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Threefold Bond of Love', tract=4,
                       card='The bonds of blood, of marriage and of charity, each referred to a person of the Trinity, and the rival bond of the four sects; with the queen of England’s gospel in three languages, and a long argument that Christ did not beg by outcry. Written perhaps about the end of 1383;',
                       lede='''Three bonds hold people together in love: blood, marriage and charity. Wyclif sets them out first, refers each to a person of the Trinity, and finds charity the strongest. Only then does he bring in the devil’s rival bond, the sects and their traditions, and measure it against them. On the way he defends the gospel in the mother tongue by the example of Queen Anne, who had it in Bohemian, German and Latin. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from five manuscripts, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'septem-donis': dict(n=9, editor='Buddensieg', name='De septem donis Spiritus sancti', year='c. 1383–84', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De septem donis Spiritus sancti\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Seven Gifts of the Holy Spirit', tract=5,
                       card='Isaiah’s seven gifts, wisdom to fear, taken one by one as a measure for the monks, the canons and the friars. Written about 1383–84;',
                       lede='''John Wyclif’s tract on the seven gifts of the Holy Spirit in Isaiah. The gifts are all that a wayfarer needs
to know, he says, and whatever is learned outside them is harmful. He defines each in turn, wisdom, understanding, counsel, might,
knowledge, piety and fear, and holds the four “sects” of the endowed clergy, monks, canons and friars up against it; at the end he
answers those who say that on such grounds gilds, towns and kingdoms would have to go as well. The Latin of Rudolf Buddensieg’s
edition (<i>Polemical Works</i> I, 1883), from eight manuscripts, with a new English translation and notes: {chapters} chapters,
about {words:,} words of English.'''),
    'purgatorium-sectae': dict(n=12, editor='Buddensieg', name='Purgatorium sectae Christi', year='c. 1383', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*Purgatorium sectae Christi\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='The Purging of the Sect of Christ', tract=7,
                       card='Christ’s own sect is the measure, better, easier and more secure than any added to it; the orders are tried by it in their patrons, their obedience, their preaching and their goods. Written perhaps about 1383;',
                       lede='''If Christ is most mighty, most wise and most loving, then what he left out was not needed. From that one step Wyclif tries the religious orders: their patrons, their vow of obedience, their preaching and their begging, and he ends with practical counsel for purging them from the church. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from the one known manuscript, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'novis-ordinibus': dict(n=3, editor='Buddensieg', name='De novis ordinibus', year='after 1382', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De novis ordinibus\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the New Orders', tract=8,
                       card='If one friar’s merit belongs to his whole order, so must his fault: a short tract on how far one man answers for another, and on the six ways of consenting to a sin. Written after 1382;',
                       lede='''The orders say that the merit of each member belongs to all. Wyclif takes them at their word: then the fault of each belongs to all as well. He asks how far one man can be punished for another, sets out the six kinds of consent, and finds the friars’ very membership a consent. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from three manuscripts, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'quattuor-sectis': dict(n=13, editor='Buddensieg', name='De quattuor sectis novellis', year='1383–84', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De quattuor sectis novellis\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Four New Sects', tract=6,
                       card='Endowed clergy, monks, canons and friars: none founded by Christ, all to be purged, and the king shown how to take back their endowments by law and without killing anyone. Written after the Flanders crusade had failed, late in 1383 or in 1384;',
                       lede='''The most practical of these tracts against the orders. Wyclif argues that the endowed clergy, the monks, the canons and the friars are four sects added to the one that Christ founded; answers the friar who holds that much is lawful which Christ never showed; and then sets out how the king might take back their lands, whom to put in the parishes, and what to do with the men, who are to be neither killed nor imprisoned. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from four manuscripts, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'oratione-et-purgatione': dict(n=5, editor='Buddensieg', name='De oratione et ecclesiae purgatione', year='early 1380s', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De oratione et ecclesiae purgatione\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On Prayer and the Purging of the Church', tract=9,
                       card='Prayer is of the mind, of the voice and of the life, and the just life is the prayer that counts; so no one can sell it. Every sin is a lie, and each of the four sects is founded upon one. Written probably in the early 1380s;',
                       lede='''There are three kinds of prayer, of the mind, of the voice and of the life, and the best is a just life. If that is so, no one can lean on another man’s prayer, and no one can sell it. From the sale of prayers Wyclif passes to the lie that he finds under each of the four sects, and asks how the church may be healed of them. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from the one known manuscript, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'diabolo-et-membris': dict(n=5, editor='Buddensieg', name='De diabolo et membris eius', year='c. 1382', offset=119,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De diabolo et membris eius\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Devil and His Members', tract=10,
                       card='A friar has taken offence at the teaching that no one will be damned unless he is a devil. Wyclif proves it from Christ’s word about Judas, and then tries the friars by the commission given to the seventy-two. Written perhaps in or after 1382;',
                       lede='''A friar, Wyclif has heard, resents the teaching that no one will be damned unless he is a devil. He takes the complaint as his thesis, proves it from Christ’s word about Judas, sorts the devils into young and old, masked and open, and then tries the friars, clause by clause, against Christ’s commission to the seventy-two. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from three manuscripts, with a new English translation and notes: {chapters} chapters, about {words:,} words of English.'''),
    'detectione-perfidiarum': dict(n=1, editor='Buddensieg', name='De detectione perfidiarum Antichristi', year='c. 1382–84', offset=121,
                       plate='https://archive.org/details/latinworks28wycl/page/n{leaf}/mode/1up',
                       title_re=r'^\*De detectione perfidiarum Antichristi\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                       sub='On the Detection of the Treacheries of Antichrist', tract=11,
                       card='A short tract with one proposal: let the realm require the four sects to say, under seal, what they believe the consecrated host to be. Written between 1382 and 1384;',
                       lede='''The church has one faith, one hope and one charity, and Wyclif finds the four sects dividing all three. He proposes a test: let the king require them to declare, under their common seal, what the consecrated host is. Three evasions are answered in advance. The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> I, 1883), from three manuscripts, with a new English translation and notes: one undivided chapter, about {words:,} words of English.'''),
}
def pol2(tract, n, name, sub, year, mss, card, lede, tail):
    """A tract of Polemical Works II (XII-XXVI of the edition). `tail` closes the lede: the size of the piece."""
    return dict(n=n, editor='Buddensieg', name=name, year=year, offset=-371,
                plate='https://archive.org/details/latinworks29wycl/page/n{leaf}/mode/1up',
                title_re=rf'^\*{re.escape(name)}\*,\s*chapter \d+(?:,\s*part \d+)?\s*[:.]\s*',
                sub=sub, tract=tract, card=card,
                lede=f'{lede} The Latin of Rudolf Buddensieg’s edition (<i>Polemical Works</i> II, 1883), from {mss}, with a new English translation and notes: {tail}.')


MANY = '{chapters} chapters, about {words:,} words of English'
WORKS |= {
    'solutione-satanae': pol2(12, 2, 'De solutione Satanae', 'On the Loosing of Satan', 'after October 1383', 'six manuscripts',
        'Is the millennium of the Apocalypse a number of years, or the whole time of the church? Wyclif grants Gregory’s reading as far as he can, and finds Satan loosed when the orders came in. Written after October 1383;',
        'The friars had answered Wyclif’s use of Apocalypse 20 with Gregory the Great, who takes the thousand years for the whole time of the church. Wyclif admits Gregory as far as scripture and reason go, and still finds the devil loosed: when the four sects were brought in, under the names of Gog and Magog. He tests the finding with one question, what the consecrated host is.', 'two chapters, about {words:,} words of English'),
    'mendaciis-fratrum': pol2(13, 1, 'De mendaciis fratrum', 'On the Lies of the Friars', 'c. 1382', 'four manuscripts',
        'Does a priest need a bishop’s licence to preach? Friars preach by their own chapters’ leave, and Paul preached before he had met Peter. Written about 1382;',
        'The friars say that no priest may preach without special licence. Wyclif gives their two grounds, meets each with one fact, and asks them who licensed the friars.', 'a single short chapter'),
    'descriptio-fratris': pol2(14, 1, 'Descriptio fratris', 'A Description of a Friar', 'undated', 'two manuscripts',
        'A definition in the manner of the schools, in one sentence: what a friar is, by his kind, his marks, his end and his maker. Undated;',
        'One sentence, in the form of a definition in the schools: the thing, its kind, its marks, its end, and last its maker.', 'the whole of it on one page'),
    'daemonio-meridiano': pol2(15, 3, 'De daemonio meridiano', 'On the Noonday Devil', 'uncertain, perhaps 1382', 'four manuscripts',
        'A word to the clergy, lords and people of England together: the endowed clergy charged with unbelief in the Father’s power, the Son’s wisdom and the Spirit’s clemency. The date is uncertain;',
        'A word to be spoken to the clergy, the lords and the people of England together. It opens with the Black Prince and his devotion to the Trinity, states three things that must be believed, one for each person, and turns the complaint against the endowed clergy into a charge of unbelief, a chapter to each.', 'three chapters, about {words:,} words of English'),
    'duobus-haereticis': pol2(16, 1, 'De duobus generibus haereticorum', 'On the Two Kinds of Heretics', 'perhaps before 1380', 'the one known manuscript',
        'The simoniac trades in the patrimony of Christ; the apostate does not believe that he was poor. Clergy, lords and commons each have a duty to purge them. Written perhaps before 1380;',
        'Two kinds of heretics, and both go wrong over the poverty of Christ: the simoniac trades in his patrimony, the apostate does not believe that he was poor. Wyclif then turns to those who let them alone, clergy, lords and commons, and gives each its duty.', 'a single short chapter'),
    'religionibus-vanis': pol2(17, 1, 'De religionibus vanis monachorum', 'On the Vain Religions of the Monks', 'undated', 'the Vienna manuscript that he printed letter for letter',
        'If Paul would not let Christians be called after himself or Peter, no later saint can be the founder of a religion; two passages of Augustine are brought in evidence. Undated;',
        'Paul would not let the Corinthians name themselves from himself or from Peter. How much less may anyone be named from a later saint, whom scripture does not mention? Two passages of Augustine turn one of the founders into a witness against the founders, and a charge of division ends as a charge of idolatry.', 'a single short chapter'),
    'perfectione-statuum': pol2(18, 8, 'De perfectione statuum', 'On the Perfection of the States of Life', 'spring 1383', 'five manuscripts',
        'The friars say that their state is the most perfect. Wyclif takes them, and the bulls for the Flanders crusade, at their word, and draws out what follows. Oxford condemned nine passages in 1412. Written in the spring of 1383;',
        'The friars claim that their state is more perfect than any other. Wyclif accepts the boast and asks what it commits them to; then he takes the bulls for the crusade against the rival pope at their word, and finds in them a duty to kill one’s brother, and a duty of every friar to leave for the war. He ends with what a good friar should do. Oxford condemned nine passages as heretical in 1412.', MANY),
    'religione-privata-1': pol2(19, 8, 'De religione privata I', 'On Private Religion, I', 'undated', 'four manuscripts',
        'Ten syllogisms to show that every religious order is faulty in its very essence, and answers to a monk’s eight objections. It is not certain that Wyclif wrote it. Undated;',
        'We do not know that this tract is Wyclif’s: its editor calls it the least authenticated of the polemical writings. It is a disputation of the schools. Ten arguments hold that every private religion has an essential defect; then a “reverend monk” makes eight objections, and each is answered, chiefly by one distinction, between what in a rule is founded in scripture and what is not.', MANY),
    'religione-privata-2': pol2(20, 4, 'De religione privata II', 'On Private Religion, II', 'undated, perhaps 1382–84', 'three manuscripts',
        'Are the religious orders a gift of God? If they were, the gospel would say so. The other side’s own definitions are tested by asking what follows when a monk sins. Written perhaps in Wyclif’s last years;',
        'Are the private religions, the religious orders, a gift of God? What God gives, Wyclif holds, the gospel would express. He tests his opponent’s own definitions as a logician does, by asking what follows if a monk sins; answers three arguments for the orders; and passes at the end from logic to satire, on habit, boots and dishes.', MANY),
    'citationibus-frivolis': pol2(21, 9, 'De citationibus frivolis', 'On Frivolous Citations', 'disputed: 1383–84, or about 1378', 'five manuscripts',
        'Must a man come when the pope cites him to Rome? God cites too, by sickness, and so does the king; and Christ and Peter never cited anyone. Dated by its editor late in 1383 or early in 1384, by Loserth about 1378;',
        'Is the king’s liege man bound to appear when the pope cites him? Wyclif lets the pope’s side argue first, and then sets other summonses against the pope’s: God cites too, by sickness, and so does the king. He asks who could have given such a power, what good it does, and what excuses the law itself allows. A “feeble and lame man cited to this curia” may be Wyclif himself.', MANY),
    'dissensione-paparum': pol2(22, 2, 'De dissensione paparum', 'On the Schism of the Popes', '1382–83', 'four manuscripts',
        'Two popes are at war, and greed for the endowment made the quarrel; so those who gave the endowment can end it. A first sketch of the <i>Cruciata</i>. Written late in 1382 or early in 1383;',
        'Urban VI and Clement VII are at war, and the friars are preaching Urban’s crusade in England. Wyclif makes eight points, each resting on the one before. If greed for the endowment made the quarrel, those who gave the endowment can end it; and no pardon from Christ can be earned by fighting for either side. Much of it returns in the <i>Cruciata</i>.', 'one chapter in two parts, about {words:,} words of English'),
    'cruciata': pol2(23, 12, 'Cruciata', 'The Crusade', 'summer 1383', 'six manuscripts',
        'Against the crusade that the bishop of Norwich led to Flanders for one pope against the other: what it shows of both popes, and five defences of it answered. Written in the summer of 1383;',
        'In 1383 Henry Despenser, bishop of Norwich, led a crusade to Flanders for Urban VI against the followers of Clement VII, with a plenary indulgence for all who helped. Wyclif begins from Paul, that all things work together for good, and asks what good this can do: it shows what the popes are. Then he meets the defence, objection by objection, down to the sword that Christ told his disciples to buy.', MANY),
    'christo-et-adversario': pol2(24, 15, 'De Christo et suo adversario Antichristo', 'On Christ and His Adversary Antichrist', '1383–84', 'six manuscripts',
        'What the church is, whether Peter was its head, and twelve contrasts between Christ and the pope, each argued from scripture. Written late in 1383 or early in 1384;',
        'Wyclif does not begin with the pope. He begins with what the church is, draws from it the one demand of unity, and measures the four “sects” against that. He asks whether Peter was head of the church, whether the pope is, whether the cardinals can make him so, and whether he can err; and only then sets Christ and the pope side by side, in twelve contrasts.', MANY),
    'contrarietate-dominorum': pol2(25, 8, 'De contrarietate duorum dominorum', 'On the Contrariety of Two Lords', 'undated', 'the one manuscript he knew',
        'Christ and Satan, each with a law and with members. Every art not founded in Christ’s law is a kind of necromancy, and the endowment is tried as one. Undated;',
        'Two lords stand side by side, Christ and Satan, each with a law and with members, so that whatever is said of the one has its opposite in the other. The enemy’s arts are necromancy and philomancy, and Wyclif stretches the first name over every art not founded in the Lord’s law. Then he tries the arguments for endowment and for the orders as pieces of it, and answers a friar who denies the old division of the church into clergy, lords and labourers.', MANY),
    'quattuor-imprecationes': pol2(26, 1, 'Quattuor imprecationes', 'Four Imprecations', 'undated', 'seven manuscripts',
        'Four short demands, each with its reason: three on the clergy, and one on the friars, which the lords are asked to enforce. Undated;',
        'Four short demands, each with its reason. The first three fall on the clergy and rest on what Christ ordained; the fourth falls on the friars and asks the lords to act.', 'the whole of it on one page'),
}
# the tracts of Polemical Works I and II that can be read here, in the book's order: one card each, one entry in the works menu
TRACTS = sorted((w for w in WORKS if 'tract' in WORKS[w]), key=lambda w: WORKS[w]['tract'])
TRACTS_2 = [w for w in TRACTS if WORKS[w]['tract'] > 11]
TRACTS_1 = [w for w in TRACTS if WORKS[w]['tract'] <= 11]
NUMBER = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven']
WORK = WOUT = CHUNKS = PLATE = EDITOR = TITLE_RE = None
LEAF_OFFSET = 0


def use(name):
    global WORK, WOUT, CHUNKS, PLATE, EDITOR, TITLE_RE, LEAF_OFFSET
    w = WORKS[name]
    WORK, WOUT = name, os.path.join(OUT, name)
    CHUNKS = os.path.join(ROOT, 'chunks', name)
    PLATE, EDITOR, LEAF_OFFSET = w['plate'], w['editor'], w['offset']
    TITLE_RE = re.compile(w['title_re'])

import hashlib
ASSET_V = hashlib.sha1(b''.join(open(os.path.join(ROOT, 'site', 'static', n), 'rb').read() for n in ('style.css', 'site.js'))).hexdigest()[:8]

# Pollard's four movements (intro pp. vi–vii), then the Epilogue.
MOVEMENTS = [('The case from scripture', 1, 10), ('Falsehood appeals to authority', 11, 23),
             ('Practical objections', 24, 33), ('Conclusion', 34, 36)]


# ------------------------------------------------------------------ glossary
def glossary():
    rows, keys, section, alt, first = [], {}, None, {}, {}
    for line in open(os.path.join(ROOT, 'GLOSSARY.md')):
        m = re.match(r'^## ([A-D])\. (.*)', line)
        if m:
            section = (m.group(1), m.group(2).strip())
            continue
        if not line.startswith('| ') or line.startswith('| Latin') or line.startswith('|---') or not section:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2:
            continue
        la, en, note = cells[0], cells[1], (cells[2] if len(cells) > 2 else '')
        row = {'la': la, 'en': en, 'note': scrub(note), 'section': section}
        rows.append(row)
        norm = lambda f: re.sub(r'[^a-z ]', '', re.sub(r'\(.*?\)', '', f).strip().lower()).strip()   # as scripts/w3/lint.py
        forms = [norm(f) for f in re.split(r'[;/,]', la)]
        for form in forms:
            if form:
                keys.setdefault(form.replace(' ', '-'), row)           # exact keys first: an earlier row's first-word key must not shadow them
        for form in forms[1:]:                                         # "esse situale / intencionale": {g:esse-intencionale}
            if form and ' ' not in form and ' ' in forms[0]:
                alt.setdefault(forms[0].split()[0] + '-' + form, row)
        for m in re.finditer(r'\(([^)]*)\)', la):                      # "sentencia (verborum, scripture)": {g:sentencia-verborum}
            w = re.sub(r'[^a-z ]', '', m.group(1).lower()).split()
            if w and forms[0]:
                alt.setdefault(forms[0].replace(' ', '-') + '-' + w[0], row)
        for form in forms:
            if form:
                first.setdefault(form.split()[0], row)
    for d in (alt, first):
        for k, r in d.items():
            keys.setdefault(k, r)
    return rows, keys


# ------------------------------------------------------------------ text
def scrub(t):
    """Remove internal process references from reader-facing text (the chunks keep the record)."""
    t = re.sub(r'[;,]?\s*\b(?:coordinator|translator)\s+\d{4}-\d\d-\d\d', '', t)           # "removed; coordinator 2026-11-07"
    t = re.sub(r'\s*\((?:see )?LEDGERs [^)]*\)', '', t)                                   # "(LEDGERs K04g-5, K04g-6)"
    t = re.sub(r'\bCONTEXTUAL row\b', 'glossary entry', t)
    t = re.sub(r'\bCONTEXTUAL\b', 'context-dependent', t)
    t = re.sub(r'\s*\(LEDGER [A-Za-z0-9-]+(?:,\s*[A-Za-z0-9-]+)*\)', '', t)
    t = re.sub(r'\s*\((?:see )?LEDGER [^)]*\)', '', t)
    t = re.sub(r'\s*\((?:to be checked, |from memory, )?LEDGER [^)]*\)', '', t)
    t = re.sub(r'[;,]\s*(?:to be checked,?\s*)?LEDGER [A-Za-z0-9, -]+(?:\s*,\s*(?:editor|to-verify|to be checked))?(?=[);])', '', t)
    t = re.sub(r'\s*\(to be checked\)', '', t)
    t = re.sub(r'\s*\((?:Latin doubts)\)', '', t)                  # a pointer to an internal list
    t = re.sub(r'\s*\((?:translator|coordinator), \d{4}-\d\d-\d\d\)', '', t)
    t = re.sub(r'\s+by the coordinator,? \(?\d{4}-\d\d-\d\d(?:, tokenfix\.tsv)?\)?', '', t)
    t = re.sub(r',? by the coordinator\b', '', t)
    t = re.sub(r'\s*\((?:\d{4}-\d\d-\d\d, )?`?tokenfix\.tsv`?\)', '', t)
    t = re.sub(r'[;,]?\s*\b(?:see |cf\. )?LEDGER [A-Z][A-K]?\d\d[a-z]?-\d+(?:,\s*[A-Z][A-K]?\d\d[a-z]?-\d+)*', '', t)
    t = re.sub(r'[;,]?\s*\b(?:see |cf\. )?(?:LEDGER )?I(?:prol|\d\d[a-z])-\d+(?:,\s*I(?:prol|\d\d[a-z])-\d+)*', '', t)  # De incarn. ids
    t = re.sub(r'\s*\(tokenfix\)', '', t)
    t = re.sub(r'[;,]?\s*\b(?:see |cf\. )?(?:LEDGER )?L(?:prol|reg[a-d]|\d\d[a-z])-\d+(?:,\s*L(?:prol|reg[a-d]|\d\d[a-z])-\d+)*', '', t)  # De civ. dom. ids
    t = re.sub(r'[;,]?\s*\b(?:see |cf\. )?(?:LEDGER )?B\d\d[a-z]-\d+(?:,\s*B\d\d[a-z]-\d+)*', '', t)  # De civ. dom. III ids
    t = re.sub(r'[;,]?\s*\b(?:as at |see |cf\. )?(?:[ABDEFIKLOP](?:\d\d[a-z]|prol|reg[a-d])|Q[B-K]?\d\d[a-z]?)-\d+\b', '', t)  # any bare ledger id left
    t = re.sub(r'[;,]\s*wave \d+(?=[);,.])', '', t)                       # "(giver …, wave 10)"
    t = re.sub(r'\s*\((?:left )?for the coordinator\)', '', t)
    t = re.sub(r'\bStood by rule \(B\+\)', 'Read from the print alone (both scans garbled)', t)
    t = re.sub(r'\bNo runs? stood by rule \(B\+\)\.?', 'No passage was read from the print alone.', t)
    t = re.sub(r'\b[Rr]uns? (?:that )?stood by rule \(B\+\)', 'passages read from the print alone', t)
    t = re.sub(r'\b(?:the )?runs? (?:that )?stood by rule\b', 'passages read from the print alone', t)
    t = re.sub(r'\bstood by rule\b', 'read from the print alone', t)
    t = re.sub(r'\s*\(B\+\)', '', t)
    t = re.sub(r'\s*\((?:wave \d+|stage \d+)[^)]*\)', '', t)
    t = re.sub(r'\s*Key `?[a-z-]+`?\s*\([^)]*\):[^.|]*\.', '', t)
    t = re.sub(r'\s*\((?:coordinator|translator)[^)]*\)', '', t)
    t = re.sub(r'\bread on the readings strips\b', 'read on the plates', t)
    t = re.sub(r'\b(?:the |its )?readings strips?\b', 'the plate', t)
    t = re.sub(r'\bplate n0\d{3}\b', 'plate', t)
    t = re.sub(r'\s*\(n0\d{3}\)', '', t)
    t = re.sub(r'\(n0\d{3}[;,]\s*', '(', t)
    t = re.sub(r'\bn0\d{3}\b', 'the plate', t)
    t = re.sub(r'\s*\(Opus coordinator\)', '', t)
    t = re.sub(r'(?:;|,) coordinator\)', ')', t)
    t = re.sub(r'\s*\[AGREE\]', '', t)
    t = t.replace('print = bt', 'print as transcribed')
    # De off. reg. (2026-11-28): crop-read labels and coordinator remarks in the plate-readings lists
    t = re.sub(r'\s*\[pos re-keyed by coordinator[^\]]*\]', '', t)
    t = re.sub(r'\s*\[(?:SUB|BT-ONLY|OMIT)\]', '', t)
    t = re.sub(r'\bbt\b', 'the transcription', t)                     # the blind transcription, in the plate-readings lists
    t = t.replace('take bt form', 'the transcription\u2019s form').replace('= bt', 'as transcribed')
    t = re.sub(r'[;,]\s*the Latin\u2019s \[\?[^\]]*\] is the transcriber\u2019s query', '', t)
    t = re.sub(r'[;,]?\s*\b(?:see |cf\. )?(?:LEDGER )?O\d\d[a-z]?-\d+(?:,\s*O\d\d[a-z]?-\d+)*', '', t)   # De off. reg. ids
    # De apost. (2026-12-01): ids A01a-1 …, often with a status and an "as K…" reuse tail
    ST = r'(?:verified|editor|untraced|to-verify|to be checked|corrected|ours|reused|internal)'
    t = re.sub(r'\s*\(\s*(?:see |cf\. )?(?:LEDGER )?A\d\d[a-z]-\d+(?:\s*[,;/]\s*(?:A\d\d[a-z]-\d+|' + ST + r'|as [^,;)]+|verified there))*\s*\)', '', t)
    t = re.sub(r'[;,]\s*(?:see |cf\. )?(?:LEDGER )?A\d\d[a-z]-\d+(?:\s*[,/]\s*(?:A\d\d[a-z]-\d+|' + ST + r'|as [^,;)]+|verified there))*(?=\s*[);.])', '', t)
    t = re.sub(r'\b(?:LEDGER )?A\d\d[a-z]-\d+(?:\s*[,/]\s*A\d\d[a-z]-\d+)*', '', t)
    t = re.sub(r'\s*\(as LEDGER [A-Za-z0-9-]+(?:\s*[,/]\s*[A-Za-z0-9-]+)*\)', '', t)            # "(as LEDGER Kprola-7)"
    t = re.sub(r'[;,]\s*as LEDGER [A-Za-z0-9-]+(?:\s*[,/]\s*[A-Za-z0-9-]+)*(?=\s*\))', '', t)
    t = re.sub(r',?\s*as LEDGER [A-Za-z0-9-]+ records(?:\s*\((?:verified|editor)\))?', '', t)
    t = re.sub(r', S[23] audit \d{4}-\d\d-\d\d', '', t)
    t = re.sub(r'\s*\(\d{4}-\d\d-\d\d(?:, tokenfix\.tsv)?\)', '', t)
    t = re.sub(r';?\s*ruled \d{4}-\d\d-\d\d', '', t, flags=re.I)
    t = re.sub(r'Ruled \d{4}-\d\d-\d\d[^.|]*\.?', '', t)
    t = re.sub(r'plate checked \d{4}-\d\d-\d\d', 'checked on the plate', t)
    t = re.sub(r'\bGLOSSARY\s*§[A-D],?\s*', 'the glossary, ', t)
    t = re.sub(r'\(GLOSSARY ', '(glossary: ', t)
    t = re.sub(r'\bGLOSSARY\b', 'the glossary', t)
    t = re.sub(r'the glossary, (?=[.;)])', 'the glossary', t)           # "GLOSSARY §C." left a dangling comma
    t = re.sub(r'\s*\(?CONVENTIONS §[\d.]+\)?', '', t)
    t = re.sub(r'\s*\[(?:OVERRIDE|R\d[ab]?|THIN|DEL|INS\??|PLATE|HEAD)\]', '', t)
    t = re.sub(r'\s*\(OVERRIDE\)', '', t)
    t = re.sub(r',\s*OVERRIDE\)', ')', t)
    t = re.sub(r'\s*\bOVERRIDE\b', '', t)
    t = re.sub(r"\bthe scaffold's\b", "the working transcription's", t)
    t = re.sub(r'\b(?:as )?scaffolded\b', 'as first transcribed', t)
    t = re.sub(r'\b(?:in )?the scaffold\b', 'the working transcription', t)
    t = re.sub(r'\bscaffold\b', 'working transcription', t)
    t = re.sub(r'\s*\bPilot\b(?:\s*\([^)]*\))?\.?', '', t)
    t = re.sub(r'\s*\(OVERRIDE ∅\)', '', t)
    t = re.sub(r'\s*\(coordinator[^)]*\)', '', t)
    t = re.sub(r'\bfrom the plate \(OVERRIDE\)', 'from the plate', t)
    t = re.sub(r"\b([Tt])he pilot's\b", r"\1he first draft's", t)
    t = re.sub(r'\b([Tt])he pilot\b', r'\1he first draft', t)
    t = re.sub(r'\s*\((?:approved|ruled|conformed) \d{4}-\d\d-\d\d\)', '', t)
    t = re.sub(r'[;,]?\s*\b\d{4}-\d\d-\d\d\b(?=\s*[:;,.)(]|\s*$)', '', t)       # bare process dates
    t = re.sub(r'\s*\(\d{4}-\d\d-\d\d row\)', '', t)
    t = re.sub(r'\b(approved|ruled|conformed) \d{4}-\d\d-\d\d', r'\1', t)
    t = re.sub('[\u2b50\u26d4\u26a0]\ufe0f? ?', '', t)                    # editorial markers (star, no-entry, warning) are never published
    t = re.sub(r'\s*\[-SCAR\w*\]', '', t)                          # De potestate pape scar-queue codes
    t = re.sub(r'\b(?:LEFT-odd|W\d|[SW]-split):\s*', '', t)
    t = re.sub(r'\[coordinator:\s*', '[', t)
    t = re.sub(r'\brestored there by tokenfix after the re-vote\b', 'restored there', t)
    t = re.sub(r'\bthe vote replaced\b', 'the established text replaced', t)                              # the star-emoji editorial marker is never published
    t = t.replace('( )', '').replace('()', '')
    return re.sub(r'  +', ' ', t)


def inline(s, gl, lang='en'):
    s = scrub(s)
    s = s.replace('\\*', '\x00')
    if lang == 'en':
        s = curly(s)
    s = re.sub(r'\bB1\b', 'B¹', s)                        # Pollard's siglum, written both ways in the chunks
    s = html.escape(s, quote=False)

    def tag(m):
        text, key = m.group(1), m.group(2)
        row = gl.get(key)
        if not row:
            return text
        tip = f'<span class="gl-tip" role="tooltip"><i>{html.escape(row["la"])}</i>: {html.escape(re.sub(r"\bCONTEXTUAL\b:?\s*", "", re.sub(r"^CONTEXTUAL:\s*", "", row["en"])))}</span>'
        return f'<span class="gl" tabindex="0">{text}{tip}</span>'
    s = re.sub(r'\[([^\]\[]+)\]\{g:([a-z-]+)\}', tag, s)
    s = re.sub(r'\[([^\]\[]+)\]\((/[a-z0-9/#-]*)\)', r'<a href="\2">\1</a>', s)   # a link to another page of this site
    s = re.sub(r'\[\^(\d+)\]', lambda m: f'<sup class="nref"><a id="r{m.group(1)}" href="#n{m.group(1)}">{m.group(1)}</a></sup>', s)
    if lang == 'la':
        s = re.sub(r'\[p\. (\d+)\]\s*', lambda m: f'<a class="pg" id="p{m.group(1)}" href="{plate(m.group(1))}" title="{EDITOR} p. {m.group(1)}: the printed page">{m.group(1)}</a>', s)
    else:
        s = re.sub(r'\[(\d{1,3})\]\s*', lambda m: f'<span class="pg-en" aria-label="page {m.group(1)}">{m.group(1)}</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'`([^`]+)`', r'\1', s)
    return s.replace('\x00', '*')


def la_html(s, gl):
    s = inline(s, gl, 'la')
    return re.sub(r'\b(MENDACIUM|VERITAS)\.', lambda m: f'<span class="who-la">{m.group(1).lower()}.</span>', s)


def curly(s):
    s = re.sub(r"(\w)'(\w)", '\\1’\\2', s)
    return re.sub(r"(?<=s)'(?=[\s,.;:)]|$)", '’', s)


def cap1(s):
    s = curly(s)
    return s[:1].upper() + s[1:]


def short_title(c):
    return cap1(re.sub(r'[*]', '', TITLE_RE.sub('', c['title'])))


def plate(page):
    return PLATE.format(leaf=int(page) + LEAF_OFFSET)


SPEAK = re.compile(r'(?:^|(?<=[.”"?!] ))(TRUTH|FALSEHOOD)\. ')


def speeches(para, current):
    """Split an English paragraph into (speaker, text) runs; returns runs and the speaker after it."""
    runs, pos = [], 0
    for m in SPEAK.finditer(para):
        if m.start() > pos and para[pos:m.start()].strip():
            runs.append((current, para[pos:m.start()].strip(), False))
        current = m.group(1).lower()
        pos = m.end()
        runs.append((current, None, True))                        # marker: a new speech starts here
    tail = para[pos:].strip()
    out, opening = [], False
    for sp, txt, start in runs:
        if start:
            opening = True
            continue
        out.append((sp, txt, opening)); opening = False
    if tail:
        out.append((current, tail, opening))
    return out, current


# ------------------------------------------------------------------ chunks
def cparts(cid):
    """(chapter, part) of a chunk id or its tail: '12-c' -> ('12', 'c'); 'comp-a' -> ('comp', 'a'); 'prol' -> ('prol', 'a')."""
    n = re.sub(rf'^wyc-{WORK}-', '', cid)
    if m := re.fullmatch(r'pen(\d+)', n):                           # De eucharistia: De penitencia, chapters 1-6
        return ('pen', m.group(1))
    if n == 'quest':
        return ('quest', 'a')
    if re.fullmatch(r'\d+', n):                                     # De off. reg.: chapter 11 is one chunk, no part letter
        return (n, '')
    return ('prol', 'a') if n == 'prol' else tuple(n.split('-')[-2:])


def order_key(f):
    n = re.search(rf'wyc-{WORK}-(\w+(?:-\w)?)\.md', f).group(1)
    if WORK != 'dialogus':                                          # prol first; 01-a … 23-l; comp-a, comp-b last
        ch, part = cparts(n)
        return (-1 if ch == 'prol' else 999 if ch in ('comp', 'reg') else 1000 if ch == 'pen' else 1001 if ch == 'quest' else int(ch), part)
    return (1, n) if n.startswith('epil') else (0, int(n))


def parse(path):
    raw = re.sub(r'\n?<!--.*?-->[ \t]*', '', open(path).read(), flags=re.S)   # working comments stay in the chunk
    fm, body = {}, raw
    if raw.startswith('---'):
        _, front, body = raw.split('---', 2)
        for line in front.splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                fm[k.strip()] = v.strip().strip('"')
    title = re.search(r'^# (.+)$', body, re.M).group(1)
    parts = re.split(r'^## (.+)$', body, flags=re.M)
    sections, sidenotes, notes, transcription = [], [], {}, ''
    for head, text in zip(parts[1::2], parts[2::2]):
        if 'side-notes' in head:                                    # "Pollard's side-notes …" / "Loserth's side-notes …"
            for m in re.finditer(r'^- (\d+)\.(\d+):\s*(.+)$', text, re.M):
                sidenotes.append((int(m.group(1)), int(m.group(2)), m.group(3).strip()))
        elif head.strip() == 'Notes':
            for m in re.finditer(r'^\[\^(\d+)\]:\s*(.+?)(?=^\[\^\d+\]:|\Z)', text, re.M | re.S):
                notes[int(m.group(1))] = re.sub(r'\s*\n\s*', ' ', m.group(2)).strip()
        elif head.strip() == 'Transcription notes':
            transcription = text.strip()
        else:
            sections.append((head.strip(), [p.strip() for p in text.strip().split('\n\n') if p.strip()]))
    return fm, title, sections, sidenotes, notes, transcription


def slug(cid):
    n = cid.split(f'wyc-{WORK}-')[1]
    if WORK != 'dialogus':
        ch, part = cparts(n)
        if ch == 'prol':
            return f'prologus/{part}' if WORK == 'eucharistia' else 'prologus'
        if ch in ('pen', 'quest'):
            return f'penitencia/{int(part)}' if ch == 'pen' else 'questio'
        if ch == 'reg':
            return f'capitula/{part}' if WORK in ('civ-dom-2', 'civ-dom-3b') else f'registrum/{part}'
        return f'compendium/{part}' if ch == 'comp' else f'cap/{int(ch)}/{part}' if part else f'cap/{int(ch)}'
    return f'epilogus/{n[-1]}' if n.startswith('epil') else f'cap/{int(n)}'


# ------------------------------------------------------------------ html
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" '
         'href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?'
         'family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">')


NAV_LABEL = {'incarnacione': 'De incarnacione'}          # the menu's short forms; every other work shows its full name


def nav_works(up):
    """The works menu: every volume in READ_NOW (the live works), in that order, as italic titles."""
    return ''.join(f'<a href="{up}{path}"><i>{NAV_LABEL.get(w, WORKS[w]["name"])}</i></a>' for w, path in READ_NOW.items() if w not in TRACTS) \
        + f'<a href="{up}#polemical-1"><i>Polemical Works</i> I</a><a href="{up}#polemical-2"><i>Polemical Works</i> II</a>'


def page(title, body, depth, desc='', canonical=''):
    up = '../' * depth
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
{f'<link rel="canonical" href="{SITE}/{canonical}">' if canonical is not None else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="Wyclif’s Latin works"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc or OG_DESC)}">{f'<meta property="og:url" content="{SITE}/{canonical}">' if canonical is not None else ''}
<meta property="og:image" content="{SITE}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Wyclif’s Latin works, in English: the Wyclif Society’s Latin beside a new English translation. Wroot Press.">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc or OG_DESC)}"><meta name="twitter:image" content="{SITE}/og.png">
{FONTS}<link rel="icon" href="{up}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{up}style.css?v={ASSET_V}"><script defer src="/_vercel/insights/script.js"></script><script defer src="https://wrootpress.com/shelves.js"></script></head>
<body>
<header class="top"><a class="home" href="{up}">Wyclif’s Latin works</a>
<nav class="aux" aria-label="About"><a href="{up}glossary/">Glossary</a><a href="{up}about/">About this edition</a><a href="{up}rights/">Rights</a></nav>
<nav class="works" aria-label="Works">{nav_works(up)}</nav></header>
<main>{body}</main>
<footer><p>Latin: the Wyclif Society edition (1883–1922), public domain. English, notes and encoding: Wroot Press, <a href="{up}rights/">CC BY-NC 4.0</a>. A working draft.</p></footer>
<script src="{up}site.js?v={ASSET_V}" defer></script>
</body></html>'''


def load_work(name):
    use(name)
    files = sorted((f for f in os.listdir(CHUNKS) if re.match(rf'wyc-{name}-[\w-]+\.md$', f)), key=order_key)
    if len(files) != WORKS[name]['n']:
        sys.exit(f'{name}: expected {WORKS[name]["n"]} chunks, found {len(files)}')
    chunks, speaker = [], None
    for f in files:
        fm, title, sections, sidenotes, notes, trans = parse(os.path.join(CHUNKS, f))
        if 'epil' in f:
            speaker = None                                          # the Epilogue is Wyclif's own voice
        chunks.append(dict(f=f, fm=fm, title=title, sections=sections, sidenotes=sidenotes, notes=notes,
                           trans=trans, slug=slug(fm['chunk_id']), start_speaker=speaker))
        if name == 'dialogus':                                      # only the Dialogus has speakers
            for _, paras in sections:
                for p in paras:
                    if not p.startswith('>'):
                        _, speaker = speeches(p, speaker)
    return chunks


def build():
    gl_rows, gl = glossary()
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):                                    # clear the output, keep the Vercel link
        if name != '.vercel':
            p = os.path.join(OUT, name)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    built = {}
    for name in WORKS:
        chunks, page_to = load_work(name), {}
        for i, c in enumerate(chunks):
            render_chunk(c, i, chunks, gl, page_to)
        (render_work if name == 'dialogus' else render_work_ecclesia)(chunks)
        built[name] = (chunks, page_to)
        print(f'{name}: {len(chunks)} chunks, {len(page_to)} page anchors')
    render_home(built)
    render_glossary(gl_rows)
    render_static(built)
    print(f'built -> {OUT}')


def label(c):
    n = c['fm']['chunk_id'].split('-')[-1]
    if WORK != 'dialogus':
        ch, part = cparts(c['fm']['chunk_id'])
        if ch == 'prol':
            return f'Prologue, part {ord(part) - 96}' if WORK == 'eucharistia' else 'Prologue'
        if ch in ('pen', 'quest'):
            return f'De penitencia, chapter {int(part)}' if ch == 'pen' else 'Questio ad fratres'
        if ch == 'reg':
            return f'{"Capitula" if WORK in ("civ-dom-2", "civ-dom-3b") else "Registrum"}, part {ord(part) - 96}'
        return f'Compendium, part {ord(part) - 96}' if ch == 'comp' else f'Chapter {int(ch)}, part {ord(part) - 96}' if part else f'Chapter {int(ch)}'
    if 'epil' in c['fm']['chunk_id']:
        return 'Epilogue, part ' + ('one' if n == 'a' else 'two')
    return f'Chapter {int(n)}'


def render_chunk(c, i, chunks, gl, page_to):
    depth = 2 + c['slug'].count('/')                               # dialogus/cap/1/ is 3 deep; ecclesia/cap/12/c/ is 4
    root = '../' * (depth - 1)                                      # the work's own index
    words = {'truth': 0, 'falsehood': 0, None: 0}
    speaker = c['start_speaker']
    rows = []
    cur_page = int(re.match(r'(\d+)', c['fm']['pages']).group(1))
    side = list(c['sidenotes'])
    for head, paras in c['sections']:
        if head == 'Headnote':
            rows.append('<section class="headnote"><h2>About this chapter</h2>' +
                        ''.join(f'<p>{inline(p, gl)}</p>' for p in paras) + '</section>')
            continue
        m = re.match(r'(.*?)\s*·\s*([\d.–-]+)$', head)
        htxt, hrange = (m.group(1), m.group(2)) if m else (head, '')
        rows.append(f'<h2 class="sec">{inline(htxt, gl)}<span class="range">{hrange}</span></h2>')
        group_la, group_en = None, []

        def flush():
            nonlocal group_la, group_en, cur_page
            if group_la is None and not group_en:
                return
            pages = [int(p) for p in re.findall(r'\[p\. (\d+)\]', group_la or '')]
            span = set([cur_page] + pages)
            mine = [s for s in side if s[0] in span]
            for s in mine:
                side.remove(s)
            if pages:
                cur_page = pages[-1]
            for p in pages:
                page_to.setdefault(p, f"{c['slug']}/#p{p}")
            rail = ''.join(f'<p class="sn"><span class="sn-at">{s[0]}.{s[1]}</span> {inline(s[2], gl)}</p>' for s in mine)
            la = f'<div class="la" lang="la">{la_html(group_la.strip(), gl)}</div>' if group_la else '<div class="la"></div>'
            en = ''.join(group_en)
            rows.append(f'<div class="passage"><aside class="rail">{rail}</aside>{la}<div class="en">{en}</div></div>')
            group_la, group_en = None, []

        for p in paras:
            if p.startswith('>'):
                flush()
                group_la = ' '.join(l.lstrip('> ').strip() for l in p.splitlines())
            else:
                text = re.sub(r'\s*\n\s*', ' ', p)
                runs, speaker = speeches(text, speaker) if WORK == 'dialogus' else ([(None, text, False)], None)
                for sp, t, opening in runs:
                    words[sp] += len(re.sub(r'\{g:[^}]*\}|\[\^\d+\]', '', t).split())
                    who = f'<span class="who">{"Truth" if sp == "truth" else "Falsehood"}.</span> ' if opening and sp else ''
                    cls = sp or 'author'
                    group_en.append(f'<p class="sp {cls}{" open" if opening else ""}">{who}{inline(t, gl)}</p>' if WORK == 'dialogus'
                                    else f'<p>{inline(t, gl)}</p>')
        flush()
    c['words'] = words
    notes = ''.join(f'<li id="n{n}"><a class="back" href="#r{n}" aria-label="Back to the text">{n}</a> '
                    f'{inline(re.sub(r"^\*\*[A-Z/]+\.\*\*\s*", "", t), gl)}</li>' for n, t in sorted(c['notes'].items()))
    trans = ''
    if c['trans']:
        trans = ('<details class="trans"><summary>How the Latin of this chapter was established</summary>' +
                 trans_html(c['trans'], gl) + '</details>')
    prev_ = chunks[i - 1] if i else None
    next_ = chunks[i + 1] if i + 1 < len(chunks) else None
    pn = '<nav class="pn">' + (f'<a rel="prev" href="{root}{prev_["slug"]}/">{label(prev_)}</a>' if prev_ else '<span></span>') + \
         (f'<a rel="next" href="{root}{next_["slug"]}/">{label(next_)}</a>' if next_ else '') + '</nav>'
    heading = TITLE_RE.sub('', c['title'])
    wname = WORKS[WORK]['name']
    body = (f'<article class="chapter"><header class="ch-head"><p class="ch-n"><a href="{root}"><i>{wname}</i></a>, {label(c) if label(c)[:2] in ('De', 'Qu') else label(c)[0].lower() + label(c)[1:]}</p>'
            f'<h1>{inline(heading[0].upper() + heading[1:], gl)}</h1>'
            f'<p class="ch-pages">{EDITOR} pp. {c["fm"]["pages"]}</p></header>'
            f'<div class="cols-head" aria-hidden="true"><span></span><span>Latin</span><span>English</span></div>'
            + ''.join(rows) +
            (f'<section class="notes"><h2>Notes</h2><ol>{notes}</ol>{trans}</section>' if notes else '') +
            pn + '</article>')
    d = os.path.join(WOUT, c['slug'])
    os.makedirs(d, exist_ok=True)
    desc = f'{label(c)} of Wyclif’s {wname} ({WORKS[WORK]["year"]}), Latin and English: {re.sub(r"[*]", "", heading)}.'
    open(os.path.join(d, 'index.html'), 'w').write(page(f'{label(c)}: {re.sub(r"[*]", "", heading)} · Wyclif, {wname}', body, depth, desc, f"{WORK}/{c['slug']}/"))


def trans_html(text, gl):
    """Top-level '- ' bullets (continuation lines joined), nested '  - ' bullets as a sub-list."""
    out = []
    for item in re.split(r'\n(?=- |\S)', text.strip()):
        item = item.strip()
        if not item or re.match(r'^-?\s*\*\*Pilot vs scaffold', item):   # internal pilot-to-draft comparison
            continue
        head, *subs = re.split(r'\n\s+- ', item)
        head = re.sub(r'\s*\n\s*', ' ', re.sub(r'^-\s*', '', head))
        sub = ''.join(f'<li>{inline(re.sub(r"\s*\n\s*", " ", s), gl)}</li>' for s in subs)
        out.append(f'<li>{inline(head, gl)}{f"<ul>{sub}</ul>" if sub else ""}</li>')
    return '<ul>' + ''.join(out) + '</ul>'


def downloads():
    """Download line for the current work; copies its PDFs (built by site/pdf.py into ~/wyclif/pdf) next to the pages."""
    items = []
    for ed, label in (('bilingual', 'Latin and English'), ('english', 'English only')):
        src = os.path.join(ROOT, 'pdf', f'{WORK}-{ed}.pdf')
        if os.path.exists(src):
            os.makedirs(WOUT, exist_ok=True)
            shutil.copy(src, os.path.join(WOUT, f'wyclif-{WORK}-{ed}.pdf'))
            items.append(f'<a href="wyclif-{WORK}-{ed}.pdf" download>{label} (PDF, {os.path.getsize(src) / 1e6:.1f} MB)</a>')
    return f'<p class="dl">Download: {" · ".join(items)}</p>' if items else ''


def render_work(chunks):
    maxw = max(sum(c['words'].values()) for c in chunks)
    groups = [(t, [c for c in chunks if 'epil' not in c['f'] and a <= int(c['fm']['chunk_id'].split('-')[-1]) <= b]) for t, a, b in MOVEMENTS]
    groups.append(('Epilogue', [c for c in chunks if 'epil' in c['f']]))
    strip = []
    for t, cs in groups:
        cols = []
        for c in cs:
            w = c['words']; tot = sum(w.values())
            segs = ''.join(f'<span class="seg {k or "author"}" style="flex-grow:{v}"></span>' for k, v in
                           (('falsehood', w['falsehood']), ('truth', w['truth']), (None, w[None])) if v)
            n = c['fm']['chunk_id'].split('-')[-1]
            short = n.upper()[-1] if 'epil' in c['f'] else str(int(n))
            title = short_title(c)
            cols.append(f'<a class="col" href="{c["slug"]}/" style="--h:{tot / maxw:.3f}" '
                        f'title="{html.escape(label(c))}: {html.escape(title)} ({tot:,} words)">'
                        f'<span class="bar">{segs}</span><span class="cn">{short}</span></a>')
        strip.append(f'<div class="mv"><div class="cols">{"".join(cols)}</div><p class="mv-t">{t}</p></div>')
    toc = []
    for t, cs in groups:
        toc.append(f'<h3>{t}</h3><ol class="toc">' + ''.join(
            f'<li><a href="{c["slug"]}/"><span class="toc-n">{label(c)}</span> '
            f'<span>{html.escape(short_title(c))}</span></a></li>' for c in cs) + '</ol>')
    body = f'''<section class="hero">
<h1 class="title"><span class="t-la">Dialogus</span><span class="t-sub">sive Speculum Ecclesie Militantis</span></h1>
<p class="lede">John Wyclif’s dialogue between Truth and Falsehood on whether the church should own property,
written in 1379. The Latin of Alfred Pollard’s edition, with a new English translation and notes.</p>
{downloads()}
<figure class="strip" aria-label="The Dialogus chapter by chapter">
<div class="mvs">{"".join(strip)}</div>
<p class="mv-legend">In Pollard’s divisions: the case from scripture (1–10), Falsehood’s appeals to authority (11–23), practical objections (24–33), conclusion (34–36), Epilogue.</p>
<figcaption>Each column is a chapter, as tall as it is long. <span class="key truth">Truth</span> speaks in russet, the colour of
the undyed gowns of Wyclif’s poor priests, and <span class="key falsehood">Falsehood</span> in gilt, the endowed church’s gold.
<span class="key author">Grey</span> is Wyclif in his own voice, in the prologue and the Epilogue. Falsehood gets a few lines at a time,
and in a dozen chapters none at all; Truth answers at length. After the third chapter, Pollard notes, “Veritas is Wyclif, and Wyclif only.”</figcaption>
</figure></section>
<section class="contents"><h2>Contents</h2>{"".join(toc)}</section>'''
    os.makedirs(WOUT, exist_ok=True)
    open(os.path.join(WOUT, 'index.html'), 'w').write(page('Dialogus: Latin and English · Wyclif', body, 1,
        'John Wyclif’s Dialogus sive Speculum Ecclesie Militantis (1379): the Latin of Pollard’s edition with a new English translation and notes.', ''))


def render_work_ecclesia(chunks):
    chapters = {}
    for c in chunks:
        ch = cparts(c['fm']['chunk_id'])[0]
        chapters.setdefault('Prologue' if ch == 'prol' else 'Compendium' if ch == 'comp' else ('Capitula' if WORK in ('civ-dom-2', 'civ-dom-3b') else 'Registrum') if ch == 'reg' else 'De eucharistia et penitencia' if ch == 'pen'
                            else 'Questio ad fratres' if ch == 'quest' else int(ch), []).append(c)
    toc, words = [], 0
    for ch, cs in chapters.items():
        p0 = int(re.match(r'(\d+)', cs[0]['fm']['pages']).group(1))
        p1 = int(re.search(r'(\d+)\.\d+$', cs[-1]['fm']['pages']).group(1))
        words += sum(sum(c['words'].values()) for c in cs)
        def item(c):                                                # the label inside a group: Part 2 / Chapter 3 / the single text
            ch_, part = cparts(c['fm']['chunk_id'])
            return f'Chapter {int(part)}' if ch_ == 'pen' else 'Text' if ch_ == 'quest' else f'Part {ord(part) - 96}' if part else 'Whole chapter'
        toc.append(f'<h3>{ch if isinstance(ch, str) else f"Chapter {ch}"}<span class="range"> · {EDITOR} {f"p. {p0}" if p0 == p1 else f"pp. {p0}–{p1}"}</span></h3><ol class="toc">' + ''.join(
            f'<li><a href="{c["slug"]}/"><span class="toc-n">{item(c)}</span> '
            f'<span>{html.escape(short_title(c))}</span></a></li>' for c in cs) + '</ol>')
    w = WORKS[WORK]
    nch = sum(1 for k in chapters if not isinstance(k, str))
    lede = w['lede'].format(chapters=nch, parts=sum(len(v) for k, v in chapters.items() if not isinstance(k, str)), words=words // 1000 * 1000)
    body = f'''<section class="hero">
<h1 class="title"><span class="t-la">{w['name']}</span><span class="t-sub">{w['sub']}</span></h1>
<p class="lede">{lede}</p>
{downloads()}</section>
<section class="contents"><h2>Contents</h2>{"".join(toc)}</section>'''
    os.makedirs(WOUT, exist_ok=True)
    open(os.path.join(WOUT, 'index.html'), 'w').write(page(f'{w["name"]}: Latin and English · Wyclif', body, 1,
        f'John Wyclif’s {w["name"]} ({w["year"]}): the Latin of {w["editor"]}’s edition with a new English translation and notes.', f'{WORK}/'))


# Display titles for the shelf, from the title pages (catalog/volumes.json keeps the working notes).
SHELF_TITLES = {
    'polemical-1': 'Polemical Works I', 'polemical-2': 'Polemical Works II', 'compositione': 'De compositione hominis',
    'civ-dom-1': 'De civili dominio I', 'ecclesia': 'De ecclesia', 'dialogus': 'Dialogus', 'incarnacione': 'De benedicta incarnacione',
    'sermones-1': 'Sermones I', 'officio-regis': 'De officio regis', 'sermones-2': 'Sermones II', 'apostasia': 'De apostasia',
    'sermones-3': 'Sermones III', 'dominio-divino': 'De dominio divino', 'sermones-4': 'Sermones IV', 'ente-praed': 'De ente praedicamentali',
    'eucharistia': 'De eucharistia', 'blasphemia': 'De blasphemia', 'logica-1': 'De logica I', 'opus-evang-1': 'Opus evangelicum I–II',
    'opus-evang-2': 'Opus evangelicum III–IV', 'logica-2': 'De logica II', 'simonia': 'De simonia', 'logica-3': 'De logica III',
    'civ-dom-2': 'De civili dominio II', 'misc-phil-1': 'Miscellanea philosophica I', 'civ-dom-3a': 'De civili dominio III, part 1',
    'civ-dom-3b': 'De civili dominio III, part 2', 'misc-phil-2': 'Miscellanea philosophica II', 'veritate': 'De veritate sacrae scripturae I–III',
    'potestate-pape': 'De potestate pape', 'ente-excerpta': 'De ente librorum duorum', 'opera-minora': 'Opera minora', 'mandatis': 'De mandatis divinis',
}
PARTIAL = set()                                      # works with only part translated (shelf/catalogue wording)
READ_NOW = {'dialogus': 'dialogus/', 'ecclesia': 'ecclesia/', 'potestate-pape': 'potestate-pape/', 'incarnacione': 'incarnacione/', 'eucharistia': 'eucharistia/', 'civ-dom-1': 'civ-dom-1/', 'civ-dom-2': 'civ-dom-2/', 'officio-regis': 'officio-regis/', 'apostasia': 'apostasia/', 'civ-dom-3a': 'civ-dom-3a/', 'civ-dom-3b': 'civ-dom-3b/', 'blasphemia': 'blasphemia/'}
READ_NOW |= {w: f'{w}/' for w in TRACTS}
# a volume of several works, some of them here: shelf slug -> (address, what can be read)
SHELF_PART = {'polemical-1': ('#polemical-1', 'All eleven tracts in Latin and English'),
              'polemical-2': ('#polemical-2', 'All fifteen tracts in Latin and English')}


def render_home(built):
    chunks, e_chunks, p_chunks, i_chunks, u_chunks = built['dialogus'][0], built['ecclesia'][0], built['potestate-pape'][0], built['incarnacione'][0], built['eucharistia'][0]
    vols = json.load(open(os.path.join(ROOT, 'catalog', 'volumes.json')))
    leaves = {k: int(v) for k, v in json.load(open(os.path.join(ROOT, 'catalog', 'leaves.json'))).items()}
    vols.sort(key=lambda v: (int(v['year'][:4]), v['queue']))
    total = sum(leaves[v['slug']] for v in vols)
    spines, rows = [], []
    for v in vols:
        s, n = v['slug'], leaves[v['slug']]
        if s.startswith('civ-dom'):                                  # the catalogue lists all four volumes' editors together
            v['editor'] = 'R. L. Poole' if s == 'civ-dom-1' else 'J. Loserth'
        title = SHELF_TITLES[s]
        href, partly = READ_NOW.get(s), ''
        if s in SHELF_PART:
            href, partly = SHELF_PART[s]
        inner = f'<span class="sp-t">{html.escape(title)}</span>'
        part = s in PARTIAL
        tip = f'{title}, ed. {v["editor"]}, {v["year"]}' + ((f' ({partly[0].lower() + partly[1:]})' if partly else ' (chapter I in English)' if part else ' (Latin and English)') if href else '')
        spines.append(f'<a class="spine read" href="{href}" style="flex-grow:{n}" title="{html.escape(tip)}">{inner}</a>' if href else
                      f'<span class="spine" style="flex-grow:{n}" title="{html.escape(tip)}">{inner}</span>')
        status = (f'<a href="{href}">{partly or ("Chapter I in English" if part else "Latin and English")}</a>') if href else 'Latin only, for now'
        rows.append(f'<tr{" class=read" if href else ""}><td class="v-y">{v["year"]}</td><td class="v-t"><i>{html.escape(title)}</i></td>'
                    f'<td class="v-e">{html.escape(v["editor"])}</td><td class="v-s">{status}</td></tr>')
    d_words = sum(sum(c['words'].values()) for c in chunks)
    e_words = sum(sum(c['words'].values()) for c in e_chunks)
    p_words = sum(sum(c['words'].values()) for c in p_chunks)
    i_words = sum(sum(c['words'].values()) for c in i_chunks)
    u_words = sum(sum(c['words'].values()) for c in u_chunks)
    c_words = sum(sum(c['words'].values()) for c in built['civ-dom-1'][0])
    r_words = sum(sum(c['words'].values()) for c in built['officio-regis'][0])
    a_words = sum(sum(c['words'].values()) for c in built['apostasia'][0])
    c2_words = sum(sum(c['words'].values()) for c in built['civ-dom-2'][0])
    t_words = sum(sum(c['words'].values()) for c in built['civ-dom-3a'][0])
    t2_words = sum(sum(c['words'].values()) for c in built['civ-dom-3b'][0])
    bl_words = sum(sum(c['words'].values()) for c in built['blasphemia'][0])
    def tract_card(w):
        words = sum(sum(c['words'].values()) for c in built[w][0])
        chs = len({cparts(c['fm']['chunk_id'].removeprefix(f'wyc-{w}-'))[0] for c in built[w][0]})
        return (f'<a class="work-card" href="{w}/"><span class="wc-t"><i>{WORKS[w]["name"]}</i></span><span class="wc-s">{WORKS[w]["sub"]}</span>\n'
                f'<span class="wc-d">{WORKS[w]["card"]}\n{"one chapter" if chs == 1 else f"{chs} chapters"}, about {round(words, -2 if words > 950 else -1):,} words of English.</span></a>')
    tract_cards, tract_cards_2 = ('\n'.join(tract_card(w) for w in ts) for ts in (TRACTS_1, TRACTS_2))
    body = f"""<section class="hero">
<h1 class="title"><span class="t-la">Wyclif</span><span class="t-sub">The Latin works, in English</span></h1>
<p class="lede">John Wyclif (c. 1330–1384) wrote in Latin. The Wyclif Society printed his Latin works in {len(vols)} volumes
between 1883 and 1922, and most of them have never been translated into English in full. This site sets the Society’s
Latin beside a new English translation, one work at a time. Eleven are ready to read now, below, <i>De civili dominio</i> complete in its three books, and all twenty-six tracts of the <i>Polemical Works</i>, in two volumes.</p>
<figure class="shelf" aria-label="The Wyclif Society edition as a shelf of {len(vols)} volumes">
<div class="spines">{''.join(spines)}</div>
<figcaption>The Society’s edition on one shelf, in order of publication, each volume as thick as it is long
(about {round(total, -3):,} scanned pages in all). The dark spines can be read here now: <a href="ecclesia/"><i>De ecclesia</i></a>
(Loserth, 1886), the <a href="dialogus/"><i>Dialogus</i></a> (Pollard, 1886), <a href="incarnacione/"><i>De benedicta incarnacione</i></a> (Harris, 1886), <a href="eucharistia/"><i>De eucharistia</i></a> (Loserth, 1892), <a href="potestate-pape/"><i>De potestate pape</i></a> (Loserth, 1907), <a href="civ-dom-1/"><i>De civili dominio</i> I</a> (Poole, 1885) and <a href="civ-dom-2/">II</a> (Loserth, 1900), <a href="officio-regis/"><i>De officio regis</i></a> (Pollard and Sayle, 1887), <a href="apostasia/"><i>De apostasia</i></a> (Dziewicki, 1889), <a href="blasphemia/"><i>De blasphemia</i></a> (Dziewicki, 1893), the tracts of the <i>Polemical Works</i>, <a href="#polemical-1">volume I</a> and <a href="#polemical-2">volume II</a> (Buddensieg, 1883), and both volumes of <i>De civili dominio</i> III, <a href="civ-dom-3a/">chapters I–XVIII</a> (Loserth, 1903) and <a href="civ-dom-3b/">chapters XIX–XXVII</a> (Loserth, 1904).</figcaption>
</figure></section>
<section class="now"><h2>Read now</h2>
<div class="now-cards">
<a class="work-card" href="ecclesia/"><span class="wc-t"><i>De ecclesia</i></span><span class="wc-s">On the Church</span>
<span class="wc-d">What the church is, who belongs to it, and what its bishops may claim. Written in 1378–79;
23 chapters, about {e_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="potestate-pape/"><span class="wc-t"><i>De potestate pape</i></span><span class="wc-s">On the Power of the Pope</span>
<span class="wc-d">What power is, and what the pope's is: Peter's primacy, papal election, the endowment and Antichrist. Written in 1379;
12 chapters, about {p_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="dialogus/"><span class="wc-t"><i>Dialogus</i></span><span class="wc-s">The Mirror of the Church Militant</span>
<span class="wc-d">Truth and Falsehood argue over whether the church should own property. Written in 1379;
36 chapters and an Epilogue, about {d_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="incarnacione/"><span class="wc-t"><i>De benedicta incarnacione</i></span><span class="wc-s">On the Blessed Incarnation</span>
<span class="wc-d">Whether the humanity the Word assumed is Christ, and so whether Christ is a creature. An early work of the schools;
a prologue and 13 chapters, about {i_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="eucharistia/"><span class="wc-t"><i>De eucharistia</i></span><span class="wc-s">On the Eucharist</span>
<span class="wc-d">What the consecrated host is, and why the bread does not cease to be bread: Wyclif’s denial of transubstantiation, which Oxford condemned.
Nine chapters, with <i>De penitencia</i> and the <i>Questio</i>, about {u_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="civ-dom-1/"><span class="wc-t"><i>De civili dominio</i> I</span><span class="wc-s">On Civil Lordship, Book I</span>
<span class="wc-d">All just lordship rests on grace: the unjust man is lord of nothing, the just man lord of all. Gregory XI condemned articles drawn from it in 1377. c. 1375–76;
a prologue and 44 chapters, about {c_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="civ-dom-2/"><span class="wc-t"><i>De civili dominio</i> II</span><span class="wc-s">On Civil Lordship, Book II</span>
<span class="wc-d">Lords may take back the wealth of clergy who misuse it: the case defended from English law, the correction of bishops and popes, and then against going to law and to war. c. 1377;
18 chapters and the manuscript’s table of chapters, about {c2_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="officio-regis/"><span class="wc-t"><i>De officio regis</i></span><span class="wc-s">On the Office of the King</span>
<span class="wc-d">The king’s power is from God; he is owed obedience by clergy and laity, and has charge of the clergy’s temporal goods. Written in 1379;
12 chapters, about {r_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="apostasia/"><span class="wc-t"><i>De apostasia</i></span><span class="wc-s">On Apostasy</span>
<span class="wc-d">The friars' private religions as apostasy from the religion of Christ, and then the eucharist: why the bread is not an accident without a subject. c. 1380;
17 chapters, about {a_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="civ-dom-3a/"><span class="wc-t"><i>De civili dominio</i> III, chapters I–XVIII</span><span class="wc-s">On Civil Lordship, Book III</span>
<span class="wc-d">Religion and the orders, and what the clergy may own: Christ the head of every order, tithes, endowment and begging, and the quarrel over Christ’s poverty with John XXII and FitzRalph. c. 1377–78;
Loserth’s first volume, about {t_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="civ-dom-3b/"><span class="wc-t"><i>De civili dominio</i> III, chapters XIX–XXVII</span><span class="wc-s">On Civil Lordship, Book III</span>
<span class="wc-d">The endowment, the lords’ right to take back abused alms, and a treatise on sin: venial and mortal, original sin, and what Christ’s merit takes away. Then testaments and suffrages for the dead. c. 1377–78;
Loserth’s second volume and the manuscript’s table of chapters, about {t2_words // 1000 * 1000:,} words of English.</span></a>
<a class="work-card" href="blasphemia/"><span class="wc-t"><i>De blasphemia</i></span><span class="wc-s">On Blasphemy</span>
<span class="wc-d">Blasphemy rooted in the Roman curia and followed down the church as twelve torturers, from the cardinals to the friars and pardoners, with confession, the eucharist and the rising of 1381. c. 1381;
18 chapters, about {bl_words // 1000 * 1000:,} words of English.</span></a>
</div></section>
<section class="now" id="polemical-1"><h2>The tracts of <i>Polemical Works</i> I</h2>
<div class="now-cards">
{tract_cards}
</div></section>
<section class="now" id="polemical-2"><h2>The tracts of <i>Polemical Works</i> II</h2>
<div class="now-cards">
{tract_cards_2}
</div></section>
<section class="catalogue"><h2>The Wyclif Society edition</h2>
<table class="vols"><thead><tr><th>Year</th><th>Volume</th><th>Editor</th><th>On this site</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
</section>"""
    open(os.path.join(OUT, 'index.html'), 'w').write(page('Wyclif’s Latin works, in English', body, 0,
        'The Latin works of John Wyclif, as the Wyclif Society printed them (1883–1922), with a new English translation, work by work.', ''))


def render_glossary(rows):
    secs, out = {}, []
    for r in rows:
        secs.setdefault(r['section'], []).append(r)
    for (letter, name), rs in secs.items():
        out.append(f'<h2>{html.escape(name)}</h2><dl class="gloss">' + ''.join(
            f'<div><dt lang="la">{inline(r["la"], {})}</dt><dd><span class="g-en">{inline(r["en"], {})}</span>'
            f'{f"<span class=g-note>{inline(r["note"], {})}</span>" if r["note"].strip() else ""}</dd></div>' for r in rs) + '</dl>')
    body = ('<article class="prose wide"><h1>Glossary</h1><p>One Latin term, one English rendering, throughout. '
            'Wyclif’s arguments turn on his words coming back, so the translation keeps them recognisable. '
            'In the text, a dotted underline marks a glossary term; hover over it or focus it to see the Latin.</p>' + ''.join(out) + '</article>')
    d = os.path.join(OUT, 'glossary'); os.makedirs(d)
    open(os.path.join(d, 'index.html'), 'w').write(page('Glossary · Wyclif’s Latin works', body, 1, 'The fixed English renderings of Wyclif’s key terms.', 'glossary/'))


def render_static(built):
    src = os.path.join(ROOT, 'site', 'static')
    for name in os.listdir(src):
        if name.endswith('.html'):
            d = os.path.join(OUT, name[:-5]); os.makedirs(d)
            title, _, body = open(os.path.join(src, name)).read().partition('\n')
            open(os.path.join(d, 'index.html'), 'w').write(page(title + ' · Wyclif’s Latin works', body, 1, title, name[:-5] + '/'))
        else:
            shutil.copy(os.path.join(src, name), OUT)
    urls = ['']
    for name, (chunks, page_to) in built.items():
        for p, target in page_to.items():                               # /dialogus/p/27/ -> the chapter, at page 27
            d = os.path.join(OUT, name, 'p', str(p)); os.makedirs(d)
            open(os.path.join(d, 'index.html'), 'w').write(
                f'<!doctype html><meta charset="utf-8"><title>Page {p}</title><link rel="canonical" href="{SITE}/{name}/{target}">'
                f'<meta http-equiv="refresh" content="0; url=../../{target}"><a href="../../{target}">{WORKS[name]["editor"]} p. {p}</a>')
        urls += [f'{name}/'] + [f"{name}/{c['slug']}/" for c in chunks]
    urls += ['glossary/', 'about/', 'rights/']
    json.dump({'redirects': [{'source': '/cap/(.*)', 'destination': '/dialogus/cap/$1', 'permanent': True},
                             {'source': '/epilogus/(.*)', 'destination': '/dialogus/epilogus/$1', 'permanent': True},
                             {'source': '/p/(.*)', 'destination': '/dialogus/p/$1', 'permanent': True}]},
              open(os.path.join(OUT, 'vercel.json'), 'w'), indent=1)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        ''.join(f'<url><loc>{SITE}/{u}</loc></url>' for u in urls) + '</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')


if __name__ == '__main__':
    build()
