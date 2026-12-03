<?php
// Free newsletter sign-up, with double opt-in.
//   POST                 a sign-up form: saves a pending sign-up and emails a confirmation link
//   GET ?confirm=<token> the link in that email: adds the person to the Brevo list(s) and sends the welcome email
//   GET ?unsub=<email>&t=<sig>  one-click leave link in our own emails
//   GET ?sync=1          pushes confirmed people that could not be sent to Brevo yet (run after each deploy)
// Records are kept one folder above public_html, so the public can't read them.
// The Brevo API key is written to newsletter/brevo-api-key by the deploy, from the GitHub secret BREVO_API_KEY.

declare(strict_types=1);
require __DIR__ . '/downloads-lib.php'; // free printable for new subscribers (see packs.json "freebies")

const NL_SITE = 'https://www.neurodivergentresources.co.uk';
const NL_FROM_EMAIL = 'hello@neurodivergentresources.co.uk';
const NL_FROM_NAME = 'ND Resources';
// Interest => Brevo list name. Lists are found (or made) in Brevo automatically the first time they are needed.
const NL_LISTS = [
    'family' => 'ND Resources newsletter: Families and everyday life',
    'pro' => 'ND Resources newsletter: Professionals',
];
const NL_INTEREST_LABELS = ['family' => 'Families and everyday life', 'pro' => 'Professionals'];
const NL_PENDING_DAYS = 7;

$wantsJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function nl_store(string $sub = ''): string {
    $d = dirname(__DIR__) . '/newsletter' . ($sub !== '' ? "/$sub" : '');
    if (!is_dir($d)) @mkdir($d, 0700, true);
    return $d;
}
function nl_secret(): string {
    $f = nl_store() . '/.secret';
    if (!is_file($f)) @file_put_contents($f, bin2hex(random_bytes(32)));
    return (string)@file_get_contents($f);
}
function nl_key(string $email): string { return hash('sha256', strtolower($email)); }
function nl_unsub_link(string $email): string {
    $t = substr(hash_hmac('sha256', 'unsub|' . strtolower($email), nl_secret()), 0, 32);
    return NL_SITE . '/subscribe.php?unsub=' . rawurlencode($email) . '&t=' . $t;
}
function nl_read(string $file): ?array { return is_file($file) ? (json_decode((string)file_get_contents($file), true) ?: null) : null; }
function nl_write(string $file, array $data): void { @file_put_contents($file, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX); }

