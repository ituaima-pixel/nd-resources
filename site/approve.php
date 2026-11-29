<?php
// Find a clinician: one-click review of an application, from the link in the application email.
// Opening the link only shows the application; approving or declining needs a button press,
// so email scanners that open links can't approve anyone by accident.
// Approving publishes the listing straight away (directory-listings.json) and emails the clinician
// their listing link, how to log in to edit it, and (for paid plans) their Stripe payment links.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';

$id = (string)($_REQUEST['id'] ?? '');
$t = (string)($_REQUEST['t'] ?? '');
$app = dir_load($id);
if (!$app || !hash_equals(dir_token($id), $t)) { http_response_code(404); dir_page('Not found', '<h1>Link not valid</h1><p>This approval link is wrong or has expired.</p>'); }

$d = $app['data'];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
$offer = $app['offer'] ?? null;
$plan = $offer ? $offer['tier'] : (preg_replace('/\s*\(.*$/', '', $d['tier']) ?: 'Basic');
if (!isset(DIR_PRICES[$plan])) $plan = $offer ? $plan : 'Basic';
$first = preg_replace('/[\r\n]+/', ' ', $d['name']);
$today = (new DateTimeImmutable('now', new DateTimeZone('Europe/London')))->format('Y-m-d');
$status = $app['status'] ?? 'new';
$rec = !empty($app['listing']) ? dir_listing_load($app['listing']) : null;

// Build the public listing from the application
function build_listing(string $lid, array $app, string $tier, string $today): array {
    $d = $app['data'];
    $prof = dir_ids('profession', $d['profession'])[0] ?? 'other';
    $listing = ['id' => $lid, 'tier' => $tier, 'name' => dir_clean($d['name'], 100), 'profession' => $prof,
        'register' => ['body' => preg_replace('/ \(clinic\)$/', '', $d['register']), 'number' => dir_clean($d['regnumber'], 40), 'url' => ''],
        'checked' => (new DateTimeImmutable($today))->format('F Y')] + dir_listing_fields($d);
    if (stripos($d['register'], 'none') === 0) $listing['regulated'] = false;
    $offer = $app['offer'] ?? null;
    if ($offer && (!empty($offer['owner']) || strpos($offer['code'] ?? '', 'OWNER-') === 0)) $listing['owner'] = true;
    if (!empty($app['featuredUntil'])) $listing['featuredUntil'] = $app['featuredUntil'];
    foreach ($app['files'] ?? [] as $f) {
        if (strpos($f, 'photo.') === 0) { $url = dir_save_photo($lid, dir_store() . '/' . $app['id'] . '-' . $f); if ($url) $listing['photo'] = $url; }
    }
    return array_filter($listing, fn($v) => $v !== '' && $v !== null && $v !== []);
}

