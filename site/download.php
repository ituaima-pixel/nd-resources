<?php
// Downloads for ND Resources' own printable packs.
//   ?session=<Stripe checkout session id>   Stripe sends buyers here after paying: shows their downloads
//                                           as soon as the webhook has saved the order (waits a few seconds if not)
//   ?order=<key>&t=<sig>                    the link in the order email: lists the files in the order
//   ?order=<key>&t=<sig>&file=<pack id>     downloads one file (counted, up to DL_MAX_DOWNLOADS each)
//   ?free=<id>&e=<..>&x=<expiry>&t=<sig>    a newsletter freebie (link in the welcome email and confirm page)

declare(strict_types=1);
require __DIR__ . '/downloads-lib.php';

$help = '<p class=muted>Any problems? Email <a href="mailto:hello@neurodivergentresources.co.uk">hello@neurodivergentresources.co.uk</a> with the email address you used, and we will sort it out.</p>';

// ---- Back from Stripe checkout ----
if (isset($_GET['session'])) {
    $s = (string)$_GET['session'];
    if (!preg_match('/^cs_(live|test)_[A-Za-z0-9]{10,200}$/', $s)) dl_page('Link not valid', '<h1>Sorry, this link is not valid</h1>' . $help);
    $key = dl_order_key($s);
    if (is_file(dl_store('orders') . "/$key.json")) { header('Location: ' . dl_order_link($key), true, 303); exit; }
    $tries = max(0, min(20, (int)($_GET['try'] ?? 0)));
    if ($tries < 20) {
        $next = '/download.php?session=' . rawurlencode($s) . '&try=' . ($tries + 1);
        dl_page('Getting your download ready', '<h1>Thank you for your order</h1><p>We are getting your download ready. This page will update by itself in a few seconds.</p><p class=muted>We have also emailed you a download link, so you can come back to it any time.</p>' . $help,
            '<meta http-equiv=refresh content="3;url=' . htmlspecialchars($next) . '">');
    }
    dl_page('Check your email', '<h1>Thank you for your order</h1><p>Your payment went through, but your download is taking longer than usual to get ready. We will email you a download link in the next few minutes: please check your inbox, and your spam or junk folder.</p>' . $help);
}

// ---- Paid order ----
if (isset($_GET['order'])) {
    $key = (string)$_GET['order'];
    if (!preg_match('/^[0-9a-f]{32}$/', $key) || !hash_equals(dl_sig('order|' . $key), (string)($_GET['t'] ?? ''))) dl_page('Link not valid', '<h1>Sorry, this link is not valid</h1><p>Please use the link in your order email.</p>' . $help);
    $of = dl_store('orders') . "/$key.json";
    $o = dl_read($of);
    if (!$o) dl_page('Order not found', '<h1>Sorry, we can’t find this order</h1>' . $help);
    $pack = dl_pack((string)$o['pack']);
    $files = $pack ? dl_pack_files($pack) : [];
    $base = dl_order_link($key);
    if (isset($_GET['file'])) {
        $want = (string)$_GET['file'];
        foreach ($files as $p) {
            if ($p['id'] !== $want) continue;
            $n = (int)($o['downloads'][$want] ?? 0);
            if ($n >= DL_MAX_DOWNLOADS) dl_page('Download limit reached', '<h1>This file has been downloaded many times</h1><p>To keep our packs from being shared widely, each file can be downloaded ' . DL_MAX_DOWNLOADS . ' times. If you need it again, email us and we will reset it for you.</p>' . $help);
            $o['downloads'][$want] = $n + 1;
            $o['lastDownload'] = date('c');
            dl_write($of, $o);
            dl_send_file($p['file'], 'ND Resources - ' . $p['title'] . '.pdf');
        }
        dl_page('File not found', '<h1>Sorry, that file is not part of this order</h1>' . $help);
    }
    $list = implode('', array_map(fn($p) => '<li><span><strong>' . htmlspecialchars($p['title']) . '</strong><span class=muted>PDF, ' . (int)$p['pages'] . ' A4 pages</span></span><a class=btn href="' . htmlspecialchars($base . '&file=' . rawurlencode($p['id'])) . '">Download</a></li>', $files));
    dl_page('Your downloads', '<h1>Your downloads</h1><p>Thank you for supporting ND Resources. Your ' . (count($files) > 1 ? 'packs are' : 'pack is') . ' ready:</p><ul class=files>' . $list . '</ul>'
        . '<p class=muted>This link is also in your order email, so you can download again on another device. Print as many copies as you need for your own family, classroom or clinic. Please don’t share the file itself.</p>' . $help
        . '<p><a href="/printables/">Back to printables</a></p>');
}

// ---- Newsletter freebie ----
if (isset($_GET['free'])) {
    $id = (string)$_GET['free'];
    $e = (string)($_GET['e'] ?? '');
    $x = (int)($_GET['x'] ?? 0);
    $ok = preg_match('/^[a-z0-9-]{1,60}$/', $id) && preg_match('/^[0-9a-f]{16}$/', $e) && hash_equals(dl_sig("free|$id|$e|$x"), (string)($_GET['t'] ?? ''));
    $f = $ok ? dl_freebie($id) : null;
    if (!$f) dl_page('Link not valid', '<h1>Sorry, this link is not valid</h1><p>Please use the link in your newsletter welcome email.</p>' . $help);
    if ($x < time()) dl_page('Link expired', '<h1>This link has expired</h1><p>Email us and we will send you a new one.</p>' . $help);
    dl_send_file($f['file'], 'ND Resources - ' . $f['title'] . '.pdf');
}

header('Location: /printables/', true, 302);
