# Analyse Question 1 : REST et interface NMBS.be - ANALYSE FINALE

## Reformulation

**Question** : L'interface sur https://www.nmbs.be/ suit-elle le style architectural REST ?

**Sous-questions** :
- Analyser en détail le parcours de recherche d'un trajet et de demande de billet
- Expliquer comment l'état applicatif est piloté

---

## Découvertes techniques via analyse HAR (HTTP Archive)

### Données capturées du parcours réel

**Parcours analysé** : Recherche de trajet Bruxelles → Gent le 07/05/2026

**Statistiques globales** :
- Total requêtes : 83
- Documents HTML : 4
- XHR/Fetch : 34 (dont 6 API NMBS, reste = analytics tiers)
- Scripts : 28
- Images : 7
- Autres : CSS, fonts, etc.

### Architecture révélée : **HYBRIDE REST + HTML traditionnel**

#### 1. **Appels API REST de la NMBS**

**APIs découvertes** :
```
GET /api/Basket/IsTicketInTheBasket → 200 (text/html)
GET /api/Basket/IsNewEmptyMobibCardInTheBasket → 200 (text/html)
GET /api/Basket/IsSeasonTicketInTheBasket → 200 (text/html)
GET /api/Basket/IsAdvantageCardInTheBasket → 200 (text/html)
POST /api/newCommerceTicketingFormStorage/SaveData/ → 200 (text/plain)
     Body: name=DepartureDate&value=07%2F05%2F2026
POST /api/newCommerceTicketingFormStorage/SaveData/ → 200 (text/plain)
     Body: name=ReturnDate&value=
```

**Observations critiques** :
1. ✓ **URLs REST** : `/api/Basket/...`, `/api/newCommerceTicketingFormStorage/...`
2. ✓ **Méthodes HTTP** : GET pour lecture, POST pour écriture
3. ❌ **Content-Type incohérent** : `text/html` et `text/plain` au lieu de `application/json`
4. ✓ **Appels AJAX** : Requêtes asynchrones depuis JavaScript
5. ✓ **État du panier** : Vérifié via API (IsTicketInTheBasket, etc.)

#### 2. **Navigation HTML traditionnelle**

**Page principale de résultats** :
```
GET /fr/buy/tickets/search?
    DepartureStationReference=8811205&
    ArrivalStationReference=8814308&
    TravelClassCode=2&
    JourneyTypeCode=1&
    DepartureDate=07/05/2026&
    ReturnDate=07/05/2026&
    rp=1&
    isUic=True
→ 200 (HTML complet)
```

**Caractéristiques** :
- ✓ **URL avec paramètres** : État de recherche dans l'URL (bookmarkable)
- ✓ **HTML généré côté serveur** : Page complète retournée
- ✓ **Ressource identifiée** : URL unique pour chaque recherche

---

## Concepts clés mobilisés

### 1. **REST (Representational State Transfer)**

Contraintes définies par Roy Fielding :
- Client-serveur
- **Stateless** (sans état)
- Interface uniforme
- Ressources identifiées par URL
- Représentations de ressources
- **HATEOAS** (Hypermedia as Engine of Application State)

### 2. **Application State vs Resource State**

D'après le cours [`architecture/index.html`](architecture/index.html) :

- **Resource State** : État des ressources côté serveur (horaires, disponibilité)
- **Application State** : Où en est l'utilisateur dans son parcours

### 3. **Hypermedia Controls**

D'après [`architecture/index.html:809-840`](architecture/index.html:809-840) :
- Liens `<a href="...">` 
- Formulaires `<form>`
- Guident les transitions d'état

---

## Analyse détaillée : Conformité REST

### ✓ **Contraintes RESPECTÉES**

#### A. **Client-serveur**
✓ Séparation claire entre navigateur et serveur NMBS

#### B. **Interface uniforme**
✓ **Méthodes HTTP standard** :
- GET pour récupérer état du panier
- POST pour sauvegarder données de formulaire
- GET pour charger page de résultats

D'après [`architecture/index.html:1293-1297`](architecture/index.html:1293-1297) : 
> "HTTP can be transparent because of its standardized uniform interface"

#### C. **Ressources identifiées par URL**
✓ **URLs descriptives** :
- `/api/Basket/IsTicketInTheBasket` → ressource "état du panier"
- `/fr/buy/tickets/search?DepartureStationReference=...` → ressource "résultats de recherche"

