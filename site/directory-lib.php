<?php
// Shared settings and helpers for the Find a clinician scripts (apply.php, approve.php, notify.php).
// Applications, approvals and reminder records are kept one folder above public_html, so the public can't read them.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === basename(__FILE__)) { http_response_code(404); exit; }

const DIR_TO = 'hello@neurodivergentresources.co.uk';
const DIR_FROM = 'ND Resources <noreply@neurodivergentresources.co.uk>';
const DIR_SITE = 'https://www.neurodivergentresources.co.uk';

// Discount codes, checked on the server only.
// months: how long the free plan lasts from approval (0 = no end). once: one use per clinician.
const DIR_CODES = [
    'OWNER-V3Y3VAPZ' => ['label' => 'Featured free with no end date (owner listing)', 'tier' => 'Featured', 'months' => 0, 'once' => true, 'owner' => true],
    'FREE-CXMZ8442' => ['label' => 'Featured free with no end date', 'tier' => 'Featured', 'months' => 0, 'once' => true],
    'FEATURED-ZJ6H85' => ['label' => '3 months of Featured free (one-time sign-up offer)', 'tier' => 'Featured', 'months' => 3, 'once' => true],
];

// Stripe payment links per plan and billing period (left empty, emails say the link follows separately).
// Each link gets ?client_reference_id=<listing id> added, so the Stripe webhook knows which listing was paid for.
const DIR_PAY_LINKS = [
    'Standard' => ['Monthly' => 'https://buy.stripe.com/fZufZi3vF3yBdfC3Fw57W00', 'Yearly' => 'https://buy.stripe.com/8x23cw0jtd9bdfCdg657W01'],
    'Featured' => ['Monthly' => 'https://buy.stripe.com/00w14oc2bb130sQcc257W02', 'Yearly' => 'https://buy.stripe.com/dRmaEY6HRb137Vi2Bs57W03'],
    'Clinic' => ['Monthly' => 'https://buy.stripe.com/aFa8wQgird9bb7u3Fw57W04', 'Yearly' => 'https://buy.stripe.com/cNiaEY8PZ9WZdfC8ZQ57W05'],
];
// Stripe customer portal login link (Settings > Billing > Customer portal), for changing card, plan or cancelling
const DIR_PORTAL_LINK = 'https://billing.stripe.com/p/login/fZufZi3vF3yBdfC3Fw57W00';
// What each plan costs in pence, monthly and yearly: the webhook reads the plan from the amount paid
const DIR_PRICES = ['Standard' => [1500, 16200], 'Featured' => [3500, 37800], 'Clinic' => [6000, 64800]];

// Where to check each register (opens the register's own search page)
const DIR_REGISTERS = [
    'GMC' => 'https://www.gmc-uk.org/registration-and-licensing/the-medical-register',
    'NMC' => 'https://www.nmc.org.uk/registration/search-the-register/',
    'GPhC' => 'https://www.pharmacyregulation.org/registers',
    'HCPC' => 'https://www.hcpc-uk.org/check-the-register/',
    'Social Work England' => 'https://www.socialworkengland.org.uk/',
    'BACP' => 'https://www.bacp.co.uk/search/Register',
    'UKCP' => 'https://www.psychotherapy.org.uk/find-a-therapist/',
    'NCPS' => 'https://ncps.com/',
    'BPC' => 'https://www.bpc.org.uk/',
    'BABCP' => 'https://www.cbtregisteruk.com/',
    'CQC (clinic)' => 'https://www.cqc.org.uk/search/services',
];

function dir_store(): string {
    $d = dirname(__DIR__) . '/directory-applications';
    if (!is_dir($d)) @mkdir($d, 0700, true);
    return $d;
}
function dir_secret(): string {
    $f = dir_store() . '/.secret';
    if (!is_file($f)) @file_put_contents($f, bin2hex(random_bytes(32)));
    return (string)@file_get_contents($f);
}
function dir_token(string $id): string { return substr(hash_hmac('sha256', $id, dir_secret()), 0, 32); }
function dir_valid_id(string $id): bool { return (bool)preg_match('/^\d{8}-\d{6}-[0-9a-f]{6}$/', $id); }
function dir_load(string $id): ?array {
    if (!dir_valid_id($id)) return null;
    $f = dir_store() . "/$id.json";
    return is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
}
function dir_save(string $id, array $app): void { @file_put_contents(dir_store() . "/$id.json", json_encode($app, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)); }
function dir_register_url(string $register): string {
    return DIR_REGISTERS[$register] ?? ('https://www.google.com/search?q=' . rawurlencode($register . ' register check'));
}
function dir_add_months(string $ymd, int $months): string {
    $d = new DateTimeImmutable($ymd, new DateTimeZone('Europe/London'));
    return $d->modify("+$months months")->format('Y-m-d');
}
function dir_nice_date(string $ymd): string { return (new DateTimeImmutable($ymd))->format('j F Y'); }

