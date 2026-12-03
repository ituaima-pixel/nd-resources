<?php
// Shared helpers for ND Resources' own printable packs (download.php, stripe-webhook.php, subscribe.php).
// The PDFs and order records live one folder above public_html in nd-downloads/, so the public can't
// reach them directly. Links we send are signed with a secret kept in the same folder.
//   nd-downloads/files/<file>.pdf     uploaded by the deploy from private/downloads/
//   nd-downloads/orders/<key>.json    one per paid order, written by the Stripe webhook
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === basename(__FILE__)) { http_response_code(404); exit; }

const DL_SITE = 'https://www.neurodivergentresources.co.uk';
const DL_FROM_EMAIL = 'hello@neurodivergentresources.co.uk';
const DL_FROM_NAME = 'ND Resources';
const DL_MAX_DOWNLOADS = 25;      // per file, per order (enough for new devices; stops a link being passed round widely)
const DL_FREE_DAYS = 365;         // newsletter freebie links work for a year

function dl_store(string $sub = ''): string {
    $d = dirname(__DIR__) . '/nd-downloads' . ($sub !== '' ? "/$sub" : '');
    if (!is_dir($d)) @mkdir($d, 0700, true);
    return $d;
}
function dl_secret(): string {
    $f = dl_store() . '/.secret';
    if (!is_file($f)) @file_put_contents($f, bin2hex(random_bytes(32)), LOCK_EX);
    return (string)@file_get_contents($f);
}
function dl_sig(string $what): string { return substr(hash_hmac('sha256', $what, dl_secret()), 0, 32); }
function dl_read(string $file): ?array { return is_file($file) ? (json_decode((string)file_get_contents($file), true) ?: null) : null; }
function dl_write(string $file, array $data): void { @file_put_contents($file, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX); }

// packs.json sits next to this file in public_html (it is public: titles, prices and payment links only)
function dl_catalogue(): array {
    static $c = null;
    if ($c === null) $c = json_decode((string)@file_get_contents(__DIR__ . '/packs.json'), true) ?: ['packs' => [], 'freebies' => []];
    return $c;
}
function dl_pack(string $id): ?array { foreach (dl_catalogue()['packs'] as $p) if ($p['id'] === $id) return $p; return null; }
function dl_freebie(string $id): ?array { foreach (dl_catalogue()['freebies'] as $p) if ($p['id'] === $id) return $p; return null; }
// The single packs a purchase includes (a bundle lists its packs)
function dl_pack_files(array $pack): array {
    $ids = $pack['bundle'] ?? [$pack['id']];
    $out = [];
    foreach ($ids as $id) { $p = dl_pack($id); if ($p && !empty($p['file'])) $out[] = $p; }
    return $out;
}
function dl_money(int $pence): string { return '£' . number_format($pence / 100, 2); }

// Orders are filed under a hash of the Stripe checkout session id, so the thank-you page (which Stripe
// sends the session id to) can find the order, and nobody can guess another order's address.
function dl_order_key(string $session): string { return substr(hash('sha256', 'order|' . $session), 0, 32); }
function dl_order_link(string $key): string { return DL_SITE . '/download.php?order=' . $key . '&t=' . dl_sig('order|' . $key); }
function dl_free_link(string $id, string $email): string {
    $exp = time() + DL_FREE_DAYS * 86400;
    $e = substr(hash('sha256', strtolower($email)), 0, 16);
    return DL_SITE . '/download.php?free=' . rawurlencode($id) . '&e=' . $e . '&x=' . $exp . '&t=' . dl_sig("free|$id|$e|$exp");
}
// Freebie links for a newsletter subscriber's chosen topics: [[title, link, blurb], ...]
function dl_free_links(string $email, array $interests): array {
    $out = [];
    foreach (dl_catalogue()['freebies'] as $f) if (in_array($f['interest'], $interests, true)) $out[] = [$f['title'], dl_free_link($f['id'], $email), $f['blurb']];
    return $out;
}

