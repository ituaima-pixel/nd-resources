<?php
// Paid members area: members log in with an emailed link (no passwords), download the template
// library, see the next live Q&A and link their forum account to the Members group.
// ?sync=1 (called by the daily deploy) brings the forum Members group in line with who has paid.

declare(strict_types=1);
require __DIR__ . '/members-lib.php';

$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
$self = '/members.php';

// Daily forum sync: add active members who have since joined the forum, remove anyone who has left
if (isset($_GET['sync'])) {
    header('Content-Type: text/plain; charset=utf-8');
    header('Cache-Control: no-store');
    $flag = mem_store() . '/last-sync';
    if (is_file($flag) && filemtime($flag) > time() - 600) { echo "Synced recently\n"; exit; }
    @touch($flag);
    if (mem_discourse_key() === '') { echo "Forum key not set yet\n"; exit; }
    $n = ['added' => 0, 'removed' => 0, 'no-account' => 0, 'error' => 0, 'not-set-up' => 0];
    foreach (mem_all() as $m) {
        $want = mem_is_active($m);
        if (!$want && !empty($m['forumRemoved'])) continue;
        $r = mem_forum_set($m['email'], $want);
        $n[$r] = ($n[$r] ?? 0) + 1;
        if ($r === 'added' && empty($m['forumAdded'])) { $m['forumAdded'] = gmdate('Y-m-d'); mem_save($m); }
        if ($r === 'removed') { $m['forumRemoved'] = gmdate('Y-m-d'); mem_save($m); }
    }
    foreach ($n as $k => $v) echo "$k: $v\n";
    exit;
}

// Join buttons on /members/ come here, so the payment links live in one place (members-lib.php)
if (isset($_GET['join'])) {
    $link = mem_pay_link((string)$_GET['join']);
    if ($link === '') mem_page('Opening soon', "<h1>Membership is opening soon</h1><p>We're getting the members area ready. <a href='/newsletter/'>Join the free newsletter</a> to hear when it opens.</p>");
    header('Location: ' . $link, true, 303);
    exit;
}

session_name('ndmember');
session_set_cookie_params(['lifetime' => 0, 'path' => '/', 'secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off', 'httponly' => true, 'samesite' => 'Lax']);
session_start();

// 1. Arriving from the emailed link
if (isset($_GET['login'])) {
    $email = mem_login_use((string)$_GET['login']);
    if (!$email) mem_page('Link expired', "<h1>This link has expired</h1><p>Log-in links work once, for 30 minutes. <a href='$self'>Get a new link</a>.</p>");
    session_regenerate_id(true);
    $_SESSION = ['email' => $email, 'since' => time(), 'csrf' => bin2hex(random_bytes(16))];
    header("Location: $self", true, 303);
    exit;
}
if (isset($_GET['logout'])) { $_SESSION = []; session_destroy(); header("Location: $self?bye=1", true, 303); exit; }
if (!empty($_SESSION['since']) && $_SESSION['since'] < time() - 30 * 86400) $_SESSION = [];
$email = $_SESSION['email'] ?? '';

// 2. Not logged in: ask for the email address and send a link
if ($email === '') {
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $to = strtolower(trim((string)($_POST['email'] ?? '')));
        if (filter_var($to, FILTER_VALIDATE_EMAIL) && mem_load($to)) {
            $throttle = mem_store('logins') . '/sent-' . mem_key($to);
            if (!is_file($throttle) || filemtime($throttle) < time() - 60) {
                @touch($throttle);
                dir_mail($to, 'Your log-in link: ND Resources Members',
                    "Hello,\n\nUse this link to open the ND Resources members area:\n" . mem_login_link($to) . "\n\n"
                    . "The link works once, for 30 minutes. If you didn't ask for it, you can ignore this email.\n" . mem_sign_off());
            }
        }
        mem_page('Check your email', "<h1>Check your email</h1><p>If <strong>{$h($to)}</strong> is a member, we have emailed it a log-in link. It works once, for 30 minutes.</p><p class=note>Use the email address you paid with. Can't find the email? Check your spam folder, or email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>.</p>");
    }
    mem_page('Members log in', (isset($_GET['bye']) ? "<p class=ok>You have logged out.</p>" : '')
        . "<h1>Members log in</h1><p>Enter the email address you joined with and we'll email you a log-in link. No password needed.</p>"
        . "<form method=post><label class=f><span>Your email</span><input type=email name=email required autocomplete=email></label><button>Email me a log-in link</button></form>"
        . "<p><small>Not a member yet? <a href='/members/'>See what members get</a>.</small></p>");
}

