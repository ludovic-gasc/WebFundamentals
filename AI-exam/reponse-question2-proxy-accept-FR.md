# Réponse à la Question 2 - Serveur Proxy et En-tête Accept

## Question

**Comment un serveur proxy doit-il réagir à une requête HTTP contenant l'en-tête suivant ?**

```
Accept: application/ld+json;q=1,application/n-quads;q=0.9555
```

---

## Réponse détaillée

### 1. Contexte : la négociation de contenu HTTP

L'en-tête `Accept` fait partie du mécanisme de **négociation de contenu HTTP** (content negotiation). Ce mécanisme permet au client et au serveur de s'accorder sur le meilleur format de représentation mutuellement compréhensible pour une ressource donnée.

Dans ce processus :
- Le client exprime ses préférences via l'en-tête **`Accept`**
- Le serveur indique son choix via l'en-tête **`Content-Type`** dans la réponse

### 2. Analyse de l'en-tête fourni

L'en-tête `Accept: application/ld+json;q=1,application/n-quads;q=0.9555` contient deux types de médias avec leurs facteurs de qualité :

- **`application/ld+json;q=1`** : JSON-LD avec un facteur de qualité de 1 (préférence maximale)
- **`application/n-quads;q=0.9555`** : N-Quads avec un facteur de qualité de 0.9555 (préférence très légèrement inférieure)

Le **facteur de qualité `q`** varie entre 0 et 1 :
- `q=1` (ou omis) indique la préférence maximale
- Des valeurs plus basses indiquent des préférences moindres

Ici, le client préfère JSON-LD, mais accepte également N-Quads avec une préférence presque équivalente. Les deux formats sont des formats RDF (Linked Data).

### 3. Rôle du proxy dans l'architecture HTTP

Un serveur proxy est un **intermédiaire transparent** dans la communication HTTP. Selon le principe de **transparence HTTP**, le proxy doit respecter la sémantique du protocole HTTP sans altérer la négociation de contenu entre le client et le serveur d'origine.

Le proxy peut être :
- Un **forward proxy** (côté client) : typiquement utilisé pour le caching
- Un **reverse proxy** (côté serveur) : utilisé pour le load balancing, le routing, etc.

Dans les deux cas, son comportement vis-à-vis de la négociation de contenu reste identique.

### 4. Comportement attendu du proxy

**Le proxy doit transmettre fidèlement la requête au serveur d'origine** avec l'en-tête `Accept` intact. Voici le processus détaillé :

#### Étape 1 : Réception de la requête
Le proxy reçoit la requête du client contenant :
```
Accept: application/ld+json;q=1,application/n-quads;q=0.9555
```

#### Étape 2 : Transmission au serveur d'origine
Le proxy **transmet la requête sans modifier l'en-tête `Accept`** au serveur d'origine. Il ne décide PAS du format de représentation à retourner.

#### Étape 3 : Négociation par le serveur d'origine
C'est le **serveur d'origine** qui effectue la négociation de contenu :
- Si le serveur supporte `application/ld+json`, il le choisira (q=1, préférence maximale)
- Sinon, s'il supporte `application/n-quads`, il le choisira (q=0.9555)
- Si aucun des deux formats n'est disponible, le serveur retournera une erreur **`406 Not Acceptable`**

#### Étape 4 : Transmission de la réponse
Le proxy transmet la réponse du serveur au client, incluant :
- L'en-tête `Content-Type` indiquant le format choisi (ex: `Content-Type: application/ld+json`)
- Le corps de la réponse dans le format négocié

### 5. Cas particulier : proxy avec cache

Si le proxy joue également un rôle de **cache** :

- **Si une représentation est en cache** et que son format correspond aux préférences du client (ex: `application/ld+json` en cache), le proxy peut la servir directement sans interroger le serveur d'origine
- **Si le format en cache ne correspond pas** aux préférences du client, le proxy doit interroger le serveur d'origine pour obtenir une représentation acceptable
- Le cache doit respecter les en-têtes de contrôle de cache (`Cache-Control`, `ETag`, etc.)

### 6. Principe fondamental : la transparence HTTP

Le point crucial est que **le proxy ne modifie pas la négociation de contenu**. Il agit comme un intermédiaire transparent qui :
- Préserve les préférences du client
- Laisse le serveur d'origine effectuer le choix du format
- Transmet fidèlement la réponse

Cette transparence est essentielle pour maintenir l'architecture du Web et permettre aux clients et serveurs de communiquer efficacement, même en présence d'intermédiaires.

### Conclusion

Un serveur proxy doit **transmettre fidèlement** l'en-tête `Accept` au serveur d'origine sans le modifier. La négociation de contenu reste une interaction entre le client et le serveur d'origine. Le proxy facilite cette communication en tant qu'intermédiaire transparent, et peut optimiser les performances via le caching, mais ne décide jamais du format de représentation à retourner.

---

## Concepts clés mobilisés

- **Négociation de contenu HTTP** (content negotiation)
- **En-tête Accept** et facteurs de qualité `q`
- **Transparence HTTP** et rôle des intermédiaires
- **Proxy forward** et **reverse proxy**
- **Caching** et respect des préférences client
- **Formats RDF** : JSON-LD et N-Quads

## Références du cours

- Web APIs - Content Negotiation : `web-apis/index.html:884-909`
- Architecture - HTTP Transparency : `architecture/index.html:1293-1319`
- Architecture - Proxies : `architecture/index.html:1370-1380`