// ---- Brevo ----
function nl_api_key(): string { return trim((string)@file_get_contents(nl_store() . '/brevo-api-key')); }
function nl_brevo(string $method, string $path, ?array $body = null): array {
    $key = nl_api_key();
    if ($key === '' || !function_exists('curl_init')) return [0, null];
    $ch = curl_init('https://api.brevo.com/v3' . $path);
    curl_setopt_array($ch, [
        CURLOPT_CUSTOMREQUEST => $method, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15,
        CURLOPT_HTTPHEADER => ['api-key: ' . $key, 'accept: application/json', 'content-type: application/json'],
    ]);
    if ($body !== null) curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($body));
    $res = curl_exec($ch);
    $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    if ($code >= 400 || $code === 0) @file_put_contents(nl_store() . '/brevo-errors.log', date('c') . " $method $path $code " . substr((string)$res, 0, 300) . "\n", FILE_APPEND);
    return [$code, is_string($res) ? json_decode($res, true) : null];
}
// Brevo list IDs for each interest, looked up by name (and made, with a folder, if missing). Cached in lists.json.
function nl_list_ids(): ?array {
    $cache = nl_read(nl_store() . '/lists.json');
    if ($cache && count(array_intersect_key($cache, NL_LISTS)) === count(NL_LISTS)) return $cache;
    $ids = [];
    $have = [];
    for ($off = 0; $off < 500; $off += 50) {
        [$c, $r] = nl_brevo('GET', "/contacts/lists?limit=50&offset=$off");
        if ($c !== 200) return null;
        foreach ($r['lists'] ?? [] as $l) $have[$l['name']] = (int)$l['id'];
        if (count($r['lists'] ?? []) < 50) break;
    }
    $folder = null;
    foreach (NL_LISTS as $interest => $name) {
        if (isset($have[$name])) { $ids[$interest] = $have[$name]; continue; }
        if ($folder === null) {
            [$c, $r] = nl_brevo('GET', '/contacts/folders?limit=50&offset=0');
            foreach ($r['folders'] ?? [] as $f) if ($f['name'] === 'ND Resources') $folder = (int)$f['id'];
            if ($folder === null) { [$c, $r] = nl_brevo('POST', '/contacts/folders', ['name' => 'ND Resources']); $folder = (int)($r['id'] ?? 0); }
            if (!$folder) return null;
        }
        [$c, $r] = nl_brevo('POST', '/contacts/lists', ['name' => $name, 'folderId' => $folder]);
        if (empty($r['id'])) return null;
        $ids[$interest] = (int)$r['id'];
    }
    nl_write(nl_store() . '/lists.json', $ids);
    return $ids;
}
// Adds (or updates) one confirmed subscriber in Brevo. True when Brevo accepted it.
function nl_push(array $sub): bool {
    $lists = nl_list_ids();
    if (!$lists) return false;
    $want = array_values(array_intersect_key($lists, array_flip($sub['interests'])));
    $drop = array_values(array_diff($lists, $want));
    [$c] = nl_brevo('POST', '/contacts', ['email' => $sub['email'], 'listIds' => $want, 'updateEnabled' => true, 'emailBlacklisted' => false]);
    if ($c < 200 || $c >= 300) return false;
    if ($drop) nl_brevo('PUT', '/contacts/' . rawurlencode($sub['email']), ['unlinkListIds' => $drop]);
    return true;
}
// Sends our own emails (confirm, welcome) through Brevo when the key is set, otherwise through the server's mail.
function nl_mail(string $to, string $subject, string $text, string $html): bool {
    if (nl_api_key() !== '') {
        [$c] = nl_brevo('POST', '/smtp/email', [
            'sender' => ['name' => NL_FROM_NAME, 'email' => NL_FROM_EMAIL], 'to' => [['email' => $to]],
            'subject' => $subject, 'htmlContent' => $html, 'textContent' => $text, 'tags' => ['newsletter-signup'],
        ]);
        if ($c >= 200 && $c < 300) return true;
    }
    $b = 'nd' . bin2hex(random_bytes(12));
    $headers = 'From: ' . NL_FROM_NAME . ' <' . NL_FROM_EMAIL . ">\r\nMIME-Version: 1.0\r\nContent-Type: multipart/alternative; boundary=\"$b\"";
    $body = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($text))
          . "--$b\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($html)) . "--$b--\r\n";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers);
}