// 3. Logged in
$m = mem_load($email);
$lib = mem_library();

// Download a pack (members with an active subscription only)
if (isset($_GET['file'])) {
    if (!mem_is_active($m)) mem_page('Membership ended', "<h1>Your membership has ended</h1><p>Downloads are for current members. <a href='/members/'>Join again</a> to get the full library back.</p>");
    $f = mem_pack_file((string)$_GET['file']);
    if (!$f) mem_page('Not found', "<h1>We couldn't find that pack</h1><p><a href='$self'>Back to the members area</a></p>");
    header('Content-Type: application/pdf');
    header('Content-Disposition: attachment; filename="' . $f['name'] . '"');
    header('Content-Length: ' . filesize($f['path']));
    header('Cache-Control: private, no-store');
    header('X-Robots-Tag: noindex');
    readfile($f['path']);
    exit;
}

$msg = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST' && mem_is_active($m)) {
    if (!hash_equals($_SESSION['csrf'] ?? '', (string)($_POST['csrf'] ?? ''))) mem_page('Try again', "<h1>Please try again</h1><p>Your session expired. <a href='$self'>Reload the page</a>.</p>");
    if (($_POST['do'] ?? '') === 'forum') {
        $r = mem_forum_set($email, true);
        if ($r === 'added') { $m['forumAdded'] = $m['forumAdded'] ?? gmdate('Y-m-d'); unset($m['forumRemoved']); mem_save($m); }
        $msg = [
            'added' => "<p class=ok><strong>Done.</strong> Your forum account is in the Members group. Open the forum to see the Members' lounge (you may need to refresh the page).</p>",
            'no-account' => "<p class=note>We couldn't find a forum account with <strong>{$h($email)}</strong>. <a href='" . MEM_FORUM . "/signup' rel=noopener>Join the forum</a> with this email address, wait for a moderator to approve you, then press the button again. We also check every morning, so it will happen on its own.</p>",
            'not-set-up' => "<p class=note>The forum link is being set up. We'll add you automatically, usually within a day.</p>",
            'error' => "<p class=note>The forum didn't answer just now. Please try again in a few minutes.</p>",
        ][$r] ?? '';
    }
}

$logout = "<small>Logged in as {$h($email)} · <a href='$self?logout=1'>Log out</a></small>";
if (!mem_is_active($m)) {
    $plan = $m['plan'] ?? '';
    mem_page('Membership ended', "<div class=row style='justify-content:space-between'><h1 style='margin:0'>Members area</h1>$logout</div>"
        . "<p class=note>Your membership " . ($plan ? "({$h($plan)}) " : '') . "has ended" . (!empty($m['ended']) ? " (" . $h(dir_nice_date($m['ended'])) . ")" : '') . ". Thank you for being a member.</p>"
        . "<p>To get the library, Q&amp;As and forum extras back, <a href='/members/'>join again</a>. If you think this is a mistake, email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>.</p>");
}

