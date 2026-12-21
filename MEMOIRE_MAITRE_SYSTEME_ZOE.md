# MÉMOIRE MAÎTRE & ARCHITECTURE COMPLÈTE — ÉCOSYSTÈME RENAULT ZOÉ ZE40 (2026–2027)
> **Document de transfert intégral** : à fournir ou copier-coller au début de tout nouveau fil de discussion pour reprendre immédiatement sans perte de contexte.

---

## 1. IDENTITÉ DU VÉHICULE & CONTRAINTES TECHNIQUES STRICTES
- **Véhicule** : Renault Zoé ZE40 (batterie **41 kWh utiles**, chargeur embarqué **Caméléon AC 22 kW Triphasé Type 2**, **0 port CCS / DC**).
- **Règles de navigation & sécurité routière** :
  - **0 péage** (évitement strict des autoroutes à péage).
  - **0 ZFE** (contournement systématique de toutes les Zones à Faibles Émissions).
  - **Évitement des routes sinueuses de montagne** (pas de cols à lacets serrés) et **évitement des intersections difficiles sans visibilité directe** (privilégier grands axes, nationales fluides et giratoires).
  - **Plafond kilométrique entre étapes** : **≤ 80 km maximum** par tronçon.
  - **Plancher batterie** : **≥ 20 %** à chaque étape et à l'arrivée (cible recharge **90 %**, jamais 100 % sauf nécessité exceptionnelle).
  - **Domicile** : adresse et coordonnées GPS exactes (`45.2355, 4.9655`) **strictement masquées** sous le libellé **`▶ DOMICILE`** (départ) / **`◉ DOMICILE`** (arrivée). Ne jamais afficher l'adresse ni le code postal du domicile dans l'interface, les cartes ou les PDF.

---

## 2. RÈGLES BORNES DE RECHARGE & TARIFS CERTIFIÉS (< 0,42 €/kWh)
- **Plafond tarifaire absolu** : **strictement inférieur à 0,42 €/kWh** en AC 22 kW.
- **Opérateurs & Tarifs validés** :
  1. **Lidl (Lidl Plus AC 22 kW)** : **0,180 €/kWh** (prioritaire).
  2. **Sowatt Solutions (Intermarché AC 22 kW)** : **0,300 €/kWh**.
  3. **Plug Inn Fast Charge (AC 22 kW / 23 kW)** : **0,316 €/kWh** (promo en cours — **bascule automatique programmée au 4 janvier 2027 à 00h00** vers le tarif standard).
  4. **Powerdot (Super U AC 22 kW)** : **0,336 €/kWh**.
  5. **Super Partners / Allego / Eoliberty (AC 22 kW)** : **< 0,42 €/kWh**.
  6. **Tesla Destination Charger (Type 2 AC)** : validé uniquement comme **branchement ponctuel le temps de la pause WC** (ex. *Tesla Destination T2A câble attaché — 01250 Tossiat*).
- **Règles strictes WC PMR 24/24** :
  - Gratuit, accessible PMR et ouvert **24h/24** (toilettes communales, aires publiques, Intermarché 24/24).
  - **STRICTEMENT INTERDITS** : toilettes sèches, toilettes turques, WC de magasins **Lidl / Aldi / Netto**, et WC situés à l'intérieur d'hôtels.
  - **Ne jamais modifier ni supprimer** les WC PMR 24/24 existants dans les trajets.

---

## 3. ARCHITECTURE DES DEUX PWA CÔTE À CÔTE (MAC, WEB, IPHONE HORS-LIGNE)
### PWA 1 — Carnet de Route Zoé ZE40 (`T1–T11`)
- **Dossier local Mac** : `~/Systeme_Carnet_Zoe/` (serveur local `http://localhost:8888/multitool.html`, écoute `0.0.0.0`).
- **Dépôt GitHub & Pages** : `https://github.com` → `https://github.io`
- **Structure unifiée (`index.html` = `multitool.html`)** :
  - Barre **`🎛️ Environnement unique`** : bascule 1-clic entre **`💻 Mac`**, **`📱 iPhone (390px)`**, **`🌐 Web`**, **`✈️ Hors-Ligne`**, bouton **`🔄 Actualiser`** (purge caches SW + restaure l'onglet exact actif sans retour à l'accueil) et lien direct **`🚀 ZOE Planner Pro`**.
  - Onglets : **`Itinéraires Aller / Retour` (`T1–T11`)**, **`Récapitulatif`** (trié de `7 km` Hauterives à `598 km` Gilou, Saint-Porchaire séparé à `597 km`), **`Règles & Tarifs`** (+ journal hors-ligne des recharges & coûts €), **`⚡ Carte & Calc`** (carte OpenStreetMap zoom intelligent Auto-Fit, `▶ 0 km — DOMICILE`, simulateur batterie, **`📄 Export PDF (1 page propre + Drive)`** A4 stricte horodatage `CET` Paris + sauvegarde Google Drive `Carnet_Zoe_Exports`, **`🗺️ Ouvrir dans ABRP`**), **`Éditeur`** et **`⚡ Tout-en-Un`**.

