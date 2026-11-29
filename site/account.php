<?php
// Find a clinician: clinicians log in with an emailed link (no passwords) and edit their own listing.
// Changes go live straight away. Name, registration and plan are locked: those change by email to hello@.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';

session_name('ndaccount');
session_set_cookie_params(['lifetime' => 0, 'path' => '/', 'secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off', 'httponly' => true, 'samesite' => 'Lax']);
session_start();
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
$self = '/account.php';
function page(string $title, string $html): void {
    dir_page($title, "<p><a href='/find-a-clinician/'>&larr; Find a clinician</a></p>" . $html
        . "<style>label.f{display:block;margin:.9rem 0}label.f span{display:block;font-weight:bold}input[type=text],input[type=email],input[type=url],input[type=tel],select{width:100%;box-sizing:border-box;font:inherit;padding:.5rem;border:1px solid #b9b5a6;border-radius:6px;background:#fff}textarea{padding:.5rem;border:1px solid #b9b5a6;border-radius:6px}fieldset{border:1px solid #d6d3c7;border-radius:8px;margin:1rem 0;background:#fff}fieldset label{display:inline-block;min-width:13rem;margin:.2rem 0}small{color:#5b6670}.ok{background:#dff0e6;padding:.8rem 1rem;border-radius:8px}.locked td{color:#5b6670}</style>");
}

// 1. Arriving from the emailed link
if (isset($_GET['login'])) {
    $email = dir_login_use((string)$_GET['login']);
    if (!$email) page('Link expired', "<h1>This link has expired</h1><p>Log-in links work once, for 30 minutes. <a href='$self'>Get a new link</a>.</p>");
    session_regenerate_id(true);
    $_SESSION = ['email' => $email, 'since' => time(), 'csrf' => bin2hex(random_bytes(16))];
    header("Location: $self", true, 303);
    exit;
}
if (isset($_GET['logout'])) { $_SESSION = []; session_destroy(); header("Location: $self?bye=1", true, 303); exit; }
if (!empty($_SESSION['since']) && $_SESSION['since'] < time() - 4 * 3600) $_SESSION = [];
$email = $_SESSION['email'] ?? '';

// 2. Not logged in: ask for the email address and send a link
if ($email === '') {
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $to = strtolower(trim((string)($_POST['email'] ?? '')));
        if (filter_var($to, FILTER_VALIDATE_EMAIL) && dir_listings_by_email($to)) {
            $throttle = dir_logins_dir() . '/sent-' . hash('sha256', $to);
            if (!is_file($throttle) || filemtime($throttle) < time() - 60) {
                @touch($throttle);
                dir_mail($to, 'Your log-in link: Find a clinician',
                    "Hello,\n\nUse this link to log in and edit your Find a clinician listing on ND Resources:\n" . dir_login_link($to) . "\n\n"
                    . "The link works once, for 30 minutes. If you didn't ask for it, you can ignore this email.\n\nND Resources\nOne Medic Ltd, trading as ND Resources\n");
            }
        }
        page('Check your email', "<h1>Check your email</h1><p>If <strong>{$h($to)}</strong> has a listing in Find a clinician, we have emailed it a log-in link. It works once, for 30 minutes.</p><p class=note>Use the email address you applied with. Can't find the email? Check your spam folder, or email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>.</p>");
    }
    page('Log in', (isset($_GET['bye']) ? "<p class=ok>You have logged out.</p>" : '')
        . "<h1>Edit your listing</h1><p>For clinicians listed in Find a clinician. Enter the email address you applied with and we'll email you a log-in link. No password needed.</p>"
        . "<form method=post><label class=f><span>Your email</span><input type=email name=email required autocomplete=email></label><button>Email me a log-in link</button></form>"
        . "<p><small>Not listed yet? <a href='/find-a-clinician/list-your-practice/'>List your practice</a>.</small></p>");
}