// Q&A box
$qa = $lib['qa'] ?? [];
$qaHtml = '';
if (!empty($qa['next'])) {
    $when = (new DateTimeImmutable($qa['next'], new DateTimeZone('Europe/London')))->format('l j F Y, g:i a');
    $qaHtml .= "<p><strong>Next " . (($qa['format'] ?? 'live') === 'written' ? 'Ask Elina thread opens' : 'live Q&amp;A') . ":</strong> {$h($when)} (UK time)" . (!empty($qa['topic']) ? " · {$h($qa['topic'])}" : '') . "</p>";
    if (!empty($qa['joinUrl'])) $qaHtml .= "<p><a class=btn href='{$h($qa['joinUrl'])}' rel=noopener>Join the Q&amp;A</a></p>";
    if (!empty($qa['questionsUrl'])) $qaHtml .= "<p>Send your question in advance: <a href='{$h($qa['questionsUrl'])}' rel=noopener>post it in the Members' lounge</a>. You can ask anonymously.</p>";
} else {
    $qaHtml .= "<p>The date of the next Q&amp;A will appear here and in the Members' lounge on the forum.</p>";
}
foreach ($qa['recordings'] ?? [] as $r) $qaHtml .= "<p>Recording: <a href='{$h($r['url'])}' rel=noopener>{$h($r['title'])}</a> <small>({$h(dir_nice_date($r['date']))})</small></p>";
$qaHtml .= "<p><small>Q&amp;As share general information about autism, ADHD and neurodivergence, not personal medical advice. If you need help right now, call Samaritans free on 116 123, text SHOUT to 85258, or call 999 in an emergency.</small></p>";

// Library
$packs = $lib['packs'] ?? [];
usort($packs, fn($a, $b) => strcmp($b['added'] ?? '', $a['added'] ?? ''));
$libHtml = $packs ? '<table>' . implode('', array_map(function ($p) use ($h, $self) {
    $new = (strtotime($p['added'] ?? '') ?: 0) > time() - 31 * 86400 ? " <small style='background:var(--ok);padding:.1rem .45rem;border-radius:6px'>New</small>" : '';
    return "<tr><td><strong>{$h($p['title'])}</strong>$new<br><small>{$h($p['description'] ?? '')}" . (!empty($p['pages']) ? " · {$h($p['pages'])} pages" : '') . "</small></td><td style='width:9rem;vertical-align:middle'><a class=btn href='$self?file={$h($p['id'])}'>Download</a></td></tr>";
}, $packs)) . '</table>' : "<p>The first packs are on their way.</p>";

// Forum box
$forumHtml = !empty($m['forumAdded'])
    ? "<p>Your forum account is in the <strong>Members</strong> group, so you can see the Members' lounge and your member badge. <a href='" . MEM_FORUM . "' rel=noopener>Open the forum</a>.</p>"
    : "<p>Your membership comes with a private Members' lounge on the forum and a member badge. Join the forum with <strong>{$h($email)}</strong> (the same email you paid with), then press the button.</p>"
      . "<form method=post style='margin:.5rem 0 1rem'><input type=hidden name=csrf value='{$h($_SESSION['csrf'])}'><input type=hidden name=do value=forum><button>Link my forum account</button></form>"
      . "<p><small>Not on the forum yet? <a href='" . MEM_FORUM . "/signup' rel=noopener>Join the forum</a> first. A moderator approves new accounts, so it may take a few hours.</small></p>";

$billing = "<p>You are on the <strong>{$h($m['plan'] ?? 'Monthly')}</strong> plan" . (!empty($m['since']) ? ", a member since {$h(dir_nice_date($m['since']))}" : '') . ".</p>"
    . (DIR_PORTAL_LINK ? "<p><a href='{$h(DIR_PORTAL_LINK)}' target=_blank rel=noopener>Change your card, see receipts or cancel</a> (Stripe asks for this email address). If you cancel, you keep access until the end of the period you've paid for.</p>" : '');

mem_page('Members area', "<div class=row style='justify-content:space-between'><h1 style='margin:0'>Members area</h1>$logout</div>$msg"
    . "<p>Welcome, and thank you for supporting ND Resources. Everything here is for members only. Please don't share the downloads publicly, but do print and use them for yourself, your family, school or clinic.</p>"
    . "<h2 id=library>Template library</h2><p class=muted>A new pack is added every month.</p>$libHtml"
    . "<h2 id=qa>Monthly Q&amp;A with Elina</h2>$qaHtml"
    . "<h2 id=forum>Members' lounge on the forum</h2>$forumHtml"
    . "<h2 id=billing>Your membership</h2>$billing"
    . "<p><small>Questions? Email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>. <a href='/members/terms/'>Membership terms</a></small></p>");
