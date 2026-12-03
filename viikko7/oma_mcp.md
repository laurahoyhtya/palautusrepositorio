# Oma MCP-palvelin

## Työkalujen käyttö

Palvelimelle lisättiin `team_players`-työkalu, joka listaa yhden joukkueen pelaajat, sekä `query_players`-työkalu, joka käsittelee kyselykielen merkkijonon parserin avulla. Parserin kolme testiä menivät läpi, ja MCP-palvelimen Python-moduuli kääntyi onnistuneesti.

Agentti käytti työkaluja oikein. Se valitsi `team_players`, kun pyysin koko joukkueen pelaajalistaa, ja `query_players`, kun pyyntö sisälsi tilastorajoitteita, kuten vähintään 40 maalia.

## Docstringien vaikutus

Docstringit välittyvät MCP-työkalujen kuvauksiksi. `team_players`-työkalun kuvausta täsmennettiin ohjeella käyttää sitä koko joukkueen listaukseen ja valita tilastorajauksissa `query_players`. Tämä antaa agentille selkeämmän vihjeen työkalun valintaan. `query_players`-kuvauksessa kerrotaan lisäksi kyselykielen ehdot, operaattorit ja `and`-operaattorin etusija `or`-operaattoriin nähden. Tällainen kuvaus vähentää väärän työkalun tai virheellisen syntaksin käyttöä.

## Turvallisuusriskit

Jos palvelin voisi muuttaa dataa, virheellinen tai liian laaja työkalukutsu voisi poistaa tai ylikirjoittaa tietoja. Käyttöoikeudet kannattaa rajata pienimpään tarpeelliseen tasoon, muutokset validoida ja merkittävät tai peruuttamattomat toiminnot varmistaa käyttäjältä. Muutoksista olisi hyvä jäädä loki, ja palautus- tai peruutuskeino pitää suunnitella etukäteen.

Epäluotettavasta lähteestä haettu data voi olla väärää, vanhentunutta tai tarkoituksellisesti manipuloitua. Jos data sisältää agentille suunnattuja ohjeita, se voi aiheuttaa prompt injection -riskin: agentti saattaa käsitellä lähdetekstiä ohjeena eikä datana. Lähteet kannattaa rajata ja niiden sisältö validoida; dataa ei pidä antaa ohittaa järjestelmäohjeita tai paljastaa salaisuuksia. Myös palvelimen hakemat ja palauttamat tiedot kannattaa minimoida tehtävän kannalta tarpeelliseen.