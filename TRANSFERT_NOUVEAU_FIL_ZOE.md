# CONTEXTE MAÎTRE DE REPRISE — SYSTÈME CARNET ZOÉ ZE40 (Généré le 25/12/2026 06:48)

## 1. RÈGLES D'INTERACTION & PROTOCOLE MACOS (STRICT)
- **Zéro collage de gros fichiers** : Ne jamais demander de coller `zoe_toolkit_srv.py` ou `zoe_shared.js` entiers dans le chat (risque de plantage). Toujours procéder par **commandes courtes en une seule ligne (< 20 lignes)** avec `chflags -R nouchg` avant modification et `chflags -R uchg` après.
- **Anti-écrasement presse-papiers** : Le serveur local `127.0.0.1:8888/run` copie `✅ SUCCES (code 0)` à la fin de chaque commande. Pour lire un diagnostic, toujours écrire dans `/tmp/diag.txt` et ouvrir avec `open -a TextEdit /tmp/diag.txt`.
- **Nettoyage systématique** : Terminer chaque intervention par `python3 ~/Google Drive/Mon Drive/Carnet_Zoe_Master/03_Serveur_et_Scripts/clean_win.py`.
- **Synchronisation unifiée** : Exécuter `python3 ~/Google Drive/Mon Drive/Carnet_Zoe_Master/03_Serveur_et_Scripts/sync_systeme_zoe.py` pour synchroniser simultanément `carnet-zoe` (`~/Google Drive/Mon Drive/Carnet_Zoe_Master/01_PWA_Carnet_Zoe`), `zoe-planner-pro` (`/Users/bruno/Library/CloudStorage/GoogleDrive-bruno.vabre@gmail.com/Mon Drive/Carnet_Zoe_Master/02_PWA_ZOE_Planner_Pro`), horodater `sw.js`, pousser sur GitHub Pages (`git pull --rebase --autostash && git push`), relancer `zoe_toolkit_srv.py` (port `8888`) et reverrouiller (`chflags -R uchg`).

## 2. ARCHITECTURE DES FICHIERS & DÉPÔTS
- **Dossier maître (Google Drive)** : `~/Google Drive/Mon Drive/Carnet_Zoe_Master/03_Serveur_et_Scripts/` (`zoe_toolkit_srv.py`, `stations_irve.json`, `sync_systeme_zoe.py`, `generer_transfert_fil.py`, `clean_win.py`, `maj_carnet.py`).
- **PWA 1 (`Carnet Zoé` + `Tout-en-Un` + `Widgets`)** : `~/Google Drive/Mon Drive/Carnet_Zoe_Master/01_PWA_Carnet_Zoe/` -> `https://github.io`
- **PWA 2 (`ZOE Planner Pro`)** : `/Users/bruno/Library/CloudStorage/GoogleDrive-bruno.vabre@gmail.com/Mon Drive/Carnet_Zoe_Master/02_PWA_ZOE_Planner_Pro` -> `https://github.io`
- **Purge navigateur** : Bouton **Actualiser** dans la barre supérieure (`Cmd+R` + `Cmd+Option+R` + `Cmd+Option+E`) après 25s de déploiement GitHub Pages.

## 3. RÉFÉRENTIEL IRVE CERTIFIÉ (`stations_irve.json` + `/live_bornes` + repli HTTPS)


## 4. MÉMOIRE MAÎTRE & SOLUTIONS CERTIFIÉES (SYNTHÈSE)


## 5. INDEX DES SOLUTIONS CERTIFIÉES