// Plain-text email, UTF-8. Attachments: [['name','type','body'], ...]
function dir_mail(string $to, string $subject, string $text, string $replyTo = DIR_TO, array $files = []): bool {
    $subject = '=?UTF-8?B?' . base64_encode($subject) . '?=';
    $replyTo = preg_replace('/[\r\n]+/', '', $replyTo);
    if (!$files) {
        $headers = "From: " . DIR_FROM . "\r\nReply-To: $replyTo\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
        return @mail($to, $subject, chunk_split(base64_encode($text)), $headers);
    }
    $b = 'nd' . bin2hex(random_bytes(12));
    $headers = "From: " . DIR_FROM . "\r\nReply-To: $replyTo\r\nMIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$b\"";
    $body = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($text));
    foreach ($files as $f) {
        $body .= "--$b\r\nContent-Type: {$f['type']}; name=\"{$f['name']}\"\r\nContent-Disposition: attachment; filename=\"{$f['name']}\"\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($f['body']));
    }
    return @mail($to, $subject, $body . "--$b--\r\n", $headers);
}
function dir_page(string $title, string $html, string $section = 'directory'): void {
    $navHtml = $section === 'members' ? "<a href='/members/'>Members</a>" : "<a href='/find-a-clinician/'>Find a clinician</a>";
    $footHtml = $section === 'members' ? "<a href='/members/'>Members</a><a href='/members/terms/'>Membership terms</a>" : "<a href='/find-a-clinician/'>Find a clinician</a><a href='/find-a-clinician/terms/'>Directory terms</a>";
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    $mark = '<svg viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="var(--accent)"/><path d="M7 17c3-6 11-6 14 0" stroke="var(--accent-ink)" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="14" cy="10" r="2.2" fill="var(--accent-ink)"/></svg>';
    echo "<!doctype html><html lang=en-GB><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content=noindex><title>" . htmlspecialchars($title) . " | ND Resources</title>"
       . "<link rel=icon href='/favicon.svg' type='image/svg+xml'><style>"
       . "@font-face{font-family:'Atkinson Hyperlegible';font-weight:400;font-display:swap;src:url(/fonts/atkinson-hyperlegible-400.woff2) format('woff2')}"
       . "@font-face{font-family:'Atkinson Hyperlegible';font-weight:700;font-display:swap;src:url(/fonts/atkinson-hyperlegible-700.woff2) format('woff2')}"
       . "@font-face{font-family:'Lexend';font-weight:400 600;font-display:swap;src:url(/fonts/lexend.woff2) format('woff2')}"
       . ":root{--bg:#f5f4ef;--surface:#fffefa;--sunk:#eae8df;--ink:#1f2b33;--muted:#55626a;--line:#d6d3c7;--accent:#2c6a66;--accent-ink:#fff;--notice:#fbf1d9;--ok:#dcebe9;--display:'Lexend','Segoe UI',system-ui,sans-serif;--body:'Atkinson Hyperlegible',Verdana,'Segoe UI',system-ui,sans-serif}"
       . "@media (prefers-color-scheme:dark){:root{--bg:#171c1f;--surface:#1f262a;--sunk:#12171a;--ink:#e9ece8;--muted:#a7b2b5;--line:#33403f;--accent:#7cc2bc;--accent-ink:#0f1a19;--notice:#2f2a1c;--ok:#1d3533}}"
       . "*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:var(--bg);color:var(--ink);font:1.0625rem/1.6 var(--body)}a{color:var(--accent);text-underline-offset:.15em}"
       . ".top{background:var(--surface);border-bottom:1px solid var(--line)}.top .in,.main,.foot .in{max-width:46rem;margin:0 auto;padding:0 16px}"
       . ".top .in{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:4rem}.brand{display:flex;align-items:center;gap:.6rem;font:600 1.15rem var(--display);color:var(--ink);text-decoration:none}.top nav a{font-family:var(--display);font-size:.95rem}"
       . ".main{padding-top:2rem;padding-bottom:3rem;width:100%;flex:1}h1,h2{font-family:var(--display);font-weight:600;line-height:1.25}h1{font-size:1.8rem;margin:0 0 1rem}h2{font-size:1.3rem;margin:2.2rem 0 .4rem}"
       . "p{margin:0 0 1rem}small,.muted{color:var(--muted);font-size:.92rem}"
       . "table{border-collapse:collapse;width:100%;background:var(--surface);margin:0 0 1rem;border-radius:10px;overflow:hidden}td,th{border:1px solid var(--line);padding:.55rem .8rem;text-align:left;vertical-align:top}th{width:35%;font-weight:700}"
       . "button,.btn{font:600 1rem var(--display);padding:.75rem 1.3rem;border-radius:10px;border:1px solid var(--accent);background:var(--accent);color:var(--accent-ink);cursor:pointer;text-decoration:none;display:inline-block;line-height:1.2}.quiet{background:var(--surface);color:var(--ink);border-color:var(--line)}"
       . ".note,.ok{padding:.85rem 1rem;border-radius:10px;margin:0 0 1rem}.note{background:var(--notice)}.ok{background:var(--ok)}"
       . ".row{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;margin:0 0 1rem}.row p{margin:0}"
       . "form{margin:1rem 0}label.f{display:block;margin:0 0 1.2rem}label.f>span{display:block;font-weight:700;margin-bottom:.3rem}label.f small{display:block;margin-top:.3rem}"
       . "input[type=text],input[type=email],input[type=url],input[type=tel],textarea{width:100%;font:inherit;color:var(--ink);padding:.6rem .75rem;border:1px solid var(--line);border-radius:8px;background:var(--surface)}input[type=file]{display:block;font:inherit;max-width:100%}"
       . "input:focus-visible,textarea:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid var(--accent);outline-offset:2px}"
       . "fieldset{border:1px solid var(--line);border-radius:10px;margin:0 0 1.2rem;padding:.8rem 1rem 1rem;background:var(--surface);display:grid;grid-template-columns:repeat(auto-fill,minmax(12.5rem,1fr));gap:.45rem 1rem}fieldset legend{font-weight:700;padding:0 .3rem}"
       . "label.c{display:flex;align-items:flex-start;gap:.5rem;line-height:1.35}label.c input{margin:.15rem 0 0;flex:none;width:1.1rem;height:1.1rem;accent-color:var(--accent)}"
       . ".photo{display:flex;align-items:center;gap:1rem;margin:.3rem 0 .6rem}.photo img{border-radius:50%;object-fit:cover}"
       . ".foot{border-top:1px solid var(--line);background:var(--surface);padding:1.4rem 0}.foot .in{display:flex;flex-wrap:wrap;gap:.4rem 1.2rem;font-size:.92rem;color:var(--muted)}"
       . "</style></head><body><header class=top><div class=in><a class=brand href='/'>$mark<span>ND Resources</span></a><nav aria-label='Section'>$navHtml</nav></div></header>"
       . "<main class=main id=content>$html</main>"
       . "<footer class=foot><div class=in><span>&copy; " . date('Y') . " One Medic Ltd. All rights reserved.</span><a href='https://imaelinakreismane.org/'>A One Medic Ltd company</a>$footHtml<a href='/privacy/'>Privacy</a><a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a></div></footer></body></html>";
    exit;
}