### PWA 2 — ZOE Planner Pro (Navigation & Télémétrie OBD/Enode)
- **Dossier local Mac** : `~/ZoePlanner_PWA/` (serveur `server.py` sur port **`8770`**, écoute réseau **`0.0.0.0:8770`**, IP Wi-Fi `http://192.168.68.57:8770`).
- **Dépôt GitHub & Pages** : `https://github.com` → `https://github.io`
- **Interface mobile épurée (iPhone & Mac)** :
  - Micro-barre tactile (`🔄 Actualiser` + `📒 Carnet` + pastille réseau `🟢`/`✈️`).
  - Liste défilante synchronisée avec les **11 itinéraires (`T1–T11`)** + mode **Itinéraire libre**.
  - Boutons externes non fonctionnels supprimés (`ABRP`, `Electus`, `Plans`, `Chargemap`, `GPX`).
  - Champs/boutons techniques (**Coller**, **Sync clés**, **Sync OBD**, **Enode**, **Token**, **API ABRP**) isolés dans le menu repliable **`⚙️ Réglages API, Tokens & Sync OBD`** en bas de page.
  - Fichier `.env` (clés API ABRP/Enode) strictement exclu de Git via `.gitignore`.

---

## 4. INVENTAIRE DES 11 ITINÉRAIRES VALIDÉS (`T1–T11`)
- **T1 à T8** : itinéraires historiques validés (de `7 km` Hauterives jusqu'à `598 km` Gilou).
- **T9 — Dole (`39100`, `275 km` Aller / `550 km` A/R)** : validé avec ABRP, inclut **Tesla Destination T2A (câble attaché) — 01250 Tossiat (`Branchement pause WC`)** + bornes Lidl, Sowatt, Plug Inn Fast Charge et Powerdot.
- **T10 — Oraison (`04700`, `268 km` Aller / `536 km` A/R)** : axes larges `N7 / D4096` sans lacets ni intersections aveugles, 0 péage, 0 ZFE, segments ≤ 64 km (`Saint-Vallier 19 km` → `Lidl Montélimar 78 km` → `Powerdot Carpentras 142 km` → `Sowatt Pertuis 206 km` → `Lidl Manosque 251 km` → `Plug Inn Oraison 268 km`).
- **T11 — Saint-Porchaire (`17250`, `597 km` Aller)** : plafonné strictement à **597 km** et totalement dissocié sans boucle de **Gilou (`598 km`)**, segments ≤ 79 km (`Saint-Vallier 19 km` → `Lidl L'Horme 78 km` → `Powerdot Savigneux 148 km` → `Sowatt Thiers 218 km` → `Lidl Riom 294 km` → `Powerdot Aubusson 369 km` → `Sowatt Guéret 445 km` → `Lidl Saint-Junien 518 km` → `Plug Inn Saint-Porchaire 597 km`).

---

## 5. RÈGLES DE DÉVELOPPEMENT, ANTI-CRASH & SAUVEGARDE (`⚡ Tout-en-Un`)
1. **Scripts concis & atomiques** : chaque bloc exécuté via `⚡ Tout-en-Un` (`📋 Coller & Exécuter le code`) doit rester **< 45 lignes** et s'exécuter en une seule fois sans fragmentation.
2. **Temporisation anti-crash obligatoire** : toujours inclure `time.sleep(1.5)` en fin de script avant la fin d'exécution pour laisser le temps au verrouillage `chflags`, à l'archive ZIP et au push GitHub de se stabiliser.
3. **Auto-réparation & Double Sauvegarde (`zoe_auto_heal.py`)** :
   - Vérifie l'intégrité syntaxique HTML/JS/JSON, synchronise `~/Systeme_Carnet_Zoe/` ↔ `~/Systeme_Carnet_Zoe/repo_gh/` et crée les archives ZIP des **2 PWA** dans `~/Desktop/Sauvegardes_Carnet_Zoe/` (`Sauvegarde_Carnet_Zoe_*.zip` et `Sauvegarde_ZoePlannerPro_*.zip`) en ne conservant que la dernière version saine.
   - En cas d'erreur de code, déclenche automatiquement le **Rollback anti-crash (`PRE_MAJ_*`)**.
4. **Purge des caches PWA** : incrémenter systématiquement `?v=TIMESTAMP` dans les fichiers HTML/JS et `zoe-carnet-v-TIMESTAMP` / `zoe-planner-pro-v-TIMESTAMP` dans `sw.js` à chaque déploiement.
5. **Mode verbeux** : toujours afficher le détail complet des étapes dans la fenêtre terminal sans troncature.

---

## 6. PROMPT DE REPRISE IMMÉDIATE (À COLLER DANS UN NOUVEAU FIL)
> « Voici l'architecture complète de mon système **Carnet de Route Renault Zoé ZE40** (`~/Systeme_Carnet_Zoe`, GitHub `Luckystar26-Zoe/carnet-zoe`, port `8888`) et **ZOE Planner Pro** (`~/ZoePlanner_PWA`, GitHub `Luckystar26-Zoe/zoe-planner-pro`, port `8770`). Respecte strictement toutes mes règles : Zoé ZE40 AC 22 kW (0 DC/CCS), tarifs < 0,42 €/kWh (bascule Plug Inn 4 janv. 2027), segments ≤ 80 km, batterie ≥ 20 %, 0 péage, 0 ZFE, 0 route sinueuse ni intersection sans visibilité, WC PMR 24/24 gratuits (hors Lidl/Aldi/Netto, toilettes sèches/turques ou hôtels), domicile masqué sous `▶ DOMICILE` / `◉ DOMICILE`, scripts < 45 lignes avec `time.sleep(1.5)`, double sauvegarde ZIP et purge cache PWA. Voici ma demande : ... »
