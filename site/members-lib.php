<?php
// Shared settings and helpers for the paid members area (members.php, stripe-webhook.php).
// Member records, log-in links, the template library and the Discourse key are kept one folder
// above public_html (../members), so the public can never download them directly.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === basename(__FILE__)) { http_response_code(404); exit; }
require_once __DIR__ . '/directory-lib.php';

// Stripe payment links for the membership (Stripe > Payment links). Left empty until they exist:
// the members page then shows "Opening soon" instead of a Join button.
// Each link gets ?client_reference_id=member added, so the webhook knows it is a membership.
const MEM_PAY_LINKS = [
    'Monthly' => '',
    'Yearly' => '',
    'Founding monthly' => '',
    'Founding yearly' => '',
];
// Price of each plan in pence: the webhook reads the plan from the amount paid
const MEM_PRICES = ['Monthly' => 499, 'Yearly' => 4900, 'Founding monthly' => 399, 'Founding yearly' => 3900];
// How many members get the founding price (the owner is emailed when it is reached, to switch it off in site.json)
const MEM_FOUNDING_PLACES = 100;
// Forum: the Discourse group members are added to
const MEM_FORUM = 'https://forum.neurodivergentresources.co.uk';
const MEM_FORUM_GROUP = 'members';

function mem_store(string $sub = ''): string {
    $d = dirname(__DIR__) . '/members' . ($sub !== '' ? "/$sub" : '');
    if (!is_dir($d)) @mkdir($d, 0700, true);
    return $d;
}
function mem_key(string $email): string { return hash('sha256', strtolower(trim($email))); }
function mem_load(string $email): ?array {
    $f = mem_store('people') . '/' . mem_key($email) . '.json';
    return is_file($f) ? (json_decode((string)file_get_contents($f), true) ?: null) : null;
}
function mem_save(array $m): void {
    $m['updated'] = gmdate('c');
    @file_put_contents(mem_store('people') . '/' . mem_key($m['email']) . '.json', json_encode($m, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX);
}
function mem_all(): array {
    $out = [];
    foreach (glob(mem_store('people') . '/*.json') ?: [] as $f) { $m = json_decode((string)file_get_contents($f), true); if ($m) $out[] = $m; }
    return $out;
}
function mem_by_subscription(string $sub): ?array {
    if ($sub === '') return null;
    foreach (mem_all() as $m) if (($m['subscription'] ?? '') === $sub) return $m;
    return null;
}
function mem_is_active(?array $m): bool { return $m !== null && !empty($m['active']); }
function mem_plan_from_amount(int $pence): ?string {
    foreach (MEM_PRICES as $plan => $p) if ($pence === $p) return $plan;
    return null;
}
function mem_pay_link(string $plan, string $email = ''): string {
    // Links made by scripts/stripe/members.cjs (in every deploy) are in members-paylinks.json; one pasted above wins
    static $made = null;
    if ($made === null) { $made = json_decode((string)@file_get_contents(__DIR__ . '/members-paylinks.json'), true)['links'] ?? []; }
    $u = MEM_PAY_LINKS[$plan] ?: ($made[$plan] ?? '');
    if ($u === '') return '';
    return $u . (strpos($u, '?') === false ? '?' : '&') . 'client_reference_id=member' . ($email !== '' ? '&prefilled_email=' . rawurlencode($email) : '');
}
function mem_page(string $title, string $html): void { dir_page($title, $html, '', "<a href='/members/'>Members</a>", "<a href='/members/'>Members</a><a href='/members/terms/'>Membership terms</a>"); }
function mem_sign_off(): string { return "\nElina and the ND Resources team\nOne Medic Ltd, trading as ND Resources\n"; }

// ---- Log-in links (email link, no passwords), valid once for 30 minutes ----
function mem_login_link(string $email): string {
    $t = bin2hex(random_bytes(24));
    $d = mem_store('logins');
    @file_put_contents("$d/" . hash('sha256', $t) . '.json', json_encode(['email' => strtolower(trim($email)), 'exp' => time() + 1800]));
    foreach (glob("$d/*.json") ?: [] as $f) if (filemtime($f) < time() - 86400) @unlink($f);
    return DIR_SITE . '/members.php?login=' . $t;
}
function mem_login_use(string $t): ?string {
    if (!preg_match('/^[0-9a-f]{48}$/', $t)) return null;
    $f = mem_store('logins') . '/' . hash('sha256', $t) . '.json';
    if (!is_file($f)) return null;
    $d = json_decode((string)file_get_contents($f), true);
    @unlink($f);
    return ($d && $d['exp'] >= time()) ? $d['email'] : null;
}

// ---- Template library and Q&A details (deployed from members-library/ in the repository) ----
function mem_library(): array {
    $f = mem_store('library') . '/library.json';
    $d = is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
    return is_array($d) ? $d + ['packs' => [], 'qa' => []] : ['packs' => [], 'qa' => []];
}
function mem_pack_file(string $id): ?array {
    foreach (mem_library()['packs'] as $p) {
        if (($p['id'] ?? '') !== $id || !preg_match('/^[a-z0-9-]+\.pdf$/', $p['file'] ?? '')) continue;
        $path = mem_store('library') . '/' . $p['file'];
        return is_file($path) ? ['path' => $path, 'name' => $p['file']] : null;
    }
    return null;
}

// ---- Forum: add or remove someone from the Discourse Members group by email ----
function mem_discourse_key(): string { return trim((string)@file_get_contents(mem_store() . '/discourse-api-key')); }
function mem_discourse(string $method, string $path, array $form = []): array {
    $key = mem_discourse_key();
    if ($key === '' || !function_exists('curl_init')) return [0, null];
    $ch = curl_init(MEM_FORUM . $path);
    curl_setopt_array($ch, [CURLOPT_CUSTOMREQUEST => $method, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20,
        CURLOPT_HTTPHEADER => ['Api-Key: ' . $key, 'Api-Username: NDresources', 'Accept: application/json']]);
    if ($form) curl_setopt($ch, CURLOPT_POSTFIELDS, http_build_query($form));
    $body = curl_exec($ch);
    $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return [$code, is_string($body) ? json_decode($body, true) : null];
}
function mem_forum_group_id(): int {
    static $id = null;
    if ($id !== null) return $id;
    [$code, $d] = mem_discourse('GET', '/groups/' . MEM_FORUM_GROUP . '.json');
    return $id = ($code === 200 ? (int)($d['group']['id'] ?? 0) : 0);
}
// Find the forum username for an email address (exact match, admin API), or '' if they haven't joined yet
function mem_forum_username(string $email): string {
    [$code, $d] = mem_discourse('GET', '/admin/users/list/all.json?email=' . rawurlencode(strtolower(trim($email))));
    if ($code !== 200 || !is_array($d)) return '';
    foreach ($d as $u) if (!empty($u['username'])) return (string)$u['username'];
    return '';
}
// Returns 'added', 'removed', 'no-account' (no forum account with this email yet), 'not-set-up' or 'error'.
// Adds by username, never by email, so Discourse doesn't send invitations that skip the forum's sign-up checks.
function mem_forum_set(string $email, bool $member): string {
    if (mem_discourse_key() === '') return 'not-set-up';
    $gid = mem_forum_group_id();
    if ($gid === 0) return 'not-set-up';
    $user = mem_forum_username($email);
    if ($user === '') return $member ? 'no-account' : 'removed';
    if ($member) {
        [$code, $d] = mem_discourse('PUT', "/groups/$gid/members.json", ['usernames' => $user, 'notify_users' => 'false']);
        if ($code === 200) return 'added';
        return strpos(strtolower(json_encode($d['errors'] ?? '')), 'already') !== false ? 'added' : 'error';
    }
    [$code] = mem_discourse('DELETE', "/groups/$gid/members.json", ['usernames' => $user]);
    return ($code === 200 || $code === 400) ? 'removed' : 'error';
}