Chaque recherche a une URL unique et bookmarkable.

#### D. **Représentations de ressources**
✓ **Multiples représentations** :
- HTML pour les pages (navigation humaine)
- text/html pour les APIs (données structurées, même si pas JSON)

### ❌ **Contraintes NON RESPECTÉES**

#### E. **Stateless (sans état)**
❌ **VIOLÉ** :

**Preuves** :
1. **APIs de vérification d'état** : `IsTicketInTheBasket`, `IsSeasonTicketInTheBasket`
   - Ces appels vérifient un état côté serveur
   - Implique une session maintenue entre requêtes

2. **Sauvegarde de données de formulaire** : 
   ```
   POST /api/newCommerceTicketingFormStorage/SaveData/
   Body: name=DepartureDate&value=07%2F05%2F2026
   ```
   - Stockage côté serveur de l'état du formulaire
   - Nécessite identification de session (cookies)

3. **Panier d'achat** :
   - Concept même de "panier" implique état persistant
   - Entre recherche et achat : état maintenu côté serveur

D'après [`architecture/index.html:1784`](architecture/index.html:1784) :
> "HTTP's stateless nature implies repetition"

**Mais** : L'application maintient un état de session, violant cette contrainte.

#### F. **HATEOAS (Hypermedia as Engine of Application State)**
⚠️ **PARTIELLEMENT RESPECTÉ** :

**Aspects positifs** :
- Page HTML contient formulaire de recherche (hypermedia control)
- URL de résultats contient tous les paramètres
- Navigation possible via liens HTML

**Aspects problématiques** :
- **JavaScript pilote les transitions** : Appels AJAX vers `/api/Basket/...`
- **État géré côté client ET serveur** : Mix de logique
- **APIs retournent text/html** : Pas de vrais hypermedia controls JSON

**Conclusion HATEOAS** : L'application utilise un **mix** :
- HTML traditionnel pour navigation principale
- JavaScript/AJAX pour interactions dynamiques (panier)
- État partagé entre client (JavaScript) et serveur (session)

---

## Pilotage de l'état applicatif : ANALYSE DÉTAILLÉE

### Scénario observé : Recherche de trajet

**Étape 1 : Page d'accueil**
- Formulaire HTML avec champs (Van, Naar, Date)
- Hypermedia control classique

**Étape 2 : Soumission recherche**
```
GET /fr/buy/tickets/search?
    DepartureStationReference=8811205&
    ArrivalStationReference=8814308&
    ...
```
- **État dans l'URL** : Tous les paramètres de recherche
- **HTML complet retourné** : Génération côté serveur
- ✓ **Bookmarkable** : URL peut être sauvegardée/partagée

**Étape 3 : Interactions dynamiques (JavaScript)**
```javascript
// Vérifications asynchrones du panier
GET /api/Basket/IsTicketInTheBasket
GET /api/Basket/IsSeasonTicketInTheBasket
...

// Sauvegarde état formulaire
POST /api/newCommerceTicketingFormStorage/SaveData/
Body: name=DepartureDate&value=07%2F05%2F2026
```

### Pilotage de l'état : **ARCHITECTURE HYBRIDE**

#### **Application State** (où en est l'utilisateur)

**Piloté par 3 mécanismes** :

1. **URL (REST pur)** :
   - Paramètres de recherche dans l'URL
   - État de navigation bookmarkable
   - ✓ Conforme REST

2. **Session serveur (non-REST)** :
   - État du panier maintenu côté serveur
   - Cookies pour identification de session
   - ❌ Viole stateless

3. **JavaScript côté client (non-REST)** :
   - Appels AJAX pour vérifier/modifier état
   - Logique applicative dans le navigateur
   - ❌ Viole HATEOAS pur

#### **Resource State** (données métier)

- Horaires des trains : côté serveur (base de données)
- Disponibilité : côté serveur
- Prix : côté serveur

### Schéma de pilotage

```
┌─────────────────────────────────────────────────────────┐
│                    UTILISATEUR                          │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
    ┌────▼─────┐          ┌─────▼──────┐
    │   HTML   │          │ JavaScript │
    │Navigation│          │   AJAX     │
    └────┬─────┘          └─────┬──────┘
         │                      │
         │ GET /search?params   │ GET /api/Basket/...
         │ (avec état dans URL) │ POST /api/SaveData/
         │                      │
    ┌────▼──────────────────────▼──────┐
    │         SERVEUR NMBS              │
    │  ┌──────────┐    ┌─────────────┐ │
    │  │  HTML    │    │   SESSION   │ │
    │  │Generator │◄───┤   (Panier)  │ │
    │  └──────────┘    └─────────────┘ │
    └───────────────────────────────────┘
```

