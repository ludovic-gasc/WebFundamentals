# Vraag 4: Tweet van de Vlaamse Minister-President (1 mei 2023)

## Context
Op 1 mei 2023 publiceerde de Vlaamse Minister-President Jan Jambon een tweet met positieve statistieken over de werkgelegenheid in Vlaanderen, met een link naar Facebook (m.facebook.com). Deze situatie illustreert perfect de spanningen tussen webtechnologieën en hun huidige gebruik via gecentraliseerde platforms.

## Discussie: Webtechnologieën en fundamentele principes

### 1. URL en Hypermedia: De gebruikte basistechnologieën

De tweet gebruikt twee fundamentele webtechnologieën:

**URL (Uniform Resource Locator)**: De link naar Facebook (`m.facebook.com/...`) is een URL die de twee essentiële functies vervult zoals gedefinieerd in de cursus:
- **Identificatie**: het identificeert de resource (de Facebook post) op unieke wijze
- **Locatie**: het maakt het mogelijk om deze resource op het web te lokaliseren en op te halen

**Hypermedia**: De tweet bevat een klikbare link, wat een hypermedia control is. Zoals uitgelegd in de cursus, kunnen HTML-documenten hyperlinks (`<a>`) bevatten die navigatie naar andere resources mogelijk maken. De tweet gebruikt dit fundamentele webprincipe om een verbinding tussen twee inhouden te creëren.

Deze technologieën werken via **REST** (webarchitectuur): de browser gebruikt het HTTP-protocol met de GET-methode om de representatie van de resource geïdentificeerd door de URL op te halen.

### 2. Decentralisatie: Een geschonden fundamenteel principe

De cursus toont aan dat **decentralisatie een grondbeginsel van het web was**. Tim Berners-Lee ontwierp het web als een gedecentraliseerd systeem waar iedereen content kan publiceren op zijn eigen server, toegankelijk voor iedereen via URLs.

De keuze van de minister illustreert echter de **hercentralisatie van het web** beschreven in de cursus:

**De "platform wars" van de jaren 2010**: De cursus legt uit dat we zijn overgegaan van "browser wars" naar "search engine wars", en vervolgens naar "platform wars". Sleutelcitaat uit de cursus: *"Not on Facebook? You're out of luck!"*

**Dubbele centralisatie**: De minister gebruikt twee gecentraliseerde platforms:
1. Twitter (nu X) om de initiële boodschap te publiceren
2. Facebook om de gedetailleerde inhoud te hosten

**Verlies van controle**: Zoals de cursus benadrukt, "Our data has become centralized in a handful of Web platforms" en "we lost control". De Vlaamse minister, vertegenwoordiger van een overheidsinstantie, plaatst informatie van openbaar belang onder controle van private Amerikaanse platforms.

**Afhankelijkheid van platforms**: De cursus citeert: *"You either compete for innovation with Facebook, or depend on it"*. De minister is volledig afhankelijk van Facebook voor de verspreiding van zijn boodschap, wat problematisch is voor overheidscommunicatie.

### 3. Universaliteit: Een bedreigd principe

**Universaliteit is een fundamenteel webprincipe** gedefinieerd in de cursus: "Anyone can use the Web, regardless of hardware, software, operating system, browser..." Het web zou toegankelijk moeten zijn voor iedereen, zonder discriminatie.

De keuze van de minister bedreigt dit principe op verschillende manieren:

**Toegangsbarrières**:
- Burgers zonder Facebook-account kunnen de volledige inhoud niet raadplegen
- De link `m.facebook.com` (mobiele versie) kan universaliteitsproblemen veroorzaken afhankelijk van het apparaat
- Facebook moedigt het gebruik van zijn native applicatie aan: *"Facebook works better with the native app"* (citaat uit de cursus)

**Digitale uitsluiting**: Een deel van de bevolking (ouderen, burgers zonder smartphone, mensen die sociale media weigeren om privacyredenen) wordt uitgesloten van publieke informatie.

**Contradictie met publieke rol**: Een minister heeft de plicht om met alle burgers te communiceren. Het gebruik van private platforms met toegangsbarrières schendt het principe van gelijke toegang tot publieke informatie.

### 4. Permissionless Innovation: Een gecompromitteerd principe

De cursus legt uit dat het web **"permissionless innovation"** mogelijk maakte: iedereen kon een website creëren en innoveren zonder toestemming te vragen aan een centrale autoriteit.

**Solid en re-decentralisatie**: De cursus presenteert Solid als een poging om "permissionless innovation" te herstellen door data van applicaties te scheiden.

**Platformafhankelijkheid**: Door Facebook te gebruiken, is de minister:
- Afhankelijk van Facebook's regels en algoritmes (die de zichtbaarheid van de post kunnen wijzigen)
- Niet in staat om te innoveren in de presentatie van data
- Onderworpen aan beleidswijzigingen van het platform
- Risico op censuur of inhoudswijziging

**Gedecentraliseerd alternatief**: De Vlaamse overheid zou kunnen:
- De statistieken publiceren op een open overheidswebsite
- Gestructureerde dataformaten gebruiken (Linked Data) om hergebruik mogelijk te maken
- Permanente en universele toegang garanderen via een stabiele URL onder publieke controle

## Conclusie en aanbevelingen

Deze situatie illustreert de huidige paradox van het web: de fundamentele technologieën (URL, HTTP, hypermedia) worden gebruikt, maar in een context die de fundamentele principes (decentralisatie, universaliteit, permissionless innovation) schendt.

**Aanbevelingen voor publieke communicatie die de webprincipes respecteert**:

1. **Eerst publiceren op een gedecentraliseerde overheidswebsite** met een permanente URL
2. **Sociale media gebruiken als relay** (en niet als primaire bron)
3. **Universaliteit garanderen**: toegang zonder account, compatibel met alle apparaten
4. **Data structureren** in Linked Data om hergebruik mogelijk te maken
5. **Controle behouden** over publieke data

Het web werd ontworpen om universeel en gedecentraliseerd te zijn. Overheidsinstanties hebben de verantwoordelijkheid om deze principes te respecteren om gelijke toegang tot informatie voor alle burgers te garanderen.

---

**Gebruikte cursusbegrippen**: Decentralisatie, Universaliteit, URL, Hypermedia, Permissionless Innovation, REST, Linked Data