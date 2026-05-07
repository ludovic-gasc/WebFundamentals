# Analyse Question 1 : REST et interface NMBS.be

## Reformulation

**Question** : L'interface sur https://www.nmbs.be/ suit-elle le style architectural REST ?

**Sous-questions** :
- Analyser en détail le parcours de recherche d'un trajet et de demande de billet
- Expliquer comment l'état applicatif est piloté

---

## Concepts clés à mobiliser

### 1. **REST (Representational State Transfer)**
- Style architectural pour systèmes distribués
- Défini par Roy Fielding dans sa thèse de doctorat
- Contraintes architecturales spécifiques

### 2. **Contraintes REST principales**
D'après le cours [`architecture/index.html`](architecture/index.html) :

- **Client-serveur** : séparation des préoccupations
- **Sans état (stateless)** : chaque requête contient toute l'information nécessaire
- **Interface uniforme** : méthodes HTTP standardisées (GET, POST, PUT, DELETE)
- **Ressources identifiées par URL**
- **Représentations de ressources** : le serveur envoie des représentations (HTML, JSON, etc.)
- **Hypermedia as the Engine of Application State (HATEOAS)** : les transitions d'état sont pilotées par les liens et contrôles présents dans les représentations

### 3. **Application State vs Resource State**

- **Resource State** : l'état des ressources côté serveur (données persistantes)
- **Application State** : l'état de la session/navigation côté client (où en est l'utilisateur dans son parcours)

### 4. **Hypermedia Controls**
D'après [`architecture/index.html:809-840`](architecture/index.html:809-840) :
- Liens `<a href="...">` 
- Formulaires `<form>`
- Ces contrôles guident le client vers les prochaines actions possibles

---

## Ambiguïtés / pièges

### 1. **Confusion interface Web vs architecture REST**
- Une interface Web **utilise HTTP** ne signifie pas qu'elle **suit REST**
- REST impose des contraintes architecturales spécifiques, pas seulement l'usage de HTTP

### 2. **Le rôle de JavaScript**
- Si l'application est une **Single Page Application (SPA)** avec logique client lourde en JavaScript :
  - Les transitions d'état peuvent être codées en dur côté client
  - L'application ne suit alors **pas HATEOAS**
  - L'état applicatif est géré par le code JavaScript, pas par l'hypermedia

### 3. **Sessions et cookies**
- REST exige que les requêtes soient **stateless**
- L'usage de sessions côté serveur (via cookies) **viole** cette contrainte
- Cependant, beaucoup d'applications Web "RESTful" utilisent quand même des sessions

### 4. **Distinction entre "RESTful" et "REST pur"**
- Peu d'applications Web suivent REST à 100%
- Il existe un spectre de conformité REST
- Le **Richardson Maturity Model** définit 4 niveaux (0 à 3)

---

## Raisonnement structuré

### Étape 1 : Analyser l'architecture observable

**Ce que j'ai observé lors de la navigation sur nmbs.be** :

1. **Page d'accueil** : formulaire de recherche avec champs "Van" (De), "Naar" (Vers), Date, Heure
2. **Interaction** : remplissage des champs et clic sur "Plan mijn reis"
3. **Chargement** : la page semble charger du contenu dynamiquement

**Points à vérifier** (nécessite inspection plus approfondie) :
- L'URL change-t-elle lors de la recherche ?
- Les résultats sont-ils dans une nouvelle page HTML ou chargés via JavaScript/AJAX ?
- Les liens vers les trajets sont-ils des hyperliens HTML classiques ou des handlers JavaScript ?

### Étape 2 : Évaluer les contraintes REST

#### A. **Interface uniforme et méthodes HTTP**
✓ **Probablement respecté** :
- Le formulaire de recherche utilise probablement GET ou POST
- Les méthodes HTTP standard sont utilisées

#### B. **Ressources identifiées par URL**
**À vérifier** :
- Chaque trajet a-t-il une URL unique ?
- Les résultats de recherche ont-ils une URL bookmarkable ?
- Exemple attendu : `https://www.nmbs.be/search?from=Bruxelles&to=Gent&date=...`

#### C. **Stateless (sans état)**
❌ **Probablement NON respecté** :
- Les sites de réservation utilisent généralement des **sessions**
- Le panier/sélection de billet nécessite de maintenir un état
- D'après [`architecture/index.html:1784`](architecture/index.html:1784) : "HTTP's stateless nature implies repetition"
- Les cookies sont probablement utilisés pour maintenir la session

#### D. **HATEOAS (Hypermedia as Engine of Application State)**
**Point critique à analyser** :

**Scénario REST pur** :
1. Page d'accueil → contient formulaire de recherche (hypermedia control)
2. Soumission → nouvelle page avec liste de trajets
3. Chaque trajet → lien HTML vers page de détails
4. Page détails → formulaire/bouton "Acheter billet"
5. Chaque étape → guidée par les liens/formulaires présents dans la représentation HTML

**Scénario non-REST (SPA)** :
1. Page d'accueil → charge une application JavaScript
2. JavaScript → gère toutes les transitions
3. Appels AJAX → récupèrent des données JSON
4. Client → connaît à l'avance toutes les URLs et la logique de navigation
5. État applicatif → géré en mémoire JavaScript, pas par hypermedia

### Étape 3 : Analyser le pilotage de l'état applicatif

**Question centrale** : Comment l'utilisateur passe-t-il d'une étape à l'autre ?

