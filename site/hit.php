<?php
// Visit counter for ND Resources: our own, cookie-free page and click counts (no Google Analytics, no cookies).
// The page sends one small beacon per page view, and one when someone clicks a shop link (Amazon and others).
// We keep: the day and time, the page, the site the visitor came from (just its name), phone or computer,
// and a visitor code that changes every day and can't be turned back into an IP address.
// No IP addresses, cookies or full browser details are stored. Files are kept one folder above public_html for 13 months.

declare(strict_types=1);
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(204); exit; }

$ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
if ($ua === '' || preg_match('/bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit|curl|wget|python|node-fetch|playwright|puppeteer|monitor|uptime/i', $ua)) { http_response_code(204); exit; }

$in = json_decode((string)file_get_contents('php://input', false, null, 0, 2000), true);
if (!is_array($in)) { http_response_code(204); exit; }
$clean = fn($s, $max) => mb_substr(preg_replace('/[\x00-\x1F\x7F\t]+/u', '', (string)$s), 0, $max);

$kind = ($in['k'] ?? '') === 'c' ? 'c' : 'v';
$path = $clean($in['p'] ?? '', 200);
if ($path === '' || $path[0] !== '/') { http_response_code(204); exit; }
$ref = strtolower($clean($in['r'] ?? '', 80));
$ref = preg_replace('/^www\./', '', preg_replace('/[^a-z0-9.\-]/', '', $ref));
if ($ref === 'neurodivergentresources.co.uk') $ref = '';
$shop = preg_replace('/[^a-z0-9.\-]/', '', strtolower($clean($in['s'] ?? '', 40)));   // clicks: which shop
$item = $clean($in['i'] ?? '', 120);                                                     // clicks: which item or link
$utm = preg_replace('/[^a-z0-9_\-.]/', '', strtolower($clean($in['u'] ?? '', 40)));      // utm_source, e.g. newsletter, facebook
$dev = preg_match('/Mobi|Android|iPhone|iPad/i', $ua) ? 'm' : 'd';

$dir = dirname(__DIR__) . '/site-stats';
if (!is_dir($dir)) @mkdir($dir, 0700, true);
$day = (new DateTimeImmutable('now', new DateTimeZone('Europe/London')))->format('Y-m-d');
$saltFile = "$dir/salt-$day";
if (!is_file($saltFile)) {
    @file_put_contents($saltFile, bin2hex(random_bytes(16)));
    // Yesterday's salt is deleted, so old visitor codes can never be matched again; old counts go after 13 months
    foreach (glob("$dir/salt-*") ?: [] as $f) if ($f !== $saltFile) @unlink($f);
    foreach (glob("$dir/*.tsv") ?: [] as $f) if (filemtime($f) < time() - 400 * 86400) @unlink($f);
}
$salt = (string)@file_get_contents($saltFile);
$ip = (string)($_SERVER['HTTP_X_FORWARDED_FOR'] ?? $_SERVER['REMOTE_ADDR'] ?? '');
$ip = trim(explode(',', $ip)[0]);
$visitor = substr(hash('sha256', $salt . '|' . $ip . '|' . $ua), 0, 12);

$line = implode("\t", [(new DateTimeImmutable('now', new DateTimeZone('Europe/London')))->format('H:i'), $kind, $path, $ref, $dev, $visitor, $shop, $item, $utm]) . "\n";
@file_put_contents("$dir/$day.tsv", $line, FILE_APPEND | LOCK_EX);
http_response_code(204);