// 3. Logged in
$mine = dir_listings_by_email($email);
if (!$mine) { $_SESSION = []; page('No listing', "<h1>No listing found</h1><p>We couldn't find a listing for this email address. Email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a> if this is wrong.</p>"); }
$rec = $mine[0];
foreach ($mine as $r) if ($r['id'] === ($_REQUEST['listing'] ?? '')) $rec = $r;
$l = $rec['listing'];
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!hash_equals($_SESSION['csrf'] ?? '', (string)($_POST['csrf'] ?? ''))) page('Try again', "<h1>Please try again</h1><p>Your session expired. <a href='$self'>Reload the page</a>.</p>");
    $in = [];
    foreach (['title', 'towns', 'fees', 'waiting', 'languages', 'website', 'public_email', 'phone', 'bio'] as $k) $in[$k] = (string)($_POST[$k] ?? '');
    foreach (['conditions', 'services', 'ages', 'regions', 'funding'] as $k) $in[$k] = implode(',', array_map('strval', (array)($_POST[$k] ?? [])));
    $in['online'] = !empty($_POST['online']);
    $fields = dir_listing_fields($in);
    foreach ($fields as $k => $v) { if ($v === '' || $v === null || $v === []) unset($l[$k]); else $l[$k] = $v; }
    if (!empty($_POST['remove_photo'])) { unset($l['photo']); @unlink(__DIR__ . "/directory-photos/{$rec['id']}.jpg"); }
    $f = $_FILES['photo'] ?? null;
    if ($f && ($f['error'] ?? UPLOAD_ERR_NO_FILE) === UPLOAD_ERR_OK) {
        $url = dir_save_photo($rec['id'], (string)$f['tmp_name']);
        if ($url) $l['photo'] = $url; else $msg = "<p class=note>Your other changes are saved, but we couldn't use that photo. Please send a JPG, PNG or WebP under 5 MB.</p>";
    }
    $rec['listing'] = $l;
    dir_listing_save($rec);
    $ok = dir_publish();
    dir_mail(DIR_TO, "Listing edited: {$l['name']}", "{$l['name']} edited their listing. The changes are live: " . DIR_SITE . "/find-a-clinician/{$rec['id']}/\n\nIf anything looks wrong, open the review link in their application email and hide the listing.\n");
    $msg = ($ok ? "<p class=ok><strong>Saved.</strong> Your changes are live. <a href='/find-a-clinician/{$h($rec['id'])}/'>View your listing</a> (it may take a minute to refresh).</p>" : "<p class=note>Saved, but the website could not be updated just now. Please email hello@neurodivergentresources.co.uk.</p>") . $msg;
}

// Form values
$tax = dir_taxonomy();
$regionLabels = []; $towns = [];
foreach ($l['locations'] ?? [] as $loc) {
    $lab = dir_label('where', $loc['region'] ?? '');
    if (($loc['region'] ?? '') !== '') $regionLabels[] = $lab;
    if ($loc['town'] !== $lab) $towns[] = $loc['town'];
}
$langs = array_values(array_diff($l['languages'] ?? [], ['English']));
$fees = isset($l['feesFrom']) ? rtrim(rtrim(number_format((float)$l['feesFrom'], 2, '.', ''), '0'), '.') . (!empty($l['feesNote']) ? ' (' . $l['feesNote'] . ')' : '') : '';
$paid = ($l['tier'] ?? 'basic') !== 'basic';
$inp = fn($n, $label, $v, $type = 'text', $hint = '') => "<label class=f><span>$label</span><input type=$type name=$n value='{$h($v)}'>" . ($hint ? "<small>$hint</small>" : '') . "</label>";
$checks = function ($n, $label, $kind, $selectedIds, $exclude = []) use ($tax, $h) {
    $o = "<fieldset><legend>$label</legend>";
    foreach ($tax[$kind] ?? [] as $x) { if (in_array($x[0], $exclude, true)) continue; $o .= "<label><input type=checkbox name='{$n}[]' value='{$h($x[1])}'" . (in_array($x[0], $selectedIds, true) ? ' checked' : '') . "> {$h($x[1])}</label> "; }
    return $o . '</fieldset>';
};
$regionIds = array_values(array_unique(array_filter(array_map(fn($x) => $x['region'] ?? '', $l['locations'] ?? []))));

$tier = ucfirst($l['tier'] ?? 'basic');
$plan = $rec['plan'] ?? 'Basic';
$billingBox = '';
if (!empty($rec['stripe']['active'])) {
    $billingBox = "<p>You pay for <strong>{$h($rec['stripe']['plan'])}</strong> ({$h(strtolower($rec['stripe']['billing']))})." . (DIR_PORTAL_LINK ? " <a href='{$h(DIR_PORTAL_LINK)}' target=_blank rel=noopener>Change card, see receipts or cancel</a> (Stripe asks for this email address)." : '') . "</p>";
} elseif (!empty($l['featuredUntil'])) {
    $pay = dir_pay_link('Featured', 'Monthly', $rec['id'], $email); $payY = dir_pay_link('Featured', 'Yearly', $rec['id'], $email);
    $billingBox = "<p>Your free Featured listing runs until <strong>{$h(dir_nice_date($l['featuredUntil']))}</strong>, then moves to free Basic." . ($pay ? " To keep Featured: <a href='{$h($pay)}'>£35 a month</a> or <a href='{$h($payY)}'>£378 a year</a>." : '') . "</p>";
} elseif (!$paid) {
    $links = [];
    foreach (['Standard' => [15, 162], 'Featured' => [35, 378]] as $p => [$m, $y]) {
        $lm = dir_pay_link($p, 'Monthly', $rec['id'], $email); $ly = dir_pay_link($p, 'Yearly', $rec['id'], $email);
        if ($lm) $links[] = "$p: <a href='{$h($lm)}'>£$m a month</a> or <a href='{$h($ly)}'>£$y a year</a>";
    }
    $billingBox = "<p>Your listing is a free Basic listing. Your photo, bio, contact details and full details show on paid plans.</p>" . ($links ? '<p>Upgrade: ' . implode('<br>', $links) . '</p>' : '');
}

