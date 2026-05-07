# Antwoord op Vraag 2 - Proxyserver en Accept-header

## Vraag

**Hoe moet een proxyserver reageren op een HTTP-verzoek met de volgende header?**

```
Accept: application/ld+json;q=1,application/n-quads;q=0.9555
```

---

## Gedetailleerd antwoord

### 1. Context: HTTP content negotiation

De `Accept`-header maakt deel uit van het mechanisme van **HTTP content negotiation** (inhoudsonderhandeling). Dit mechanisme stelt de client en de server in staat om overeenstemming te bereiken over het beste wederzijds begrijpelijke representatieformaat voor een resource.

In dit proces:
- Drukt de client zijn voorkeuren uit via de **`Accept`**-header
- Geeft de server zijn keuze aan via de **`Content-Type`**-header in het antwoord

### 2. Analyse van de gegeven header

De header `Accept: application/ld+json;q=1,application/n-quads;q=0.9555` bevat twee mediatypes met hun kwaliteitsfactoren:

- **`application/ld+json;q=1`**: JSON-LD met een kwaliteitsfactor van 1 (maximale voorkeur)
- **`application/n-quads;q=0.9555`**: N-Quads met een kwaliteitsfactor van 0.9555 (zeer licht lagere voorkeur)

De **kwaliteitsfactor `q`** varieert tussen 0 en 1:
- `q=1` (of weggelaten) geeft de maximale voorkeur aan
- Lagere waarden geven mindere voorkeuren aan

Hier geeft de client de voorkeur aan JSON-LD, maar accepteert ook N-Quads met een bijna gelijkwaardige voorkeur. Beide formaten zijn RDF-formaten (Linked Data).

### 3. Rol van de proxy in de HTTP-architectuur

Een proxyserver is een **transparante tussenpersoon** in de HTTP-communicatie. Volgens het principe van **HTTP-transparantie** moet de proxy de semantiek van het HTTP-protocol respecteren zonder de content negotiation tussen de client en de oorspronkelijke server te wijzigen.

De proxy kan zijn:
- Een **forward proxy** (aan de clientzijde): typisch gebruikt voor caching
- Een **reverse proxy** (aan de serverzijde): gebruikt voor load balancing, routing, enz.

In beide gevallen blijft het gedrag ten opzichte van content negotiation identiek.

### 4. Verwacht gedrag van de proxy

**De proxy moet het verzoek getrouw doorsturen naar de oorspronkelijke server** met de `Accept`-header intact. Hier is het gedetailleerde proces:

#### Stap 1: Ontvangst van het verzoek
De proxy ontvangt het verzoek van de client met:
```
Accept: application/ld+json;q=1,application/n-quads;q=0.9555
```

#### Stap 2: Doorsturen naar de oorspronkelijke server
De proxy **stuurt het verzoek door zonder de `Accept`-header te wijzigen** naar de oorspronkelijke server. Hij beslist NIET over het te retourneren representatieformaat.

#### Stap 3: Onderhandeling door de oorspronkelijke server
Het is de **oorspronkelijke server** die de content negotiation uitvoert:
- Als de server `application/ld+json` ondersteunt, zal hij dit kiezen (q=1, maximale voorkeur)
- Anders, als hij `application/n-quads` ondersteunt, zal hij dit kiezen (q=0.9555)
- Als geen van beide formaten beschikbaar is, zal de server een **`406 Not Acceptable`**-fout retourneren

#### Stap 4: Doorsturen van het antwoord
De proxy stuurt het antwoord van de server door naar de client, inclusief:
- De `Content-Type`-header die het gekozen formaat aangeeft (bijv.: `Content-Type: application/ld+json`)
- De body van het antwoord in het onderhandelde formaat

### 5. Speciaal geval: proxy met cache

Als de proxy ook een **cache**-rol speelt:

- **Als een representatie in de cache zit** en het formaat overeenkomt met de voorkeuren van de client (bijv. `application/ld+json` in cache), kan de proxy deze direct serveren zonder de oorspronkelijke server te raadplegen
- **Als het formaat in de cache niet overeenkomt** met de voorkeuren van de client, moet de proxy de oorspronkelijke server raadplegen om een acceptabele representatie te verkrijgen
- De cache moet de cache-control headers respecteren (`Cache-Control`, `ETag`, enz.)

### 6. Fundamenteel principe: HTTP-transparantie

Het cruciale punt is dat **de proxy de content negotiation niet wijzigt**. Hij fungeert als een transparante tussenpersoon die:
- De voorkeuren van de client bewaart
- De oorspronkelijke server de keuze van het formaat laat maken
- Het antwoord getrouw doorstuurt

Deze transparantie is essentieel om de architectuur van het Web te behouden en clients en servers effectief te laten communiceren, zelfs in aanwezigheid van tussenpersonen.

### Conclusie

Een proxyserver moet de `Accept`-header **getrouw doorsturen** naar de oorspronkelijke server zonder deze te wijzigen. De content negotiation blijft een interactie tussen de client en de oorspronkelijke server. De proxy faciliteert deze communicatie als transparante tussenpersoon en kan de prestaties optimaliseren via caching, maar beslist nooit over het te retourneren representatieformaat.

---

## Gemobiliseerde kernconcepten

- **HTTP content negotiation** (inhoudsonderhandeling)
- **Accept-header** en kwaliteitsfactoren `q`
- **HTTP-transparantie** en rol van tussenpersonen
- **Forward proxy** en **reverse proxy**
- **Caching** en respect voor clientvoorkeuren
- **RDF-formaten**: JSON-LD en N-Quads

## Cursusreferenties

- Web APIs - Content Negotiation: `web-apis/index.html:884-909`
- Architecture - HTTP Transparency: `architecture/index.html:1293-1319`
- Architecture - Proxies: `architecture/index.html:1370-1380`