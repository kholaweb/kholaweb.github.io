/* Carrousel des pages de recueil et visionneuse avec zoom.
   Sans JavaScript, la page garde son défilement horizontal et l'agrandissement par ancre.
   Fichiers attendus pour chaque page : nom.png, nom-grand.jpg et, pour le zoom, nom-zoom.jpg. */
(function () {
  var douce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
  var ZOOMS = [1, 1.5, 2, 2.5, 3, 4];
  var vis, cadre, image, legende, numero, taux, pages = [], rang = 0, z = 1, apres = null;

  function el(nom, classe, texte) {
    var e = document.createElement(nom);
    if (classe) e.className = classe;
    if (texte) e.textContent = texte;
    return e;
  }
  function bouton(classe, texte, libelle, action) {
    var b = el('button', classe, texte);
    b.type = 'button';
    b.setAttribute('aria-label', libelle);
    b.title = libelle;
    b.addEventListener('click', action);
    return b;
  }

  /* ---------- visionneuse ---------- */
  function ajuster() {
    if (!image.naturalWidth) return;
    var r = image.naturalHeight / image.naturalWidth;
    var l = Math.min(cadre.clientWidth - 16, (cadre.clientHeight - 16) / r);
    image.style.width = Math.round(l * z) + 'px';
    cadre.classList.toggle('mobile', z > 1);
    taux.textContent = Math.round(z * 100) + ' %';
  }

  /* change de grossissement en gardant sous les yeux le point (x, y) du cadre */
  function zoomer(nouveau, x, y) {
    nouveau = Math.max(1, Math.min(4, nouveau));
    if (x === undefined) { x = cadre.clientWidth / 2; y = cadre.clientHeight / 2; }
    var avant = image.getBoundingClientRect(), c = cadre.getBoundingClientRect();
    var fx = (x - (avant.left - c.left)) / avant.width, fy = (y - (avant.top - c.top)) / avant.height;
    z = nouveau;
    ajuster();
    var ap = image.getBoundingClientRect();
    cadre.scrollLeft += (ap.left - c.left) + fx * ap.width - x;
    cadre.scrollTop += (ap.top - c.top) + fy * ap.height - y;
    if (z > 1) affiner();
  }
  function cran(sens) {
    var i = 0;
    while (i < ZOOMS.length - 1 && ZOOMS[i] < z - 0.01) i++;
    zoomer(ZOOMS[Math.max(0, Math.min(ZOOMS.length - 1, i + sens))]);
  }

  /* l'image fine n'est chargée qu'au premier zoom */
  function affiner() {
    var p = pages[rang];
    if (p.fine || !p.zoom) return;
    p.fine = true;
    var i = new Image();
    i.onload = function () { p.src = p.zoom; if (pages[rang] === p) image.src = p.zoom; };
    i.src = p.zoom;
  }

  function montrer(i) {
    rang = (i + pages.length) % pages.length;
    var p = pages[rang];
    z = 1;
    image.alt = p.alt;
    image.src = p.src;
    legende.textContent = p.legende;
    numero.textContent = (rang + 1) + ' / ' + pages.length;
    cadre.scrollLeft = cadre.scrollTop = 0;
    ajuster();
  }

  function construire() {
    if (vis) return;
    vis = el('dialog', 'visionneuse');
    vis.setAttribute('aria-label', 'Page du recueil agrandie');
    var barre = el('div', 'vis-barre');
    numero = el('span', 'vis-num');
    taux = el('span', 'vis-taux');
    var g1 = el('div', 'vis-groupe'), g2 = el('div', 'vis-groupe');
    g1.append(bouton('', '‹', 'Page précédente', function () { montrer(rang - 1); }), numero,
              bouton('', '›', 'Page suivante', function () { montrer(rang + 1); }));
    g2.append(bouton('', '−', 'Réduire', function () { cran(-1); }), taux,
              bouton('', '+', 'Agrandir', function () { cran(1); }),
              bouton('', 'Page entière', 'Revenir à la page entière', function () { zoomer(1); }));
    barre.append(g1, g2, bouton('vis-fermer', 'Fermer', 'Fermer l’agrandissement', function () { vis.close(); }));
    cadre = el('div', 'vis-cadre');
    cadre.tabIndex = 0;
    image = el('img');
    image.draggable = false;
    image.addEventListener('load', ajuster);
    image.addEventListener('dblclick', function (ev) {
      var c = cadre.getBoundingClientRect();
      zoomer(z > 1 ? 1 : 2.5, ev.clientX - c.left, ev.clientY - c.top);
    });
    cadre.append(image);
    legende = el('p', 'vis-legende');
    vis.append(barre, cadre, legende);
    document.body.append(vis);

    /* déplacement à la souris ; au doigt, le défilement natif suffit */
    var prise = null;
    cadre.addEventListener('pointerdown', function (ev) {
      if (ev.pointerType !== 'mouse' || ev.button || z <= 1) return;
      prise = { x: ev.clientX + cadre.scrollLeft, y: ev.clientY + cadre.scrollTop };
      cadre.setPointerCapture(ev.pointerId);
    });
    cadre.addEventListener('pointermove', function (ev) {
      if (!prise) return;
      cadre.scrollLeft = prise.x - ev.clientX;
      cadre.scrollTop = prise.y - ev.clientY;
    });
    cadre.addEventListener('pointerup', function () { prise = null; });
    cadre.addEventListener('pointercancel', function () { prise = null; });

    vis.addEventListener('keydown', function (ev) {
      if (ev.key === '+' || ev.key === '=') cran(1);
      else if (ev.key === '-') cran(-1);
      else if (ev.key === '0') zoomer(1);
      else if (ev.key === 'ArrowLeft' && z === 1) montrer(rang - 1);
      else if (ev.key === 'ArrowRight' && z === 1) montrer(rang + 1);
      else return;
      ev.preventDefault();
    });
    vis.addEventListener('close', function () {
      document.documentElement.style.overflow = '';
      if (apres) apres(rang);
    });
    window.addEventListener('resize', function () { if (vis.open) ajuster(); });
  }

  function ouvrir(liste, i, retour) {
    construire();
    pages = liste;
    apres = retour;
    document.documentElement.style.overflow = 'hidden';
    vis.showModal();
    montrer(i);
  }

  /* ---------- carrousels ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('.feuilleteur'), function (bloc) {
    var piste = bloc.querySelector('.feuilleteur-pages');
    var liens = Array.prototype.slice.call(bloc.querySelectorAll('.feuilleteur-pages a'));
    if (!piste || !liens.length || !window.HTMLDialogElement) return;
    var liste = liens.map(function (a) {
      var img = a.querySelector('img');
      var grand = img.getAttribute('src').replace(/\.png$/, '-grand.jpg');
      var cible = document.querySelector(a.getAttribute('href') + ' .zoom-legende');
      var p = { src: grand, zoom: grand.replace('-grand.jpg', '-zoom.jpg'), alt: img.alt,
                legende: cible ? cible.textContent : img.alt };
      img.setAttribute('src', grand);
      return p;
    });
    bloc.classList.add('carrousel');
    var courant = 0, num = el('span', 'car-num'), titre = el('p', 'car-legende');
    num.setAttribute('aria-live', 'polite');

    function etiqueter() {
      num.textContent = (courant + 1) + ' / ' + liens.length;
      titre.textContent = liste[courant].legende;
    }
    function aller(i, mode) {
      courant = (i + liens.length) % liens.length;
      piste.scrollTo({ left: courant * piste.clientWidth, behavior: mode || douce });
      etiqueter();
    }

    var barre = el('div', 'car-commandes');
    barre.append(
      bouton('', '‹', 'Page précédente', function () { aller(courant - 1); }), num,
      bouton('', '›', 'Page suivante', function () { aller(courant + 1); }),
      bouton('car-zoom', 'Agrandir', 'Agrandir la page affichée', function () { voir(courant); }));
    piste.after(barre, titre);

    function voir(i) { ouvrir(liste, i, function (r) { aller(r, 'auto'); }); }
    liens.forEach(function (a, i) {
      a.addEventListener('click', function (ev) { ev.preventDefault(); voir(i); });
    });
    piste.tabIndex = 0;
    piste.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowLeft') aller(courant - 1);
      else if (ev.key === 'ArrowRight') aller(courant + 1);
      else return;
      ev.preventDefault();
    });
    /* après un glissement du doigt, la position suit la page visible */
    var attente;
    piste.addEventListener('scroll', function () {
      clearTimeout(attente);
      attente = setTimeout(function () {
        if (!piste.clientWidth) return;
        courant = Math.max(0, Math.min(liens.length - 1, Math.round(piste.scrollLeft / piste.clientWidth)));
        etiqueter();
      }, 120);
    });
    window.addEventListener('resize', function () { aller(courant, 'auto'); });
    etiqueter();
  });
})();