// ---- Email templates (plain text and a simple, calm HTML version) ----
function nl_html(string $inner): string {
    return '<!doctype html><html lang="en-GB"><body style="margin:0;background:#f5f4ef;font-family:Verdana,Segoe UI,sans-serif;color:#1f2b33;font-size:16px;line-height:1.6">'
         . '<div style="max-width:560px;margin:0 auto;padding:24px 16px"><p style="font-size:20px;font-weight:bold;color:#2c6a66;margin:0 0 16px">ND Resources</p>'
         . '<div style="background:#fffefa;border:1px solid #d6d3c7;border-radius:12px;padding:20px 22px">' . $inner . '</div>'
         . '<p style="font-size:13px;color:#55626a;margin:16px 0 0">One Medic Ltd, trading as ND Resources. ICO registration ZB860289. <a href="' . NL_SITE . '/privacy/#newsletter" style="color:#2c6a66">Privacy notice</a></p></div></body></html>';
}
function nl_button(string $href, string $label): string {
    return '<p style="margin:20px 0"><a href="' . htmlspecialchars($href) . '" style="background:#2c6a66;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold;display:inline-block">' . htmlspecialchars($label) . '</a></p>';
}
function nl_confirm_email(string $link): array {
    $text = "Hello,\n\nPlease confirm that you want the free ND Resources newsletter. Open this link:\n\n$link\n\n"
          . "The link works for " . NL_PENDING_DAYS . " days. If you did not sign up, you can ignore this email and we will not contact you again.\n\nND Resources\n" . NL_SITE . "/";
    $html = nl_html('<p style="margin:0 0 12px">Hello,</p><p style="margin:0 0 12px">Please confirm that you want the free ND Resources newsletter.</p>'
          . nl_button($link, 'Yes, sign me up')
          . '<p style="margin:0 0 12px;font-size:14px;color:#55626a">The link works for ' . NL_PENDING_DAYS . ' days. If you did not sign up, you can ignore this email and we will not contact you again.</p>');
    return ['Please confirm your ND Resources newsletter sign-up', $text, $html];
}
function nl_welcome_email(array $sub): array {
    $fam = in_array('family', $sub['interests'], true);
    $pro = in_array('pro', $sub['interests'], true);
    $links = [];
    if ($fam) {
        $links[] = ['Guides for you and your family', NL_SITE . '/families/', 'Emotions, meltdowns, sensory needs, ADHD, sleep and getting an assessment.'];
        $links[] = ['Our free community forum', NL_SITE . '/community/', 'A private, moderated place to talk to people who get it.'];
    }
    if ($pro) {
        $links[] = ['Guides for professionals', NL_SITE . '/professionals/', 'Career guides, assessment and screening tools, and co-occurring conditions.'];
        $links[] = ['List your practice in Find a clinician', NL_SITE . '/find-a-clinician/list-your-practice/', 'Our UK directory of registered autism and ADHD clinicians.'];
    }
    if ($fam) $links[] = ['Find a clinician', NL_SITE . '/find-a-clinician/', 'Search for registered autism and ADHD clinicians near you or online.'];
    $links[] = ['Recommended books and products', NL_SITE . '/shop/', 'Books and everyday products we would suggest to a friend.'];
    $topics = implode(' and ', array_map(fn($i) => strtolower(NL_INTEREST_LABELS[$i]), $sub['interests']));
    $unsub = nl_unsub_link($sub['email']);
    $free = dl_free_links($sub['email'], $sub['interests']);
    $text = "Hello,\n\nThank you for joining the ND Resources newsletter. You chose: $topics.\n\n"
          . ($free ? "Here is your free printable, as promised:\n\n" . implode("\n\n", array_map(fn($f) => "{$f[0]}\n{$f[2]}\n{$f[1]}", $free)) . "\n\nThe link works for a year.\n\n" : '')
          . "What to expect: two emails a month, with new guides, free worksheets, books we recommend and news from our community forum and clinician directory. No spam, and we never sell or share your email address.\n\n"
          . "While you wait for the first one, here are some places to start:\n\n"
          . implode("\n\n", array_map(fn($l) => "{$l[0]}\n{$l[2]}\n{$l[1]}", $links))
          . "\n\nWe are not able to give personal medical advice by email. If you are worried about yourself or someone you care for, talk to your GP. In a crisis, call NHS 111, Samaritans on 116 123, or 999.\n\n"
          . "Warm wishes,\nND Resources\n\nTo stop getting these emails, open: $unsub\n";
    $html = nl_html('<p style="margin:0 0 12px">Hello,</p><p style="margin:0 0 12px">Thank you for joining the ND Resources newsletter. You chose: <strong>' . htmlspecialchars($topics) . '</strong>.</p>'
          . ($free ? '<p style="margin:0 0 8px"><strong>Here is your free printable, as promised:</strong></p>' . implode('', array_map(fn($f) => '<p style="margin:0 0 4px"><strong>' . htmlspecialchars($f[0]) . '</strong><br><span style="color:#55626a">' . htmlspecialchars($f[2]) . '</span></p>' . nl_button($f[1], 'Download free PDF'), $free)) . '<p style="margin:0 0 12px;font-size:14px;color:#55626a">The link works for a year.</p>' : '')
          . '<p style="margin:0 0 12px"><strong>What to expect:</strong> two emails a month, with new guides, free worksheets, books we recommend and news from our community forum and clinician directory. No spam, and we never sell or share your email address.</p>'
          . '<p style="margin:16px 0 8px">While you wait for the first one, here are some places to start:</p><ul style="padding-left:20px;margin:0 0 12px">'
          . implode('', array_map(fn($l) => '<li style="margin:0 0 10px"><a href="' . $l[1] . '" style="color:#2c6a66;font-weight:bold">' . htmlspecialchars($l[0]) . '</a><br><span style="color:#55626a">' . htmlspecialchars($l[2]) . '</span></li>', $links))
          . '</ul><p style="margin:0 0 12px;font-size:14px;color:#55626a">We are not able to give personal medical advice by email. If you are worried about yourself or someone you care for, talk to your GP. In a crisis, call NHS 111, Samaritans on 116 123, or 999.</p>'
          . '<p style="margin:0">Warm wishes,<br>ND Resources</p>'
          . '<p style="margin:16px 0 0;font-size:13px;color:#55626a"><a href="' . htmlspecialchars($unsub) . '" style="color:#55626a">Stop getting these emails</a></p>');
    return ['Welcome to the ND Resources newsletter', $text, $html];
}