// Email through Brevo (better delivery) when the newsletter key is on the server, otherwise the server's own mail
function dl_mail(string $to, string $subject, string $text, string $html = ''): bool {
    $key = trim((string)@file_get_contents(dirname(__DIR__) . '/newsletter/brevo-api-key'));
    if ($key !== '' && $html !== '' && function_exists('curl_init')) {
        $ch = curl_init('https://api.brevo.com/v3/smtp/email');
        curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15,
            CURLOPT_HTTPHEADER => ['api-key: ' . $key, 'accept: application/json', 'content-type: application/json'],
            CURLOPT_POSTFIELDS => json_encode(['sender' => ['name' => DL_FROM_NAME, 'email' => DL_FROM_EMAIL], 'to' => [['email' => $to]],
                'subject' => $subject, 'htmlContent' => $html, 'textContent' => $text, 'tags' => ['printables']])]);
        curl_exec($ch);
        $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        if ($code >= 200 && $code < 300) return true;
    }
    $headers = 'From: ' . DL_FROM_NAME . ' <' . DL_FROM_EMAIL . ">\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', chunk_split(base64_encode($text)), $headers);
}
function dl_email_html(string $inner): string {
    return '<!doctype html><html lang="en-GB"><body style="margin:0;background:#f5f4ef;font-family:Verdana,Segoe UI,sans-serif;color:#1f2b33;font-size:16px;line-height:1.6">'
         . '<div style="max-width:560px;margin:0 auto;padding:24px 16px"><p style="font-size:20px;font-weight:bold;color:#2c6a66;margin:0 0 16px">ND Resources</p>'
         . '<div style="background:#fffefa;border:1px solid #d6d3c7;border-radius:12px;padding:20px 22px">' . $inner . '</div>'
         . '<p style="font-size:13px;color:#55626a;margin:16px 0 0">One Medic Ltd, trading as ND Resources. ICO registration ZB860289. <a href="' . DL_SITE . '/printables/#terms" style="color:#2c6a66">Printables terms</a></p></div></body></html>';
}
function dl_button(string $href, string $label): string {
    return '<p style="margin:18px 0"><a href="' . htmlspecialchars($href) . '" style="background:#2c6a66;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold;display:inline-block">' . htmlspecialchars($label) . '</a></p>';
}

// A small page in the site's calm style (same look as the newsletter pages)
function dl_page(string $title, string $html, string $head = ''): void {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    header('Referrer-Policy: no-referrer');
    echo "<!doctype html><html lang=en-GB><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content=noindex><meta name=referrer content=no-referrer>$head<title>" . htmlspecialchars($title) . " | ND Resources</title>"
       . "<link rel=icon href='/favicon.svg' type='image/svg+xml'><style>"
       . "@font-face{font-family:'Atkinson Hyperlegible';font-weight:400;font-display:swap;src:url(/fonts/atkinson-hyperlegible-400.woff2) format('woff2')}"
       . "@font-face{font-family:'Lexend';font-weight:400 600;font-display:swap;src:url(/fonts/lexend.woff2) format('woff2')}"
       . ":root{--bg:#f5f4ef;--surface:#fffefa;--ink:#1f2b33;--muted:#55626a;--line:#d6d3c7;--accent:#2c6a66;--accent-ink:#fff}"
       . "@media (prefers-color-scheme:dark){:root{--bg:#171c1f;--surface:#1f262a;--ink:#e9ece8;--muted:#a7b2b5;--line:#33403f;--accent:#7cc2bc;--accent-ink:#0f1a19}}"
       . "*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:var(--bg);color:var(--ink);font:1.0625rem/1.6 'Atkinson Hyperlegible',Verdana,sans-serif;padding:16px}"
       . ".card{max-width:36rem;width:100%;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:clamp(1.25rem,4vw,2rem)}h1{font:600 1.6rem/1.25 'Lexend',system-ui,sans-serif;margin:0 0 .75rem}p{margin:0 0 1rem}a{color:var(--accent)}"
       . ".btn{display:inline-block;font:600 1rem 'Lexend',system-ui,sans-serif;padding:.75rem 1.3rem;border-radius:10px;background:var(--accent);color:var(--accent-ink);text-decoration:none}.muted{color:var(--muted);font-size:.95rem}"
       . ".files{list-style:none;padding:0;margin:0 0 1.25rem}.files li{border:1px solid var(--line);border-radius:12px;padding:.9rem 1rem;margin:0 0 .6rem;display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between}.files strong{display:block}"
       . "</style></head><body><main class=card>$html</main></body></html>";
    exit;
}

// Sends one PDF to the browser as a download
function dl_send_file(string $file, string $niceName): void {
    $path = dl_store('files') . '/' . basename($file);
    if (!is_file($path)) dl_page('File not ready', '<h1>Sorry, this file is not ready yet</h1><p>Please try again in a few minutes. If it still does not work, email <a href="mailto:hello@neurodivergentresources.co.uk">hello@neurodivergentresources.co.uk</a> and we will send it to you.</p>');
    header('Content-Type: application/pdf');
    header('Content-Disposition: attachment; filename="' . preg_replace('/[^A-Za-z0-9 ._-]/', '', $niceName) . '"');
    header('Content-Length: ' . filesize($path));
    header('Cache-Control: private, no-store');
    header('X-Robots-Tag: noindex');
    readfile($path);
    exit;
}
