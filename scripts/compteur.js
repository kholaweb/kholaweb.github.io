/* ══ Compteur de visites : GoatCounter ═══════════════════════════════════
   Ni cookie ni identifiant de visiteur. Les chiffres se lisent sur
   https://kholaweb.goatcounter.com.

   Seules comptent les pages servies par free.fr ou par GitHub Pages : une
   page ouverte depuis l'ordinateur n'est pas comptée. Pour exclure ses
   propres visites d'un navigateur, y ouvrir une page du site en ajoutant
   #toggle-goatcounter à la fin de son adresse.                           */

(function () {
  'use strict';

  if (!/(^|\.)free\.fr$|^kholaweb\.github\.io$/.test(location.hostname)) return;

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://kholaweb.goatcounter.com/count');
  document.head.appendChild(s);
})();