// ---- Replies ----
function nl_page(string $title, string $html): void {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    echo "<!doctype html><html lang=en-GB><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content=noindex><title>" . htmlspecialchars($title) . " | ND Resources</title>"
       . "<link rel=icon href='/favicon.svg' type='image/svg+xml'><style>"
       . "@font-face{font-family:'Atkinson Hyperlegible';font-weight:400;font-display:swap;src:url(/fonts/atkinson-hyperlegible-400.woff2) format('woff2')}"
       . "@font-face{font-family:'Lexend';font-weight:400 600;font-display:swap;src:url(/fonts/lexend.woff2) format('woff2')}"
       . ":root{--bg:#f5f4ef;--surface:#fffefa;--ink:#1f2b33;--muted:#55626a;--line:#d6d3c7;--accent:#2c6a66;--accent-ink:#fff}"
       . "@media (prefers-color-scheme:dark){:root{--bg:#171c1f;--surface:#1f262a;--ink:#e9ece8;--muted:#a7b2b5;--line:#33403f;--accent:#7cc2bc;--accent-ink:#0f1a19}}"
       . "*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:var(--bg);color:var(--ink);font:1.0625rem/1.6 'Atkinson Hyperlegible',Verdana,sans-serif;padding:16px}"
       . ".card{max-width:34rem;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:clamp(1.25rem,4vw,2rem)}h1{font:600 1.6rem/1.25 'Lexend',system-ui,sans-serif;margin:0 0 .75rem}p{margin:0 0 1rem}a{color:var(--accent)}"
       . ".btn{display:inline-block;font:600 1rem 'Lexend',system-ui,sans-serif;padding:.75rem 1.3rem;border-radius:10px;background:var(--accent);color:var(--accent-ink);text-decoration:none}.muted{color:var(--muted);font-size:.95rem}"
       . "</style></head><body><main class=card>$html</main></body></html>";
    exit;
}
function nl_finish(bool $ok, string $message, int $code = 200): void {
    global $wantsJson;
    http_response_code($code);
    header('Cache-Control: no-store');
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $message]);
        exit;
    }
    nl_page($ok ? 'Nearly done' : 'Sign-up', '<h1>' . ($ok ? 'Nearly done' : 'Sorry') . '</h1><p>' . htmlspecialchars($message) . "</p><p><a class=btn href='/'>Back to ND Resources</a></p>");
}

// Old pending sign-ups are removed after a week
foreach (glob(nl_store('pending') . '/*.{json,txt}', GLOB_BRACE) ?: [] as $f) if (filemtime($f) < time() - NL_PENDING_DAYS * 86400) @unlink($f);

