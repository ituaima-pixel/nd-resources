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
    'OWNER-V3Y3VAPZ' => ['label' => 'Featured free with no end date (owner listing)', 'tier' => 'Featured', 'months' => 0, 'once' => true],
    'FEATURED-ZJ6H85' => ['label' => '3 months of Featured free (one-time sign-up offer)', 'tier' => 'Featured', 'months' => 3, 'once' => true],
];

// Stripe payment links per plan, once set up (left empty, the approval email says the link follows separately)
const DIR_PAY_LINKS = ['Standard' => '', 'Featured' => '', 'Clinic' => ''];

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
function dir_page(string $title, string $html): void {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    echo "<!doctype html><html lang=en-GB><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content=noindex><title>" . htmlspecialchars($title) . " | ND Resources</title>"
       . "<style>body{font-family:Verdana,sans-serif;max-width:44rem;margin:2rem auto;padding:0 16px;line-height:1.6;color:#1f2b33;background:#f5f4ef}h1{font-size:1.5rem}table{border-collapse:collapse;width:100%;background:#fff}td,th{border:1px solid #d6d3c7;padding:.4rem .6rem;text-align:left;vertical-align:top}th{width:35%}button,.btn{font:inherit;padding:.7rem 1.2rem;border-radius:8px;border:0;background:#2c6a66;color:#fff;cursor:pointer;text-decoration:none;display:inline-block}.quiet{background:#fff;color:#1f2b33;border:1px solid #d6d3c7}textarea{width:100%;font:inherit;box-sizing:border-box}.note{background:#fbf1d9;padding:.8rem 1rem;border-radius:8px}form{margin:1rem 0}</style>"
       . "<body>$html</body></html>";
    exit;
}