// ---- Live listings, kept on the server and published to directory-listings.json ----
// Private record per listing: store/listings/<id>.json = { id, app, email, status (live|hidden), created, updated, listing: {...public fields} }

function dir_taxonomy(): array {
    static $t = null;
    if ($t === null) $t = json_decode((string)@file_get_contents(__DIR__ . '/directory-taxonomy.json'), true) ?: [];
    return $t;
}
// label -> id for one list (the form sends labels)
function dir_ids(string $kind, string $labels): array {
    $map = [];
    foreach (dir_taxonomy()[$kind] ?? [] as $o) $map[mb_strtolower($o[1])] = $o[0];
    $out = [];
    foreach (array_filter(array_map('trim', explode(',', $labels))) as $l) {
        $k = mb_strtolower($l);
        if (isset($map[$k])) $out[] = $map[$k];
        else foreach (dir_taxonomy()[$kind] ?? [] as $o) if ($o[0] === $l) $out[] = $l;
    }
    return array_values(array_unique($out));
}
function dir_listings_dir(): string { $d = dir_store() . '/listings'; if (!is_dir($d)) @mkdir($d, 0700, true); return $d; }
function dir_listing_load(string $id): ?array {
    if (!preg_match('/^[a-z0-9-]{3,80}$/', $id)) return null;
    $f = dir_listings_dir() . "/$id.json";
    return is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
}
function dir_listing_save(array $rec): void {
    $rec['updated'] = gmdate('c');
    @file_put_contents(dir_listings_dir() . "/{$rec['id']}.json", json_encode($rec, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
}
function dir_listings_all(): array {
    $out = [];
    foreach (glob(dir_listings_dir() . '/*.json') ?: [] as $f) { $r = json_decode((string)file_get_contents($f), true); if ($r) $out[] = $r; }
    return $out;
}
function dir_listings_by_email(string $email): array {
    return array_values(array_filter(dir_listings_all(), fn($r) => strtolower($r['email'] ?? '') === strtolower(trim($email))));
}
// Rewrite the public file the website reads (only live listings, only public fields)
function dir_publish(): bool {
    $pub = [];
    foreach (dir_listings_all() as $r) if (($r['status'] ?? '') === 'live') $pub[] = $r['listing'];
    usort($pub, fn($a, $b) => strcmp($a['name'], $b['name']));
    $tmp = __DIR__ . '/directory-listings.json.tmp';
    if (@file_put_contents($tmp, json_encode(['updated' => gmdate('c'), 'listings' => $pub], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)) === false) return false;
    return @rename($tmp, __DIR__ . '/directory-listings.json');
}
function dir_slug(string $name): string {
    $s = strtolower(trim(preg_replace('/[^a-z0-9]+/i', '-', iconv('UTF-8', 'ASCII//TRANSLIT//IGNORE', $name) ?: $name), '-'));
    return substr($s ?: 'clinician', 0, 60) . '-' . bin2hex(random_bytes(2));
}
function dir_clean(string $s, int $max): string { return mb_substr(trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/u', '', $s)), 0, $max); }
function dir_url(string $u): string { $u = trim($u); if ($u === '') return ''; if (!preg_match('~^https?://~i', $u)) $u = 'https://' . $u; return filter_var($u, FILTER_VALIDATE_URL) ? $u : ''; }

// The editable public fields, from a form ($in uses the same field names as the application form; lists are comma-separated labels)
function dir_listing_fields(array $in): array {
    $towns = array_slice(array_values(array_filter(array_map(fn($t) => dir_clean($t, 40), explode(',', $in['towns'] ?? '')))), 0, 3);
    $regions = dir_ids('where', $in['regions'] ?? '');
    $regions = array_values(array_diff($regions, ['online']));
    $locations = [];
    foreach ($towns as $i => $t) $locations[] = ['town' => $t, 'region' => $regions[$i] ?? ($regions[0] ?? '')];
    foreach (array_slice($regions, count($towns)) as $r) $locations[] = ['town' => dir_label('where', $r), 'region' => $r];
    $fees = preg_replace('/[^0-9.]/', '', explode(' ', trim($in['fees'] ?? ''))[0] ?? '');
    $email = trim($in['public_email'] ?? '');
    return [
        'title' => dir_clean($in['title'] ?? '', 80),
        'bio' => dir_clean($in['bio'] ?? '', 1500),
        'conditions' => dir_ids('condition', $in['conditions'] ?? ''),
        'services' => dir_ids('service', $in['services'] ?? ''),
        'ages' => dir_ids('age', $in['ages'] ?? ''),
        'online' => !empty($in['online']),
        'locations' => $locations,
        'feesFrom' => $fees !== '' ? (float)$fees : null,
        'feesNote' => dir_clean(trim(preg_replace('/^[£\s0-9.,]+/u', '', $in['fees'] ?? ''), " -–(),"), 80),
        'waiting' => dir_clean($in['waiting'] ?? '', 60),
        'funding' => dir_ids('funding', $in['funding'] ?? ''),
        'languages' => array_values(array_filter(array_map(fn($l) => dir_clean($l, 30), explode(',', 'English,' . ($in['languages'] ?? ''))))),
        'website' => dir_url($in['website'] ?? ''),
        'email' => filter_var($email, FILTER_VALIDATE_EMAIL) ? $email : '',
        'phone' => dir_clean(preg_replace('/[^0-9+ ()-]/', '', $in['phone'] ?? ''), 25),
    ];
}
function dir_label(string $kind, string $id): string { foreach (dir_taxonomy()[$kind] ?? [] as $o) if ($o[0] === $id) return $o[1]; return $id; }
// Labels for a list of ids, comma-separated (to fill edit forms)
function dir_labels(string $kind, array $ids): string { return implode(', ', array_map(fn($i) => dir_label($kind, $i), $ids)); }

// Save a photo (an upload's tmp file, or a stored application file) as a 400x400 JPEG in public_html/directory-photos/<id>.jpg; returns its URL or ''
function dir_save_photo(string $id, string $path): string {
    if ($path === '' || !is_file($path) || filesize($path) > 5 * 1024 * 1024) return '';
    $type = (new finfo(FILEINFO_MIME_TYPE))->file($path) ?: '';
    $img = $type === 'image/jpeg' ? @imagecreatefromjpeg($path) : ($type === 'image/png' ? @imagecreatefrompng($path) : ($type === 'image/webp' && function_exists('imagecreatefromwebp') ? @imagecreatefromwebp($path) : false));
    if (!$img) return '';
    $w = imagesx($img); $h = imagesy($img); $side = min($w, $h);
    $out = imagecreatetruecolor(400, 400);
    imagefill($out, 0, 0, imagecolorallocate($out, 255, 255, 255));
    imagecopyresampled($out, $img, 0, 0, (int)(($w - $side) / 2), (int)(($h - $side) / 2), 400, 400, $side, $side);
    $dir = __DIR__ . '/directory-photos';
    if (!is_dir($dir)) @mkdir($dir, 0755, true);
    if (!@imagejpeg($out, "$dir/$id.jpg", 85)) return '';
    return '/directory-photos/' . $id . '.jpg?v=' . time();
}

// ---- Payments (Stripe payment links + webhook) ----
function dir_billing(string $b): string { return stripos($b, 'year') !== false ? 'Yearly' : 'Monthly'; }
function dir_pay_link(string $plan, string $billing, string $listingId, string $email): string {
    $u = DIR_PAY_LINKS[$plan][dir_billing($billing)] ?? '';
    if ($u === '') return '';
    return $u . (strpos($u, '?') === false ? '?' : '&') . 'client_reference_id=' . rawurlencode($listingId) . '&prefilled_email=' . rawurlencode($email);
}
// Both payment links for a plan, as email text
function dir_pay_text(string $plan, string $billing, string $listingId, string $email): string {
    $first = dir_pay_link($plan, $billing, $listingId, $email);
    if ($first === '') return '';
    $other = dir_billing($billing) === 'Yearly' ? 'Monthly' : 'Yearly';
    $alt = dir_pay_link($plan, $other, $listingId, $email);
    return dir_billing($billing) . ": $first" . ($alt ? "\n$other: $alt" : '');
}
function dir_plan_from_amount(int $pence): ?array {
    foreach (DIR_PRICES as $plan => [$m, $y]) { if ($pence === $m) return [$plan, 'Monthly']; if ($pence === $y) return [$plan, 'Yearly']; }
    return null;
}
function dir_stripe_secret(): string { return trim((string)@file_get_contents(dir_store() . '/stripe-webhook-secret')); }

// ---- Clinician log-in (email link, no passwords) ----
function dir_logins_dir(): string { $d = dir_store() . '/logins'; if (!is_dir($d)) @mkdir($d, 0700, true); return $d; }
// Make a one-time log-in link valid for 30 minutes
function dir_login_link(string $email): string {
    $t = bin2hex(random_bytes(24));
    @file_put_contents(dir_logins_dir() . '/' . hash('sha256', $t) . '.json', json_encode(['email' => strtolower(trim($email)), 'exp' => time() + 1800]));
    foreach (glob(dir_logins_dir() . '/*.json') ?: [] as $f) if (filemtime($f) < time() - 86400) @unlink($f);
    return DIR_SITE . '/account.php?login=' . $t;
}
// Use a log-in token once; returns the email or null
function dir_login_use(string $t): ?string {
    if (!preg_match('/^[0-9a-f]{48}$/', $t)) return null;
    $f = dir_logins_dir() . '/' . hash('sha256', $t) . '.json';
    if (!is_file($f)) return null;
    $d = json_decode((string)file_get_contents($f), true);
    @unlink($f);
    return ($d && $d['exp'] >= time()) ? $d['email'] : null;
}