// ---- GET: sync, confirm, unsubscribe ----
if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    if (isset($_GET['sync'])) {
        header('Content-Type: text/plain; charset=utf-8');
        header('Cache-Control: no-store');
        if (nl_api_key() === '') { echo "Brevo key not set yet\n"; exit; }
        // One light call every day (the deploy runs this daily), so Brevo never retires the key for 90 days unused
        [$alive] = nl_brevo('GET', '/contacts/lists?limit=1&offset=0');
        echo $alive === 200 ? "Brevo key works\n" : "Brevo key problem (HTTP $alive), see newsletter/brevo-errors.log\n";
        $done = 0; $left = 0;
        foreach (glob(nl_store('subscribers') . '/*.json') ?: [] as $f) {
            $s = nl_read($f);
            if (!$s || !empty($s['inBrevo'])) continue;
            if (nl_push($s)) { $s['inBrevo'] = date('c'); nl_write($f, $s); $done++; } else $left++;
        }
        echo "Sent to Brevo: $done. Still waiting: $left\n";
        exit;
    }
    if (isset($_GET['confirm'])) {
        $t = (string)$_GET['confirm'];
        if (!preg_match('/^[0-9a-f]{40}$/', $t)) nl_page('Link not valid', '<h1>Sorry, this link is not valid</h1><p>Please sign up again from any page on our website.</p><p><a class=btn href="/newsletter/">Sign up</a></p>');
        $pf = nl_store('pending') . '/' . hash('sha256', $t) . '.json';
        $p = nl_read($pf);
        if (!$p) nl_page('Link expired', '<h1>This link has expired or was already used</h1><p>If you already confirmed, you are signed up and there is nothing else to do. Otherwise, please sign up again.</p><p><a class=btn href="/newsletter/">Sign up again</a></p>');
        $sf = nl_store('subscribers') . '/' . nl_key($p['email']) . '.json';
        $old = nl_read($sf);
        $sub = [
            'email' => $p['email'], 'interests' => $p['interests'], 'source' => $p['source'],
            'signedUp' => $old['signedUp'] ?? $p['created'], 'confirmed' => date('c'),
            'consent' => 'Double opt-in: form on ' . $p['source'] . ' at ' . $p['created'] . ', confirmed by email link at ' . date('c'),
            'inBrevo' => false,
        ];
        if (nl_push($sub)) $sub['inBrevo'] = date('c');
        nl_write($sf, $sub);
        @unlink($pf);
        if (!$old) { [$subj, $text, $html] = nl_welcome_email($sub); nl_mail($sub['email'], $subj, $text, $html); }
        $free = dl_free_links($sub['email'], $sub['interests']);
        nl_page('You are signed up', '<h1>Thank you, you are signed up</h1><p>' . ($old ? 'We have updated your choices.' : 'We have sent you a short welcome email.') . ' You will get two emails a month. You can leave at any time with the link at the bottom of every email.</p>'
            . ($free ? '<h2 style="font-size:1.2rem;margin:1.25rem 0 .5rem">Your free printable' . (count($free) > 1 ? 's' : '') . '</h2>' . implode('', array_map(fn($f) => '<p><strong>' . htmlspecialchars($f[0]) . '</strong><br><span class=muted>' . htmlspecialchars($f[2]) . '</span><br><a class=btn style="margin-top:.5rem" href="' . htmlspecialchars($f[1]) . '">Download free PDF</a></p>', $free)) . '<p class=muted>The download link is in your welcome email too.</p>' : '')
            . '<p><a class=btn href="/">Back to ND Resources</a></p><p class=muted>Read how we look after your email address in our <a href="/privacy/#newsletter">privacy notice</a>.</p>');
    }
    if (isset($_GET['unsub'])) {
        // Ask first: some email security scanners open every link in an email, and must not unsubscribe anyone
        $email = (string)$_GET['unsub'];
        $t = (string)($_GET['t'] ?? '');
        if (!hash_equals(substr(hash_hmac('sha256', 'unsub|' . strtolower($email), nl_secret()), 0, 32), $t)) nl_page('Link not valid', '<h1>Sorry, this link is not valid</h1><p>Use the link at the bottom of any newsletter email, or email <a href="mailto:hello@neurodivergentresources.co.uk">hello@neurodivergentresources.co.uk</a> and we will remove you.</p>');
        nl_page('Leave the newsletter', '<h1>Leave the newsletter?</h1><p>We will stop sending newsletter emails to <strong>' . htmlspecialchars($email) . '</strong> and delete your sign-up details.</p>'
            . '<form method=post action="/subscribe.php"><input type=hidden name=unsub value="' . htmlspecialchars($email) . '"><input type=hidden name=t value="' . htmlspecialchars($t) . '"><button class=btn type=submit style="border:0;cursor:pointer">Yes, unsubscribe me</button></form>'
            . '<p class=muted style="margin-top:1rem">Changed your mind? <a href="/">Go back to ND Resources</a>.</p>');
    }
    header('Location: /newsletter/', true, 302);
    exit;
}

