Agentti havaitsi, että koodin regular_score()-metodi näytti julkiselta metodilta. Jos sitä olisi kutsunut suoraan tilanteessa 4–0, se olisi yrittänyt hakea neljännen pisteen nimeä taulukon ulkopuolelta, ja olisi aiheuttanut IndexError-virheen.
Tämä olisi jäänyt rehellisesti itseltä huomaamatta, jos testejä ei olisi laajentanut reilusti. Olin myös sisällyttänyt uv.lock-tiedoston mukaan pull requestiin, vaikka tämä ei ollut tarkoituksellista, kun ympäristöön ei ollut tarkoitus koskea.


Ehdotetut muutokset olivat ihan kohtuullisia, koin katselmoinnin jonkin verran hyödylliseksi. Ehdotetut muutokset olivat jokseenkin pieniä, mutta en olisi huomannut löytynyttä bugia välttämättä itse, kun olisin todennäköisesti jättänyt apumetodin suoran kutsun tarkistamatta.


Agentilta jäi huomaamatta, että että pisteiden kirjaaminen ja voittajan ilmoittaminen käyttävät kiinteitä pelaajatunnuksia, vaikka konstruktorille voi myös antaa pelaajien nimet. Tämän olisi voinut korjata refaktoroinnin yhteydessä, vaikka muutos tietysti olisikin ollut toiminnallinen. Muutenkin luokan julkisten ja sisäisten metodien ja vakioiden nimeämiskäytäntöön jäi parantamisen varaa.


Agentin kommentit olivat varsin suoria ja konkreettisia. Tiimikaverin kanssa voisi syntyä enemmän keskustelua siitä, miksi koodi on toteutettu tietyllä tavalla ja mitkä korjaukset ovat tärkeimmät. Mielestäni tekijälle kannattaa antaa tilaa kertoa omien ratkaisujensa taustoista.

