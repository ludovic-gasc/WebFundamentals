# Antwoord: HTTP → HTTPS redirects voor pommelienthijs.verborgh.org

## De configuratie werkt niet correct

De poging om HTTP naar HTTPS redirects te configureren voor het domein `pommelienthijs.verborgh.org` vertoont drie grote problemen die de correcte werking verhinderen.

## 1. Oneindige redirect-lus

De analyse van de netwerkverzoeken toont een **redirect-lus**:

1. De browser vraagt `http://pommelienthijs.verborgh.org/`
2. Een 307 redirect wijst naar `https://pommelienthijs.verborgh.org/`
3. De HTTPS-server redirect opnieuw naar `http://pommelienthijs.verborgh.org/` (307)
4. Terug naar stap 1 → oneindige lus

Deze lus verhindert volledig de toegang tot de site. De HTTPS-server zou de inhoud van de site moeten serveren, niet redirecten naar HTTP.

## 2. Verkeerde HTTP-statuscode

De server gebruikt de code **302 Found** voor de finale redirect, wat ongepast is voor een permanente HTTP → HTTPS redirect.

**Gebruikte code:** 302 Found (tijdelijke redirect)  
**Verwachte code:** 301 Moved Permanently

### Rechtvaardiging

- De code **301** duidt een **permanente** redirect aan, wat gepast is voor een definitieve HTTP → HTTPS migratie
- De code **302** duidt een **tijdelijke** redirect aan, wat aan browsers en zoekmachines signaleert dat de wijziging niet permanent is
- Gevolgen van 302:
  - Browsers cachen de redirect niet
  - Elk bezoek vereist een extra verzoek naar de server
  - Negatieve impact op de prestaties
  - Slecht voor zoekmachineoptimalisatie (SEO)

Een modern alternatief zou de code **308 Permanent Redirect** zijn, die de HTTP-methode strikt behoudt (GET blijft GET, POST blijft POST).

## 3. Verkeerde bestemming

De redirect wijst naar `https://localhost:3000/` in plaats van `https://pommelienthijs.verborgh.org/`.

**Probleem:** `localhost:3000` is een lokaal ontwikkelingsadres dat:
- Alleen toegankelijk is vanaf de machine van de ontwikkelaar
- Ontoegankelijk is vanaf het internet
- Een configuratiefout aanduidt waarbij de ontwikkelings-URL niet vervangen werd door de productie-URL

## Conclusie

**De redirect werkt niet.** Om de configuratie te corrigeren, zou men moeten:

1. **De lus elimineren**: de HTTPS-server configureren om de site te serveren in plaats van te redirecten naar HTTP
2. **De juiste code gebruiken**: de 302 vervangen door een 301 Moved Permanently
3. **De bestemming corrigeren**: redirecten naar `https://pommelienthijs.verborgh.org/` in plaats van `localhost:3000`

Een correcte configuratie zou er als volgt moeten uitzien:
```
http://pommelienthijs.verborgh.org/
  → 301 Moved Permanently
  → Location: https://pommelienthijs.verborgh.org/
```

Idealiter zou men ook de `Strict-Transport-Security` (HSTS) header toevoegen om HTTPS af te dwingen bij toekomstige bezoeken.