// ---- POST: unsubscribe (from the button above) ----
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['unsub'])) {
    {
        $email = (string)$_POST['unsub'];
        $ok = hash_equals(substr(hash_hmac('sha256', 'unsub|' . strtolower($email), nl_secret()), 0, 32), (string)($_POST['t'] ?? ''));
        if (!$ok) nl_page('Link not valid', '<h1>Sorry, this link is not valid</h1><p>Use the link at the bottom of any newsletter email, or email <a href="mailto:hello@neurodivergentresources.co.uk">hello@neurodivergentresources.co.uk</a> and we will remove you.</p>');
        $lists = nl_api_key() !== '' ? nl_list_ids() : null;
        if ($lists) nl_brevo('PUT', '/contacts/' . rawurlencode($email), ['unlinkListIds' => array_values($lists)]);
        @unlink(nl_store('subscribers') . '/' . nl_key($email) . '.json');
        nl_page('You have left the newsletter', '<h1>You have left the newsletter</h1><p>We will not send you any more newsletter emails, and we have deleted your sign-up details.</p><p class=muted>Changed your mind? You can <a href="/newsletter/">sign up again</a> at any time.</p>');
    }
}

// ---- POST: new sign-up ----
if ($_SERVER['REQUEST_METHOD'] !== 'POST') nl_finish(false, 'Please use the sign-up form.', 405);
$nearly = 'Nearly done! Check your inbox for an email from ND Resources and click the link to confirm. If it has not arrived in a few minutes, look in your spam or junk folder.';
// Bots fill in the hidden "website_url" field; people never see it
if (trim((string)($_POST['website_url'] ?? '')) !== '') nl_finish(true, $nearly);

$email = trim(str_replace("\0", '', (string)($_POST['email'] ?? '')));
if (mb_strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL)) nl_finish(false, 'Please check your email address and try again.', 422);
$interests = array_values(array_intersect(array_keys(NL_LISTS), array_map('strval', (array)($_POST['interests'] ?? []))));
if (!$interests) nl_finish(false, 'Please choose at least one topic.', 422);
$source = (string)($_POST['source'] ?? '');
if (!preg_match('~^/[a-z0-9/_-]{0,120}$~i', $source)) $source = '/';

// Up to 5 sign-ups an hour from one connection, and one confirmation email per address every 10 minutes
$ipFile = nl_store('pending') . '/ip-' . substr(hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '', nl_secret()), 0, 16) . '.log';
$recent = array_filter(is_file($ipFile) ? file($ipFile, FILE_IGNORE_NEW_LINES) : [], fn($x) => (int)$x > time() - 3600);
if (count($recent) >= 5) nl_finish(false, 'Too many sign-ups from this connection. Please try again in an hour.', 429);
$recent[] = (string)time();
@file_put_contents($ipFile, implode("\n", $recent));
foreach (glob(nl_store('pending') . '/ip-*.log') ?: [] as $f) if (filemtime($f) < time() - 3600) @unlink($f);

$byEmail = nl_store('pending') . '/email-' . nl_key($email) . '.txt';
if (is_file($byEmail) && filemtime($byEmail) > time() - 600) nl_finish(true, $nearly);

$token = bin2hex(random_bytes(20));
nl_write(nl_store('pending') . '/' . hash('sha256', $token) . '.json', ['email' => $email, 'interests' => $interests, 'source' => $source, 'created' => date('c')]);
@touch($byEmail);
[$subj, $text, $html] = nl_confirm_email(NL_SITE . '/subscribe.php?confirm=' . $token);
if (!nl_mail($email, $subj, $text, $html)) nl_finish(false, 'Sorry, we could not send the confirmation email just now. Please try again later.', 500);
nl_finish(true, $nearly);
