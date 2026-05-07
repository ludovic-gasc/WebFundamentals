# Antwoord Vraag 1 - REST en NMBS Interface

## Volgt de interface op https://www.nmbs.be/ de REST-architectuurstijl?

REST is een architectuurstijl gedefinieerd door Roy Fielding met specifieke beperkingen: client-server, stateless, uniforme interface, resources geïdentificeerd door URLs, en HATEOAS (Hypermedia as the Engine of Application State). Analyse van de NMBS-interface via netwerktraces onthult een **hybride architectuur** die traditionele HTML-navigatie combineert met REST/AJAX API-aanroepen. Deze analyse toont gedeeltelijke REST-conformiteit, typisch voor moderne webapplicaties die pragmatisme verkiezen.

### Geobserveerde architectuur

Het NMBS-platform gebruikt een hybride benadering. De hoofdnavigatie gebeurt via traditionele HTML met server-side rendering. De zoekresultatenpagina (`/nl/buy/tickets/search`) ontvangt alle parameters in de URL (DepartureStationReference, ArrivalStationReference, DepartureDate, enz.), waardoor elke zoekopdracht bookmarkable is. Deze aanpak respecteert het REST-principe van resource-identificatie via URL en maakt het delen van zoeklinks mogelijk.

Parallel hieraan gebruikt de applicatie AJAX-aanroepen naar REST APIs zoals `/api/Basket/IsTicketInTheBasket` en `/api/newCommerceTicketingFormStorage/SaveData/`. Deze APIs gebruiken standaard HTTP-methoden (GET voor lezen, POST voor schrijven) maar retourneren `text/html` of `text/plain` in plaats van JSON. Deze asynchrone aanroepen beheren de winkelwagenstatus en het opslaan van formuliergegevens zonder pagina-herlaad.

### Evaluatie van REST-beperkingen

**Gerespecteerde beperkingen:**
De interface respecteert verschillende fundamentele REST-principes. De client-server architectuur is duidelijk. De uniforme HTTP-interface wordt gebruikt met standaardmethoden (GET, POST). Resources worden geïdentificeerd door beschrijvende URLs (`/api/Basket/...`, `/nl/buy/tickets/search`). Zoals uitgelegd in het cursusmateriaal over webarchitectuur, "HTTP can be transparent because of its standardized uniform interface". De zoek-URLs bevatten alle nodige parameters, wat bookmarking en delen mogelijk maakt.

**Stateless-beperking geschonden:**
De stateless-beperking wordt duidelijk geschonden. API-aanroepen zoals `IsTicketInTheBasket` controleren een status die server-side wordt bijgehouden, wat een sessie impliceert. De `SaveData` API slaat expliciet formuliergegevens op aan de serverzijde (`name=DepartureDate&value=07/05/2026`). Het concept van een "winkelwagen" vereist een persistente status tussen requests. Volgens het cursusmateriaal impliceert "HTTP's stateless nature repetition", maar de applicatie onderhoudt bewust een sessiestatus om de gebruikerservaring te verbeteren.

**HATEOAS gedeeltelijk gerespecteerd:**
Het HATEOAS-principe wordt gedeeltelijk gerespecteerd in een hybride modus. De HTML-pagina bevat hypermedia controls (formulieren) conform het cursusmateriaal over webarchitectuur. De statusovergangen worden echter gestuurd door een mix van mechanismen: traditionele HTML-navigatie voor hoofdpagina's, JavaScript/AJAX-aanroepen voor dynamische interacties (winkelwagen), en gedeelde status tussen URL (zoekparameters), serversessie (winkelwagen), en client-side JavaScript-logica. De APIs retourneren `text/html` in plaats van JSON met hypermedia controls, wat afwijkt van pure HATEOAS.

### Sturing van de applicatiestatus

**Onderscheid Application State vs Resource State:**
We moeten de **resource state** (treindienstregeling, beschikbaarheid, prijzen) die server-side blijft, onderscheiden van de **application state** (waar de gebruiker zich bevindt in zijn traject). In een pure REST-architectuur zou de application state volledig vervat moeten zijn in de URLs en hypermedia-representaties, zonder server-side status.

**Geobserveerde hybride sturing:**
Op nmbs.be wordt de applicatiestatus gestuurd door **drie gelijktijdige mechanismen**. Ten eerste zitten de zoekparameters in de URL (`DepartureStationReference=8811205&...`), wat bookmarking mogelijk maakt - conform REST. Ten tweede wordt de winkelwagenstatus bijgehouden in een server-side sessie, gecontroleerd via AJAX-aanroepen (`IsTicketInTheBasket`) - schendt stateless. Ten derde orkestreert client-side JavaScript de dynamische interacties en roept de APIs aan - schendt pure HATEOAS. Deze hybride architectuur verbetert de gebruikerservaring (geen herlaad om winkelwagen te controleren) maar wijkt af van REST-purisme.

### Conclusie

De NMBS-interface volgt **gedeeltelijk** de REST-architectuurstijl en bevindt zich op **niveau 2 van het Richardson Maturity Model**. Ze respecteert de basisprincipes (geïdentificeerde resources, HTTP-werkwoorden, bookmarkable URLs) maar schendt de strikte beperkingen van stateless (sessies voor winkelwagen) en volledige HATEOAS (JavaScript stuurt de overgangen). Deze hybride architectuur, die traditionele HTML-navigatie combineert met REST/AJAX APIs, is typisch voor moderne webapplicaties die pragmatisme en gebruikerservaring verkiezen boven architecturaal purisme. Het compromis maakt deelbare URLs mogelijk terwijl het rijke interacties biedt zonder volledige pagina-herlaad.

---

## Technische details van het traject

**Geanalyseerd traject:** Zoeken naar reis Brussel → Gent op 07/05/2026

**Geïdentificeerde REST API-aanroepen:**
```
GET /api/Basket/IsTicketInTheBasket
GET /api/Basket/IsNewEmptyMobibCardInTheBasket
GET /api/Basket/IsSeasonTicketInTheBasket
GET /api/Basket/IsAdvantageCardInTheBasket
POST /api/newCommerceTicketingFormStorage/SaveData/
     Body: name=DepartureDate&value=07%2F05%2F2026
```

**HTML-navigatie met status in URL:**
```
GET /nl/buy/tickets/search?
    DepartureStationReference=8811205&
    ArrivalStationReference=8814308&
    TravelClassCode=2&
    JourneyTypeCode=1&
    DepartureDate=07/05/2026&
    ...
```

Deze combinatie toont duidelijk de hybride architectuur: HTML-pagina's voor hoofdnavigatie (REST-conform via URL-parameters) en AJAX API-aanroepen voor dynamische functionaliteit (niet-REST door sessieafhankelijkheid).