**Option 1 : Pilotage par hypermedia (REST)** :
- Chaque représentation HTML contient les contrôles pour l'étape suivante
- Le client n'a pas besoin de connaître à l'avance la structure de l'application
- Les URLs sont découvertes dynamiquement via les liens

**Option 2 : Pilotage par logique client (non-REST)** :
- JavaScript côté client connaît la séquence d'étapes
- Les URLs des API sont codées en dur dans le JavaScript
- L'état est maintenu en mémoire côté client
- Les appels serveur récupèrent uniquement des données (JSON), pas des contrôles hypermedia

### Étape 4 : Synthèse probable

**Hypothèse la plus probable** : nmbs.be est une **application Web moderne** qui :

✓ **Respecte partiellement REST** :
- Utilise HTTP et ses méthodes
- Identifie des ressources par URL
- Fournit des représentations (HTML, possiblement JSON)

❌ **Ne respecte pas pleinement REST** :
- Utilise probablement des sessions (cookies) → viole stateless
- Utilise probablement JavaScript/AJAX pour la navigation → viole HATEOAS
- L'état applicatif est géré côté client, pas uniquement par hypermedia

**Niveau Richardson Maturity Model** : probablement **niveau 2** (ressources + verbes HTTP) mais pas **niveau 3** (HATEOAS).

---

## Vérifications à faire

### 1. **Inspection du site réel**
- [ ] Ouvrir les DevTools du navigateur
- [ ] Observer les requêtes réseau lors de la recherche
- [ ] Vérifier si les URLs changent ou si tout est géré en JavaScript
- [ ] Examiner si les réponses sont HTML ou JSON
- [ ] Vérifier la présence de cookies de session

### 2. **Analyse du code source**
- [ ] Voir si la page charge des frameworks JavaScript (React, Vue, Angular)
- [ ] Identifier si c'est une SPA ou une application multi-pages traditionnelle

### 3. **Test de bookmarking**
- [ ] Effectuer une recherche
- [ ] Copier l'URL
- [ ] Ouvrir dans un nouvel onglet/navigateur
- [ ] Vérifier si l'état est restauré → indique si l'état est dans l'URL (REST) ou en session (non-REST)

### 4. **Concepts du cours à relire**
- [ ] Section sur HTTP stateless dans [`architecture/index.html`](architecture/index.html)
- [ ] Section sur hypermedia controls dans [`architecture/index.html:809-840`](architecture/index.html:809-840)
- [ ] Section sur l'interface uniforme dans [`architecture/index.html:1293-1297`](architecture/index.html:1293-1297)

---

## Plan de réponse d'examen

### Introduction (2-3 phrases)
- Définir brièvement REST comme style architectural
- Annoncer que l'analyse portera sur les contraintes REST et leur respect par nmbs.be
- Mentionner que le focus sera sur HATEOAS et le pilotage de l'état applicatif

### Partie 1 : Les contraintes REST (1 paragraphe)
- Lister les contraintes principales : client-serveur, stateless, interface uniforme, ressources identifiées, HATEOAS
- Expliquer brièvement chacune

### Partie 2 : Analyse du parcours utilisateur (2-3 paragraphes)
- Décrire le flow : recherche → résultats → sélection → achat
- Pour chaque étape, analyser :
  - Comment la transition se fait-elle ?
  - L'URL change-t-elle ?
  - Les contrôles sont-ils dans la représentation HTML ou gérés par JavaScript ?

### Partie 3 : Pilotage de l'état applicatif (2 paragraphes)
- **Application State** : où en est l'utilisateur dans son parcours
- Distinguer deux approches :
  - REST : état piloté par hypermedia (liens et formulaires dans HTML)
  - Non-REST : état géré par JavaScript côté client
- Analyser quelle approche nmbs.be utilise probablement

### Partie 4 : Évaluation de la conformité REST (2 paragraphes)
- Points respectés : HTTP, ressources, représentations
- Points probablement non respectés : stateless (sessions), HATEOAS (JavaScript)
- Nuancer : peu d'applications Web sont "REST pur"

### Conclusion (2-3 phrases)
- Réponse claire : nmbs.be suit **partiellement** REST
- Respecte les principes de base mais pas les contraintes strictes
- Typique des applications Web modernes : pragmatisme vs purisme architectural

---

## Points d'attention pour la rédaction

1. **Ne pas inventer** : si je n'ai pas pu vérifier un point sur le site, le signaler explicitement
2. **Distinguer** : ce qui vient de l'observation vs ce qui vient des principes théoriques
3. **Nuancer** : éviter les affirmations absolues sans preuve
4. **Relier au cours** : citer les concepts vus dans [`architecture/index.html`](architecture/index.html)
5. **Être technique** : utiliser le vocabulaire précis (HATEOAS, stateless, hypermedia controls, etc.)
6. **Structurer** : paragraphes clairs avec une idée par paragraphe

---

## Conclusion de l'analyse préparatoire

Cette question évalue :
- La compréhension profonde de REST au-delà de "utiliser HTTP"
- La capacité à analyser une application réelle
- La distinction entre architecture théorique et implémentation pratique
- La compréhension du concept crucial de HATEOAS

**Difficulté** : Élevée, car elle demande :
- Une connaissance précise des contraintes REST
- Une capacité d'analyse d'un système réel
- Une réflexion sur le pilotage de l'état applicatif
- Une nuance entre conformité partielle et totale