**Légende** :
- HTML Navigation : REST-like (état dans URL)
- JavaScript AJAX : Non-REST (état en session)
- Session : Viole stateless

---

## Évaluation finale : Niveau Richardson Maturity Model

### **Niveau 0** : The Swamp of POX
❌ Non - L'application utilise HTTP correctement

### **Niveau 1** : Resources
✓ **OUI** - Ressources identifiées par URLs :
- `/api/Basket/IsTicketInTheBasket`
- `/fr/buy/tickets/search?params...`

### **Niveau 2** : HTTP Verbs
✓ **OUI** - Verbes HTTP utilisés correctement :
- GET pour lecture (panier, résultats)
- POST pour écriture (sauvegarde données)

### **Niveau 3** : Hypermedia Controls (HATEOAS)
❌ **NON** - Raisons :
1. APIs retournent `text/html` ou `text/plain`, pas JSON avec liens
2. JavaScript pilote transitions (pas uniquement hypermedia)
3. État maintenu en session (viole stateless)

### **Conclusion : Niveau 2**

L'application NMBS se situe au **niveau 2 du Richardson Maturity Model** :
- ✓ Utilise ressources et verbes HTTP
- ❌ Mais pas HATEOAS complet ni stateless

---

## Synthèse : Architecture hybride pragmatique

### Ce qui est REST

1. **URLs descriptives** avec paramètres de recherche
2. **Méthodes HTTP** utilisées correctement
3. **Ressources identifiées** : chaque recherche a une URL unique
4. **Bookmarkable** : URLs peuvent être sauvegardées
5. **Hypermedia controls** : formulaires HTML

### Ce qui n'est PAS REST

1. **Sessions côté serveur** : panier, état utilisateur
2. **APIs retournent text/html** : pas JSON avec hypermedia
3. **JavaScript pilote transitions** : logique client
4. **État partagé** : entre URL, session, et JavaScript
5. **Pas stateless** : requêtes dépendent de session

### Pourquoi cette architecture ?

**Pragmatisme vs Purisme** :

✓ **Avantages** :
- Expérience utilisateur fluide (AJAX pour panier)
- URLs bookmarkables (partage de recherches)
- Performance (pas de rechargement complet)
- Compatibilité navigateurs

❌ **Compromis REST** :
- Sessions nécessaires pour panier multi-étapes
- JavaScript pour interactions riches
- Mix HTML/API pour flexibilité

**Typique des applications Web modernes** : Équilibre entre principes REST et besoins pratiques.

---

## Plan de réponse d'examen

### Introduction (3-4 phrases)
REST est un style architectural défini par Roy Fielding imposant des contraintes spécifiques : client-serveur, stateless, interface uniforme, ressources identifiées, et HATEOAS. L'analyse de l'interface nmbs.be via les traces réseau révèle une **architecture hybride** combinant navigation HTML traditionnelle et appels API REST/AJAX. Cette analyse montre une conformité partielle à REST, typique des applications Web modernes qui privilégient le pragmatisme.

### Partie 1 : Architecture observée (2 paragraphes)

**Navigation principale** :
Le site utilise une navigation HTML traditionnelle avec génération côté serveur. La page de résultats de recherche (`/fr/buy/tickets/search`) reçoit tous les paramètres dans l'URL (DepartureStationReference, ArrivalStationReference, DepartureDate, etc.), rendant chaque recherche bookmarkable. Cette approche respecte le principe REST d'identification de ressources par URL et permet le partage de liens de recherche.

**Interactions dynamiques** :
En parallèle, l'application utilise des appels AJAX vers des APIs REST comme `/api/Basket/IsTicketInTheBasket` et `/api/newCommerceTicketingFormStorage/SaveData/`. Ces APIs utilisent les méthodes HTTP standard (GET pour lecture, POST pour écriture) mais retournent `text/html` ou `text/plain` plutôt que JSON. Ces appels asynchrones gèrent l'état du panier et la sauvegarde de données de formulaire sans rechargement de page.

### Partie 2 : Évaluation des contraintes REST (3 paragraphes)

