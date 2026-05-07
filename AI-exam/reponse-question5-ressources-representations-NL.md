# Vraag 5: Resources, Representaties en Hypermedia Controls

## Vraag

**Bevat het Web meer resources, representaties, hypermedia controls, URL's, DOM's of IP-adressen?**  
**Rangschik ze in een top drie.**

**Kunnen representaties URL's hebben?**

---

## Antwoord

### Deel 1: Rangschikking van concepten (Top 3)

Om deze vraag te beantwoorden, moeten we eerst de aard en de relatie tussen deze architecturale concepten van het Web begrijpen.

**Belangrijke definities:**
- **Resource**: Abstracte entiteit geïdentificeerd door een URL (een document, afbeelding, service, enz.)
- **Representatie**: Concrete vorm van een resource op een bepaald moment (HTML, JSON, XML, PDF, enz.)
- **Hypermedia controls**: Elementen die navigatie mogelijk maken (links `<a>`, formulieren, knoppen)
- **URL**: Unieke identificator die een resource lokaliseert
- **DOM**: Boomstructuur van een HTML-document dynamisch aangemaakt door de browser
- **IP-adres**: Numerieke identificator van een machine op het netwerk

**Top 3 (van meest naar minst talrijk):**

#### 1. Hypermedia controls (het talrijkst)

Hypermedia controls zijn de meest voorkomende elementen op het Web omdat:
- Elke HTML-pagina bevat typisch tientallen tot honderden links
- Ze zijn aanwezig in elke HTML-representatie
- Een gemiddelde Wikipedia-pagina bevat enkele honderden hyperlinks
- Elk formulier, knop en link vormt een hypermedia control

**Vermenigvuldigingsfactor**: Tientallen tot honderden per representatie

#### 2. Representaties

Representaties zijn talrijker dan resources omdat:
- Dezelfde resource kan meerdere gelijktijdige representaties hebben
- Verschillende formaten: HTML, JSON, XML, PDF, enz.
- Verschillende talen: Frans, Nederlands, Engels, enz.
- Verschillende tijdelijke versies (cache, geschiedenis)
- Content negotiation maakt het mogelijk om verschillende representaties via dezelfde URL te verkrijgen

**Concreet voorbeeld**: Het Wikipedia-artikel over "Tim Berners-Lee" bestaat in:
- HTML (voor browsers)
- JSON (voor API's)
- Meerdere talen (fr, nl, en, de, enz.)
- Mobiele en desktop versies
- Gearchiveerde versies in de tijd

**Vermenigvuldigingsfactor**: 3 tot 10+ representaties per resource

#### 3. Resources

Resources vormen de referentiebasis van het Web:
- Elke webpagina, afbeelding, video, API-endpoint is een resource
- Uniek geïdentificeerd door URL's
- Orde van grootte: honderden miljarden tot biljoenen

**Rechtvaardiging van de rangschikking:**

De relatie is hiërarchisch en multiplicatief:
```
Hypermedia controls ⊂ Representaties ⊂ Resources
```

- Hypermedia controls zijn **opgenomen in** representaties
- Representaties zijn **manifestaties van** resources
- Elk niveau vermenigvuldigt de hoeveelheid van het vorige niveau

**Concepten uitgesloten van de top 3:**

- **URL**: Ongeveer gelijk aan of iets meer dan resources (aliassen, redirects)
- **DOM**: Tijdelijk, dynamisch aangemaakt aan clientzijde, niet persistent
- **IP-adressen**: Hoewel de IPv6-adresruimte theoretisch immens is (2^128 adressen), zijn de **daadwerkelijk gebruikte** adressen op het Web veel minder talrijk dan resources, omdat een server (één IP) typisch duizenden tot miljoenen resources host (gedeelde hosting, CDN, reverse proxies)

---

### Deel 2: Kunnen representaties URL's hebben?

**Antwoord: Nee**

**Architecturale uitleg:**

Volgens de fundamentele principes van de Web-architectuur:

1. **URL's identificeren resources, niet representaties**
   - Een URL wijst naar een abstracte resource
   - De representatie is wat wordt overgedragen als antwoord op een HTTP-verzoek

2. **Duidelijke conceptuele scheiding**
   ```
   URL → Resource → Representatie(s)
   ```
   - De URL is stabiel en uniek voor de resource
   - Representaties kunnen variëren afhankelijk van de context

3. **Content Negotiation**
   - De client gebruikt HTTP-headers (`Accept`, `Accept-Language`) om zijn voorkeuren aan te geven
   - De server selecteert de geschikte representatie
   - Maar de URL blijft hetzelfde voor alle representaties

**Concreet voorbeeld:**

```http
GET /api/users/123 HTTP/1.1
Host: example.com
Accept: application/json
```

```http
GET /api/users/123 HTTP/1.1
Host: example.com
Accept: application/xml
```

- Zelfde URL: `http://example.com/api/users/123`
- Zelfde resource: gebruiker 123
- Verschillende representaties: JSON vs XML

**Fundamenteel architecturaal principe:**

De URL identificeert **wat het is** (de resource), niet **hoe het wordt weergegeven** (de representatie). Deze scheiding is essentieel voor:
- De flexibiliteit van het Web
- De evolutie van formaten
- Interoperabiliteit
- De stabiliteit van identificatoren

---

## Conclusie

Het Web bevat, in afnemende volgorde:
1. **Hypermedia controls** (tientallen per pagina)
2. **Representaties** (meerdere per resource)
3. **Resources** (referentiebasis)

Representaties kunnen geen URL's hebben omdat URL's resources identificeren, niet hun representaties. De representatie wordt dynamisch geselecteerd via content negotiation, maar de URL van de resource blijft stabiel.