// Free plans and offers go live on their plan; paid plans go live as Basic until Stripe says they have paid
function publish_listing(array &$app, string $plan, string $today): array {
    $offer = $app['offer'] ?? null;
    $tier = $offer ? strtolower($offer['tier']) : 'basic';
    $lid = dir_slug($app['data']['name']);
    $listing = build_listing($lid, $app, $tier, $today);
    dir_listing_save(['id' => $lid, 'app' => $app['id'], 'email' => strtolower($app['data']['email']), 'status' => 'live', 'created' => gmdate('c'),
        'plan' => $plan, 'billing' => dir_billing($app['data']['billing'] ?? ''), 'listing' => $listing]);
    $published = dir_publish();
    $app['listing'] = $lid;
    dir_save($app['id'], $app);
    return [$lid, $published];
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $action = $_POST['action'] ?? '';
    // Applications approved before listings were published automatically
    if ($action === 'publish' && $status === 'approved' && !$rec) {
        [$lid, $published] = publish_listing($app, $plan, $app['approved'] ?? $today);
        $url = DIR_SITE . "/find-a-clinician/$lid/";
        dir_mail($d['email'], 'Your listing is live: Find a clinician',
            "Dear $first,\n\nYour listing in Find a clinician on ND Resources is live: $url\n\n"
            . "To change your details at any time, log in with this email address at " . DIR_SITE . "/account.php (we email you a log-in link, no password needed). Changes go live straight away.\n\n"
            . "ND Resources\nOne Medic Ltd, trading as ND Resources\n");
        dir_page('Published', $published ? "<h1>Published</h1><p>The listing is live: <a href='{$h($url)}'>{$h($url)}</a></p><p>{$h($d['name'])} has been emailed the link and how to log in.</p>" : "<h1>Saved</h1><p class=note>The listing was saved but the public list could not be updated. Please tell Claude.</p>");
    }
    if ($action === 'approve' && $status === 'new') {
        $app['status'] = 'approved';
        $app['approved'] = $today;
        $app['plan'] = $plan;
        if ($offer && ($offer['months'] ?? 0) > 0) $app['featuredUntil'] = dir_add_months($today, (int)$offer['months']);

        [$lid, $published] = publish_listing($app, $plan, $today);
        $url = DIR_SITE . "/find-a-clinician/$lid/";

        if (!empty($app['featuredUntil'])) {
            $money = "Your Featured listing is free until " . dir_nice_date($app['featuredUntil']) . ". After that it moves to a free Basic listing, unless you choose to keep Featured. We will email you 14 days and 3 days before it ends, with a link to renew.";
        } elseif ($offer) {
            $money = "Your $plan listing is free, with no end date.";
        } elseif ($plan === 'Basic') {
            $money = "Your Basic listing is free.";
        } elseif ($pay = dir_pay_text($plan, $d['billing'] ?? '', $lid, $d['email'])) {
            $money = "Your listing is live now as a free Basic listing. To switch on your $plan plan (photo, bio and contact details), pay securely with Stripe:\n$pay\n\nYour listing changes to $plan automatically within a minute of paying. You can cancel any time.";
        } else {
            $money = "Your listing is live now as a free Basic listing. We will email you a secure payment link for your $plan plan separately.";
        }
        dir_mail($d['email'], 'You are approved: Find a clinician',
            "Dear $first,\n\nGood news: we have checked your registration ({$d['register']} {$d['regnumber']}) and approved your listing in Find a clinician on ND Resources.\n\n"
            . "Your listing is live: $url\n\n$money\n\n"
            . "To change your details at any time, log in with this email address at " . DIR_SITE . "/account.php (we email you a log-in link, no password needed). Changes go live straight away.\n\n"
            . "ND Resources\nOne Medic Ltd, trading as ND Resources\n");
        dir_mail(DIR_TO, "Published: {$d['name']} ($plan)",
            "You approved {$d['name']} ($plan" . (!empty($app['featuredUntil']) ? ", Featured free until " . dir_nice_date($app['featuredUntil']) : '') . ").\n"
            . ($published ? "Their listing is live: $url\n" : "The listing could not be published. Please forward this email to Claude in the ND Resources project.\n")
            . "They have been emailed their log-in and payment details. Nothing else to do.\n\nTo hide the listing later, open the review link in the application email.\n\nReference: $id\n");
        dir_page('Approved', "<h1>Approved and published</h1><p>{$h($d['name'])} has been emailed to say they are approved." . (!empty($app['featuredUntil']) ? " Their Featured listing is free until " . $h(dir_nice_date($app['featuredUntil'])) . '.' : '') . "</p>"
            . ($published ? "<p>Their listing is live: <a href='{$h($url)}'>{$h($url)}</a></p>" : "<p class=note>The listing was saved but the public list could not be updated. Please tell Claude.</p>"));
    }
    if ($action === 'decline' && $status === 'new') {
        $reason = trim(mb_substr((string)($_POST['reason'] ?? ''), 0, 1000));
        $app['status'] = 'declined';
        $app['declined'] = $today;
        dir_save($id, $app);
        dir_mail($d['email'], 'Your application: Find a clinician',
            "Dear $first,\n\nThank you for applying to Find a clinician on ND Resources. We are sorry, but we cannot approve your listing at the moment.\n\n"
            . ($reason !== '' ? "Reason: $reason\n\n" : '')
            . "If you think this is a mistake, or your details have changed, just reply to this email.\n\nND Resources\nOne Medic Ltd, trading as ND Resources\n");
        dir_page('Declined', "<h1>Declined</h1><p>{$h($d['name'])} has been emailed to say the application was not approved.</p>");
    }
    // Take a published listing down, or put it back (for example if a registration lapses)
    if (($action === 'hide' || $action === 'show') && $rec) {
        $rec['status'] = $action === 'hide' ? 'hidden' : 'live';
        dir_listing_save($rec);
        dir_publish();
        dir_page($action === 'hide' ? 'Hidden' : 'Shown', '<h1>' . ($action === 'hide' ? 'Listing hidden' : 'Listing live again') . "</h1><p>{$h($d['name'])}'s listing is " . ($action === 'hide' ? 'no longer shown on the website. Nobody was emailed.' : 'shown on the website again.') . '</p>');
    }
}

