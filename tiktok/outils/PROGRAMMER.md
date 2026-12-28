# Programmer les TikTok MP dans TikTok Studio

Chrome de l'iMac « Mode Parano » (deviceId 994847e4-8543-4f35-87c5-a887ad85f045), compte @mode.parano. Jamais Metricool.

1. Fabriquer : ajouter les entrées dans `../videos.json`, puis `python3 make_tiktok.py ../videos.json <dates>`, regarder les images, PR et fusion.
2. Onglet A (source) : une page de mode-parano.com (ex. /go-test-404). La CSP de TikTok bloque tout chargement externe, d'où le presse-papiers.
   - Charger dans `window.__B[date]` le texte `MPFILE:AAAA-MM-JJ-slug.mp4:<base64 de video.mp4>` (fetch de raw.githubusercontent.com).
   - Créer un bouton qui fait `navigator.clipboard.writeText(window.__B[window.__cur])` puis affiche `OK <date>`.
3. Onglet B : https://www.tiktok.com/tiktokstudio/upload ; injecter `CAP` puis `programmer.js`.
4. Pour chaque vidéo :
   - onglet A : `window.__cur='DATE'`, cliquer le bouton (clic réel, par ref) ;
   - onglet B : bouton « Importer » si on n'est plus sur la page d'envoi (ne pas recharger), `window.__got=''; paste()`, clic réel dans la zone, ctrl+v, `await V('DATE', ['Chill Vibes','7:30 AM','Secret','lucid'])`.
   - Si `STOP` : ne rien publier, regarder l'écran, recommencer (bouton « Supprimer » de l'envoi).
5. Contrôler la liste « Publications » (date 18:00, légende, pas de doublon), fermer les onglets.

Pièges : ne jamais cliquer « Publier maintenant » ; programmation limitée à 30 jours (à l'heure près) ; `execCommand('insertText')` double la légende.