**Contraintes respectées** :
L'interface respecte plusieurs principes REST fondamentaux. L'architecture client-serveur est claire. L'interface uniforme HTTP est utilisée avec les méthodes standard (GET, POST). Les ressources sont identifiées par des URLs descriptives (`/api/Basket/...`, `/fr/buy/tickets/search`). Comme expliqué dans [`architecture/index.html:1293-1297`](architecture/index.html:1293-1297), "HTTP can be transparent because of its standardized uniform interface". Les URLs de recherche contiennent tous les paramètres nécessaires, permettant le bookmarking et le partage.

**Contrainte stateless violée** :
La contrainte stateless est clairement violée. Les appels API comme `IsTicketInTheBasket` vérifient un état maintenu côté serveur, impliquant une session. L'API `SaveData` stocke explicitement des données de formulaire côté serveur (`name=DepartureDate&value=07/05/2026`). Le concept même de "panier d'achat" nécessite un état persistant entre les requêtes. D'après [`architecture/index.html:1784`](architecture/index.html:1784), "HTTP's stateless nature implies repetition", mais l'application maintient délibérément un état de session pour améliorer l'expérience utilisateur.

**HATEOAS partiellement respecté** :
Le principe HATEOAS est partiellement respecté dans un mode hybride. La page HTML contient des hypermedia controls (formulaires) conformément à [`architecture/index.html:809-840`](architecture/index.html:809-840). Cependant, les transitions d'état sont pilotées par un mix de mécanismes : navigation HTML traditionnelle pour les pages principales, appels JavaScript/AJAX pour les interactions dynamiques (panier), et état partagé entre URL (paramètres de recherche), session serveur (panier), et logique JavaScript côté client. Les APIs retournent `text/html` plutôt que JSON avec hypermedia controls, s'écartant du HATEOAS pur.

### Partie 3 : Pilotage de l'état applicatif (2 paragraphes)

**Distinction Application State vs Resource State** :
Il faut distinguer le **resource state** (horaires des trains, disponibilité, prix) qui reste côté serveur, de l'**application state** (où en est l'utilisateur dans son parcours). Dans une architecture REST pure, l'application state devrait être entièrement contenu dans les URLs et les représentations hypermedia, sans état côté serveur.

**Pilotage hybride observé** :
Sur nmbs.be, l'état applicatif est piloté par **trois mécanismes simultanés**. Premièrement, les paramètres de recherche sont dans l'URL (`DepartureStationReference=8811205&...`), permettant le bookmarking - conforme REST. Deuxièmement, l'état du panier est maintenu en session côté serveur, vérifié via des appels AJAX (`IsTicketInTheBasket`) - viole stateless. Troisièmement, JavaScript côté client orchestre les interactions dynamiques et appelle les APIs - viole HATEOAS pur. Cette architecture hybride améliore l'expérience utilisateur (pas de rechargement pour vérifier le panier) mais s'écarte du purisme REST.

### Partie 4 : Conclusion (3-4 phrases)
L'interface nmbs.be suit **partiellement** le style architectural REST, se situant au **niveau 2 du Richardson Maturity Model**. Elle respecte les principes de base (ressources identifiées, verbes HTTP, URLs bookmarkables) mais viole les contraintes strictes de stateless (sessions pour le panier) et HATEOAS complet (JavaScript pilote les transitions). Cette architecture hybride, combinant navigation HTML traditionnelle et APIs REST/AJAX, est typique des applications Web modernes qui privilégient le pragmatisme et l'expérience utilisateur sur le purisme architectural. Le compromis permet des URLs partageables tout en offrant des interactions riches sans rechargement complet de page.

---

## Conclusion de l'analyse

### Points clés démontrés

**Architecture révélée** : **Hybride REST + HTML traditionnel**

**Preuves concrètes** :
1. ✓ 6 appels API REST : `/api/Basket/...`, `/api/SaveData/...`
2. ✓ URLs avec paramètres : `/search?DepartureStationReference=...`
3. ❌ Sessions : APIs vérifient état du panier
4. ❌ Content-Type : `text/html` au lieu de `application/json`
5. ⚠️ Mix : HTML pour navigation + AJAX pour interactions

**Niveau Richardson** : **2/3**
- Ressources ✓
- Verbes HTTP ✓  
- HATEOAS ❌

**Réponse synthétique** : 
nmbs.be suit **partiellement** REST avec une architecture hybride pragmatique, typique du Web moderne.