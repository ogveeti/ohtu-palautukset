# Pelaajatilastojen kyselykieli

`parse()` muuntaa merkkijonon matcheriksi, jonka voi antaa suoraan `Statistics.matches()`-metodille. Metodi palauttaa ehdot täyttävät pelaajat aineiston järjestyksessä.

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

Esimerkissä `stats` on pelaaja-aineistosta luotu `Statistics`-olio. Kysely hakee NYR:n pelaajat, joilla on 10–19 maalia.

## Ehdot ja operaattorit

| Syntaksi | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = JOUKKUE` | Pelaajan joukkuekoodi on annettu koodi. | `team = NYR` |
| `attribuutti >= luku` | Pelaajan arvo on vähintään annettu luku. | `assists >= 10` |
| `attribuutti < luku` | Pelaajan arvo on pienempi kuin annettu luku. | `goals < 20` |
| `not ehto` | Ehto on epätosi. | `not team = PHI` |
| `ehto and ehto` | Molemmat ehdot ovat tosia. | `team = NYR and points >= 50` |
| `ehto or ehto` | Vähintään toinen ehto on tosi. | `team = PHI or team = EDM` |

Joukkuekoodi koostuu kolmesta isosta kirjaimesta A–Z. `team = NYR` edellyttää, että pelaajan `team`-kentän koko arvo on `NYR`. Pelaajan numeeriset attribuutit ovat `goals` (maalit), `assists` (syötöt) ja `points` (maalit ja syötöt yhteensä). Vertailuarvo on kokonaisluku, jonka edessä voi olla `+` tai `-`. Välilyönnit vertailuoperaattorin ympärillä ovat valinnaisia, joten esimerkiksi `goals>=10` kelpaa.

`not` sitoo vahvimmin, `and` seuraavaksi ja `or` heikoimmin. `not` kohdistuu seuraavaan yksittäiseen ehtoon. Kaksi peräkkäistä `not`-operaattoria kumoavat toisensa. Sulkeet eivät kuulu kyselykielen syntaksiin.

Kysely `team = NYR or not team = PHI and goals >= 10` hyväksyy kaikki NYR:n pelaajat. Se hyväksyy myös vähintään kymmenen maalia tehneet pelaajat, joiden joukkue on muu kuin PHI.

```mermaid
flowchart TD
    Or["or"] --> NYR["team = NYR"]
    Or --> And["and"]
    And --> Not["not"]
    Not --> PHI["team = PHI"]
    And --> Goals["goals ≥ 10"]
```

Tyhjä kysely, puuttuva ehto tai syntaksiltaan virheellinen vertailu aiheuttaa `ValueError`-poikkeuksen. Esimerkiksi `team = NYR and` ja `goals >= ten` hylätään jäsennyksessä. Numeerisessa ehdossa parseri tarkistaa attribuutin nimen muodon. Matcher lukee arvon pelaajalta vasta ehtoa arvioidessaan. Jos attribuutti puuttuu pelaajalta, arviointi nostaa `AttributeError`-poikkeuksen.

## Toteutus

1. [`parse()`](src/query_parser.py) jakaa kyselyn ensin `or`-ryhmiin ja sitten kunkin ryhmän `and`-ehtoihin. Tämä toteuttaa `and`-operaattorin vahvemman sitovuuden. Parseri käsittelee mahdolliset `not`-etuliitteet ennen yksittäisen vertailun jäsentämistä.
2. Kullekin ryhmälle muodostetaan oma [`QueryBuilder`](src/query_builder.py). Parseri lisää ehdot kutsumalla `plays_in()`-, `has_at_least()`- tai `has_fewer_than()`-metodia. Pariton määrä `not`-etuliitteitä lisää ehdon `and_not()`-metodin kautta. Se käyttää olemassa olevaa `Not`-matcheria.
3. `QueryBuilder.build()` yhdistää ryhmän ehdot `And`-matcherilla. Kun ryhmiä on useita, `one_of()` yhdistää ne `Or`-matcherilla. [Matcherit](src/matchers.py) arvioivat ehdot, kun [`Statistics.matches()`](src/statistics.py) kutsuu `matcher.test(player)`-metodia jokaiselle pelaajalle. Vertailujen ja loogisten operaatioiden toteutus pysyy näin yhdessä paikassa.

```mermaid
flowchart LR
    Input["Kyselymerkkijono"] --> Parser["parse()"]
    Parser --> Builder["QueryBuilder"]
    Builder --> Matcher["Matcher"]
    Matcher --> Filter["Statistics.matches()"]
    Players["Pelaaja-aineisto"] --> Filter
    Filter --> Results["Ehdot täyttävät pelaajat"]
```

[`src/index.py`](src/index.py) käyttää sivun alun esimerkkikyselyä. [Testit](tests/test_query_parser.py) kattavat ehtojen raja-arvot, operaattorien sitovuuden, virhesyötteet ja esimerkkikyselyn tuloksen paikallisella aineistolla.
