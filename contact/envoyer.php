<?php
/* Formulaire de contact de KholaWeb, pour les pages perso de Free.
   L'adresse du destinataire est dans destinataire.php, qui n'est pas dans le depot.
   Ecrit sans rien de recent, pour fonctionner quelle que soit la version de PHP.
   Le script ne repond « transmis » que si mail() a accepte le message. */
error_reporting(0);

include dirname(__FILE__) . '/destinataire.php';   /* hors du depot public */
if (empty($destinataire)) { header('HTTP/1.1 500 Internal Server Error'); exit; }
$journal = dirname(__FILE__) . '/limite.php';   /* heures et empreintes des envois */
$par_heure = 5;                                 /* messages par visiteur */
$par_jour = 50;                                 /* au total : menage le quota de Free */

$origines = array('https://hdehaan.pages-perso.free.fr', 'http://hdehaan.pages-perso.free.fr',
                  'https://www.kholaweb.com', 'https://kholaweb.github.io');
if (isset($_SERVER['HTTP_ORIGIN']) && in_array($_SERVER['HTTP_ORIGIN'], $origines)) {
    header('Access-Control-Allow-Origin: ' . $_SERVER['HTTP_ORIGIN']);
    header('Vary: Origin');
}
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function repondre($ok, $message, $statut = '') {
    if ($statut != '') header('HTTP/1.1 ' . $statut);
    echo '{"ok":' . ($ok ? 'true' : 'false') . ',"message":"' . addcslashes($message, "\"\\") . '"}';
    exit;
}

function champ($nom) {
    if (!isset($_POST[$nom]) || !is_string($_POST[$nom])) return '';
    $v = $_POST[$nom];
    if (function_exists('get_magic_quotes_gpc') && @get_magic_quotes_gpc()) $v = stripslashes($v);
    return trim($v);
}

function longueur($v) {
    return preg_match_all('/./su', $v, $m);
}

if ($_SERVER['REQUEST_METHOD'] != 'POST') {
    $pret = function_exists('mail') ? 'true' : 'false';
    header('HTTP/1.1 405 Method Not Allowed');
    echo '{"ok":false,"pret":' . $pret . ',"message":"Envoi par le formulaire seulement."}';
    exit;
}

/* robots : champ piege, puis duree de saisie fournie par la page */
if (champ('site') != '') repondre(false, 'Message refusé.', '400 Bad Request');
if ((int) champ('duree') < 3000) {
    repondre(false, 'Envoi trop rapide : patienter quelques secondes puis recommencer.', '400 Bad Request');
}

$nom = champ('nom');
$courriel = champ('courriel');
$objet = champ('objet');
$message = champ('message');

if ($nom == '' || $courriel == '' || $objet == '' || $message == '') {
    repondre(false, 'Les quatre champs sont nécessaires.', '400 Bad Request');
}
/* un saut de ligne dans un en-tete permettrait d'ajouter des destinataires */
if (preg_match('/[\r\n\0]/', $nom . $courriel . $objet)) repondre(false, 'Message refusé.', '400 Bad Request');
foreach (array($nom, $courriel, $objet, $message) as $v) {
    if (!preg_match('//u', $v)) repondre(false, 'Texte illisible (encodage).', '400 Bad Request');
}
if (longueur($nom) > 100 || longueur($courriel) > 150 || longueur($objet) > 150 || longueur($message) > 5000) {
    repondre(false, 'Un des champs est trop long.', '400 Bad Request');
}
if (!preg_match('/^[A-Za-z0-9._%+\-]+@[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?\.[A-Za-z]{2,}$/', $courriel)
    || (function_exists('filter_var') && !filter_var($courriel, FILTER_VALIDATE_EMAIL))) {
    repondre(false, "L'adresse électronique n'est pas valide.", '400 Bad Request');
}
if (preg_match_all('~https?://|www\.~i', $objet . ' ' . $message, $m) > 3) {
    repondre(false, 'Trop de liens dans le message.', '400 Bad Request');
}

/* limitation : on ne garde qu'une empreinte du visiteur, pendant un jour */
$maintenant = time();
$empreinte = md5($_SERVER['REMOTE_ADDR'] . date('Y-m-d') . dirname(__FILE__));
$gardees = array();
$siennes = 0;
$lignes = @file($journal);
if ($lignes) {
    foreach ($lignes as $ligne) {
        $p = explode(' ', trim($ligne));
        if (count($p) == 2 && preg_match('/^[0-9]+$/', $p[0]) && $maintenant - $p[0] < 86400) {
            $gardees[] = trim($ligne);
            if ($p[1] == $empreinte && $maintenant - $p[0] < 3600) $siennes++;
        }
    }
}
if ($siennes >= $par_heure || count($gardees) >= $par_jour) {
    repondre(false, 'Trop de messages en peu de temps : réessayer plus tard.', '429 Too Many Requests');
}

/* la tentative est comptee avant l'envoi : des refus repetes feraient bloquer mail() */
$gardees[] = $maintenant . ' ' . $empreinte;
$f = @fopen($journal, 'w');
if ($f) {
    fwrite($f, "<?php exit; ?>\n" . implode("\n", $gardees) . "\n");
    fclose($f);
}

/* Free jette comme « spam » un message dont l'en-tete From est impose : le serveur
   met lui-meme l'expediteur. mail() repond alors « vrai » malgre le rejet, qui n'est
   signale que par un avertissement : on le recueille pour ne pas annoncer a tort
   que le message est transmis. */
$incidents = 0;
function noter($numero, $texte) {
    global $incidents;
    $incidents++;
    return true;
}

$sujet = '=?UTF-8?B?' . base64_encode('[KholaWeb] ' . $objet) . '?=';
$corps = "Nom : $nom\nAdresse : $courriel\nObjet : $objet\n\n"
       . wordwrap(str_replace("\r\n", "\n", $message), 900, "\n") . "\n";
$entetes = "Reply-To: $courriel\nContent-Type: text/plain; charset=UTF-8";

set_error_handler('noter');
$accepte = mail($destinataire, $sujet, $corps, $entetes);
restore_error_handler();

if (!$accepte || $incidents > 0) {
    repondre(false, "Le message n'a pas été transmis : le serveur d'envoi l'a refusé.", '502 Bad Gateway');
}
repondre(true, 'Message transmis. Merci.');
