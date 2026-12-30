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

  /* Clics vers les recueils vendus sur Payhip : chacun est compté comme un
     événement « payhip/<recueil><page d'origine> ». Dans le tableau de bord,
     saisir « payhip » dans « Filter paths » ne montre qu'eux.              */
  var recueils = {
    pHb4u: 'E1', Z7oAg: 'E2', Z4YW: 'E3', '4Vhaf': 'I1', Epak7: 'M1',
    NnXqd: 'M2', TViO7: 'M3', Q3Rqn: 'M4', YmgwO: 'M5', b1zEZ: 'M6',
    '2ABgC': 'M1-M6'
  };

  function clic(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;   // molette seulement
    var a = e.target.closest && e.target.closest('a[href*="payhip.com/b/"]');
    if (!a || !window.goatcounter || !window.goatcounter.count) return;
    var id = a.href.split('payhip.com/b/')[1].split(/[/?#]/)[0];
    var code = recueils[id] || id;
    window.goatcounter.count({
      path: 'payhip/' + code + location.pathname,
      title: 'Clic vers Payhip : recueil ' + code,
      event: true
    });
  }
  document.addEventListener('click', clic, true);
  document.addEventListener('auxclick', clic, true);
})();
