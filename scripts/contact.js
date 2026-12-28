/* Formulaire de contact : contrôle des champs, envoi sans quitter la page, compte rendu.
   Le succès n'est annoncé que sur la réponse du serveur. */
(function () {
  var f = document.getElementById('formulaire-contact');
  if (!f || !window.fetch || !window.URLSearchParams) return;
  var bouton = f.querySelector('button'), etat = f.querySelector('.etat');
  var debut = Date.now();
  bouton.disabled = false;

  function dire(texte, genre) {
    etat.textContent = texte;
    etat.className = 'etat' + (genre ? ' ' + genre : '');
  }

  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    /* des espaces ne suffisent pas à remplir un champ obligatoire */
    Array.prototype.forEach.call(f.querySelectorAll('[required]'), function (c) {
      if (c.value && !c.value.trim()) c.value = '';
    });
    if (!f.reportValidity()) return;
    f.elements.duree.value = Date.now() - debut;
    bouton.disabled = true;
    dire('Envoi en cours…');
    var arret = window.AbortController ? new AbortController() : null;
    var minuterie = arret && setTimeout(function () { arret.abort(); }, 20000);
    fetch(f.action, { method: 'POST', body: new URLSearchParams(new FormData(f)), signal: arret && arret.signal })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (d && d.ok === true) { f.reset(); debut = Date.now(); dire(d.message, 'ok'); }
        else dire(d.message || 'Le message n’a pas été transmis.', 'erreur');
      })
      .catch(function () {
        dire('Le message n’a pas été transmis : le serveur ne répond pas. Le texte saisi est conservé.', 'erreur');
      })
      .then(function () { bouton.disabled = false; clearTimeout(minuterie); });
  });
})();
