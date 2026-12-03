# Raportti agentin käytöstä

## Päädyttiinkö toimivaan ratkaisuun?

Kyllä. Peli päättyy nyt, kun jommallakummalla pelaajalla on vähintään kolme
voittoa ja vähintään kahden voiton johto. Varmistin toiminnan Robot Frameworkin
HTTP-testeillä: kaikki 15 testiä läpäisivät, kun testit ajettiin päivitetyllä
sovellusprosessilla. Lisäksi Python-koodin käännöstarkistus ja diff-tarkistus
onnistuivat.

Ensimmäinen testiajo osui portissa 8000 jo käynnissä olleeseen vanhaan
palvelinprosessiin, joten neljä uutta testiä epäonnistui vanhan säännön takia.
Kun käynnistin päivitetyn sovelluksen erilliselle portille ja ajoin testit sitä
vasten, kaikki testit menivät läpi. Tästä opin, että palvelin täytyy käynnistää
uudelleen koodimuutoksen jälkeen.

## Kuinka paljon agenttia piti ohjata?

Ohjausta tarvittiin jonkin verran. Kerroin projektin vaatimuksista ja
testaustavasta, täsmensin myöhemmin pelin päättymisehdon ja huomasin, kun agentti
jätti aiemmin yhden muutetun tiedoston pois muutosten yhteenvedosta. Lisäksi
testiajojen yhteydessä piti selvittää portin 8000 käyttö ja vanhan
palvelinprosessin vaikutus tuloksiin. Agentti toteutti koodimuutokset, mutta
minun piti tarkistaa, että raportointi ja testaus vastasivat oikeasti tehtyä
muutosta.

## Kuinka hyviä testit olivat?

Robot Framework -testit olivat hyödyllisiä ja kattoivat keskeiset
verkkokäyttöliittymän toiminnot. Uuden päättymissäännön testeissä tarkistettiin
molemmat pelaajat, vähimmäisvoittomäärä, kahden voiton johto, tasapelit sekä se,
ettei päättynyttä peliä voi jatkaa. Testit ajettiin HTTP-pyyntöinä, joten ne
eivät testanneet graafisen selaimen käyttöä.

## Koodin ymmärrettävyys ja muutokset aiempaan koodiin

Koodi on ymmärrettävää. Pisteiden kirjaaminen pysyy tuomarilla ja yhteinen
pelisääntö peliluokassa; CLI ja web-käyttöliittymä käyttävät samaa
päättymisehtoa. Aiempi viiden voiton ehto vaihdettiin kahdeksi selkeäksi
vaatimukseksi: vähintään kolme voittoa ja kahden voiton johto. Myös CLI:n ja
web-sivun ohjetekstit sekä testit päivitettiin.

Tehdasfunktioon tehtiin aiemmin pieni erillinen parannus: se hyväksyy nyt vain
pelimuotojen täsmälliset tunnukset sen sijaan, että se valitsisi pelimuodon
syötteen loppuosan perusteella.

## Oliko muutoksen tekeminen helppoa?

Itse päättymisehdon muuttaminen oli suoraviivaista, koska sääntö oli keskitetty
yhteiseen peliluokkaan. Työhön kuului kuitenkin myös käyttöliittymätekstien,
projektiohjeen ja testien päivittäminen. Testauksen yhteydessä vanha
palvelinprosessi aiheutti ensin harhaanjohtavia virheitä, joten oikean
sovellusversion varmistaminen oli tärkeä osa tehtävää.

## Noudattiko agentti prompt-tiedoston ohjeita?

Agentti noudatti `.github/copilot-instructions.md`-tiedoston ohjeita:
pelisääntö pidettiin yhteisessä peliluokassa, web-reitit käyttivät samaa
pelilogiikkaa ja testit ajettiin projektin RobotCode-komennolla. Varmistin
tämän tarkistamalla ohjetiedoston sekä muutetut koodi- ja testitiedostot.
Prompt-tiedoston pelisääntökuvaus piti päivittää, koska siinä mainittiin
aiempi viiden voiton raja.

## Mitä katselmointi löysi?

Peli-istunnot saattoivat jäädä palvelimen muistiin, jos käyttäjä poistui
lopettamatta peliä. Lisäksi parannetun tekoälyn oppimista ja muistin
vanhenemista ei ollut testattu. Nämä puutteet on sittemmin korjattu.
Tietoturvakatselmoinnissa ei löytynyt huomautettavaa.

## Mitä uutta opin?

Opin, että pelin päättymisehto kannattaa pitää yhdessä paikassa, jotta eri
käyttöliittymät eivät toteuta sääntöä eri tavoin. Testeissä on tärkeää tarkistaa
raja-arvot erikseen: kolme voittoa ilman kahden voiton johtoa ei vielä riitä,
ja vastaavasti kahden voiton johto alle kolmella voitolla ei riitä.
Verkkotestien tuloksiin vaikuttaa myös se, mikä sovellusversio palvelimella
todella pyörii.