$rows = '';
foreach ($d as $k => $v) if ($v !== '') $rows .= '<tr><th>' . $h(ucfirst(str_replace('_', ' ', $k))) . '</th><td>' . nl2br($h($v)) . '</td></tr>';
$hidden = fn($a) => "<input type=hidden name=id value='{$h($id)}'><input type=hidden name=t value='{$h($t)}'><input type=hidden name=action value=$a>";
if ($status !== 'new') {
    $done = "<p class=note>This application was <strong>{$h($status)}</strong> on {$h(dir_nice_date($app['approved'] ?? $app['declined'] ?? $today))}." . (!empty($app['featuredUntil']) ? " Featured free until {$h(dir_nice_date($app['featuredUntil']))}." : '') . "</p>";
    if ($rec) {
        $url = DIR_SITE . "/find-a-clinician/{$rec['id']}/";
        $live = ($rec['status'] ?? '') === 'live';
        $done .= "<p>Listing: <a href='{$h($url)}'>{$h($url)}</a> (" . ($live ? 'live' : 'hidden') . ", shown as " . $h(ucfirst($rec['listing']['tier'] ?? 'basic')) . ")</p>"
            . "<form method=post>" . $hidden($live ? 'hide' : 'show') . "<button class=quiet>" . ($live ? 'Hide this listing' : 'Show this listing again') . "</button></form>";
    } elseif ($status === 'approved') {
        $done .= "<p>This listing has not been published yet.</p><form method=post>" . $hidden('publish') . "<button>Publish listing</button></form>";
    }
} else {
    $done = "<p class=note>" . ($offer ? "Offer used: <strong>{$h($offer['label'])}</strong>. " : '') . "Approving publishes the listing straight away and emails {$h($d['email'])}." . (!$offer && $plan !== 'Basic' ? " It shows as a free Basic listing until they pay for $plan." : '') . "</p>"
      . "<form method=post>" . $hidden('approve') . "<button>Approve and publish {$h($d['name'])}</button></form>"
      . "<form method=post>" . $hidden('decline') . "<details><summary>Decline instead</summary><p><label>Reason (sent to them, optional)<br><textarea name=reason rows=3></textarea></label></p><button class=quiet>Decline and email them</button></details></form>";
}
dir_page('Review application', "<h1>Review: {$h($d['name'])}</h1>"
    . "<p><strong>1. Check the register.</strong> <a class='btn quiet' href='{$h(dir_register_url($d['register']))}' target=_blank rel=noopener>Open the {$h($d['register'])} register</a><br>Look up <strong>{$h($d['regnumber'])}</strong> ({$h($d['name'])}) and check the registration is current with no restrictions.</p>"
    . "<p><strong>2. Decide.</strong></p>$done<table>$rows</table>");
