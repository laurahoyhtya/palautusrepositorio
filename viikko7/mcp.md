# Playwright MCP -raportti

## Testaus

Agentti käynnisti paikallisen sovelluksen, kun ensimmäinen selainavaus epäonnistui palvelimen puuttumisen vuoksi. Playwright MCP toimi tämän jälkeen: agentti testasi kaikki pelimuodot, kierrosten pisteytyksen, virheellisen siirron, pelin lopetuksen sekä työpöytä- ja mobiilinäkymän. Pelin toiminta vastasi odotuksia. Selaimen konsolissa näkyi yksi sovelluksen käyttöä estämätön virhe: `/favicon.ico` palautti 404:n.

Lisäsin valitulle siirtovaihtoehdolle korostetun taustan ja reunuksen. Agentin selaintarkistus vahvisti sekä tyylin että pelin vuoronvaihdon ja pisteytyksen toimivuuden.

## Skillin valikoituminen

Agentti otti `ui-testaus`-skillin käyttöön ilman erillistä pyyntöä. Käyttöliittymätestausta koskeva pyyntöni vastasi suoraan skillin kuvausta, jossa mainitaan selaintestaus Playwright MCP:llä. Täsmällinen kuvaus auttoi agenttia tunnistamaan skillin tarpeelliseksi. Skillin ohjeet puolestaan määrittivät testattavat käyttöpolut ja sen, että onnistuminen varmistetaan selaimessa eikä pelkillä HTTP-pyynnöillä.

## Skill, prompt ja ohje

- **Skill** antaa erikoistuneeseen tai toistuvaan tehtävään toimintatavan; kuvaus auttaa agenttia valitsemaan sen automaattisesti.
- **Prompt-tiedosto** käynnistää käyttäjän valitseman tehtäväpohjan tai ohjatun työnkulun.
- **Ohjetiedosto** määrittää projektin yleiset käytännöt, kuten komennot, arkkitehtuurin ja tyylin.

Siis skill ohjaa, miten työ tehdään; prompt kertoo, mikä tehtävä käynnistetään; ohje kertoo, mitä projektissa tulee yleisesti noudattaa.