page('Your listing', "<p style='text-align:right'><small>Logged in as {$h($email)} · <a href='$self?logout=1'>Log out</a></small></p>"
    . "<h1>Your listing</h1>$msg"
    . "<p><a class=btn href='/find-a-clinician/{$h($rec['id'])}/' target=_blank>View your listing</a> Shown as: <strong>$tier</strong></p>$billingBox"
    . (count($mine) > 1 ? '<p>Your listings: ' . implode(' · ', array_map(fn($r) => "<a href='$self?listing={$h($r['id'])}'>{$h($r['listing']['name'])}</a>", $mine)) . '</p>' : '')
    . "<table class=locked><tr><th>Name</th><td>{$h($l['name'])}</td></tr><tr><th>Registration</th><td>{$h($l['register']['body'])} {$h($l['register']['number'])}</td></tr><tr><th>Plan</th><td>$tier</td></tr></table>"
    . "<p><small>To change your name or registration, email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>, because we need to check the register again.</small></p>"
    . "<form method=post enctype='multipart/form-data'><input type=hidden name=csrf value='{$h($_SESSION['csrf'])}'><input type=hidden name=listing value='{$h($rec['id'])}'>"
    . "<h2>Edit your details</h2><p><small>Changes go live straight away.</small></p>"
    . $inp('title', 'Job title as it should appear', $l['title'] ?? '', 'text', 'For example: Clinical psychologist')
    . $checks('conditions', 'Conditions you work with', 'condition', $l['conditions'] ?? [])
    . $checks('services', 'Services', 'service', $l['services'] ?? [])
    . $checks('ages', 'Age groups', 'age', $l['ages'] ?? [])
    . "<label class=f><input type=checkbox name=online value=Yes" . (!empty($l['online']) ? ' checked' : '') . "> I work online (UK-wide)</label>"
    . $inp('towns', 'Towns where you see people in person', implode(', ', $towns), 'text', 'Up to 3, for example: Leeds, York')
    . $checks('regions', 'Regions you cover in person', 'where', $regionIds, ['online'])
    . $inp('fees', 'Fees from (£)', $fees, 'text', 'For example: 950 (adult autism assessment)')
    . $inp('waiting', 'Typical waiting time', $l['waiting'] ?? '', 'text', 'For example: about 6 weeks')
    . $checks('funding', 'Funding you accept', 'funding', $l['funding'] ?? [])
    . $inp('languages', 'Languages besides English', implode(', ', $langs))
    . $inp('website', 'Website', $l['website'] ?? '', 'url')
    . $inp('public_email', 'Email to show on your listing', $l['email'] ?? '', 'email', 'Shown on paid plans')
    . $inp('phone', 'Phone to show on your listing', $l['phone'] ?? '', 'tel', 'Shown on paid plans')
    . "<label class=f><span>Short bio</span><textarea name=bio rows=7 maxlength=1500>{$h($l['bio'] ?? '')}</textarea><small>Up to 150 words. Shown on paid plans.</small></label>"
    . "<label class=f><span>Photo or logo</span>" . (!empty($l['photo']) ? "<img src='{$h($l['photo'])}' alt='' width=96 height=96 style='display:block;border-radius:50%;margin:.4rem 0'><label><input type=checkbox name=remove_photo value=1> Remove photo</label><br>" : '') . "<input type=file name=photo accept='image/jpeg,image/png,image/webp'><small>Square works best. JPG, PNG or WebP, under 5 MB. Shown on paid plans.</small></label>"
    . "<p><button>Save changes</button></p></form>"
    . "<p><small>Please keep your details accurate. Listings that break the <a href='/find-a-clinician/terms/'>directory terms</a> are taken down.</small></p>");
