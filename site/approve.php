<?php
// Find a clinician: one-click review of an application, from the link in the application email.
// Opening the link only shows the application; approving or declining needs a button press,
// so email scanners that open links can't approve anyone by accident.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';

$id = (string)($_REQUEST['id'] ?? '');
$t = (string)($_REQUEST['t'] ?? '');
$app = dir_load($id);
if (!$app || !hash_equals(dir_token($id), $t)) { http_response_code(404); dir_page('Not found', '<h1>Link not valid</h1><p>This approval link is wrong or has expired.</p>'); }

$d = $app['data'];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
$offer = $app['offer'] ?? null;
$plan = $offer ? $offer['tier'] : preg_replace('/\s*\(.*$/', '', $d['tier']);
$first = preg_replace('/[\r\n]+/', ' ', $d['name']);
$today = (new DateTimeImmutable('now', new DateTimeZone('Europe/London')))->format('Y-m-d');

if ($_SERVER['REQUEST_METHOD'] === 'POST' && ($app['status'] ?? 'new') === 'new') {
    $action = $_POST['action'] ?? '';
    if ($action === 'approve') {
        $app['status'] = 'approved';
        $app['approved'] = $today;
        $app['plan'] = $plan;
        if ($offer && ($offer['months'] ?? 0) > 0) $app['featuredUntil'] = dir_add_months($today, (int)$offer['months']);
        dir_save($id, $app);

        if (!empty($app['featuredUntil'])) {
            $money = "Your Featured listing is free until " . dir_nice_date($app['featuredUntil']) . ". After that it moves to a free Basic listing, unless you choose to renew Featured. We will email you 14 days and 3 days before it ends, with how to renew.";
        } elseif ($offer) {
            $money = "Your $plan listing is free, with no end date.";
        } elseif ($plan === 'Basic') {
            $money = "Your Basic listing is free.";
        } elseif (!empty(DIR_PAY_LINKS[$plan])) {
            $money = "To start your $plan listing, please pay securely here: " . DIR_PAY_LINKS[$plan];
        } else {
            $money = "We will email you a secure payment link for your $plan plan separately.";
        }
        dir_mail($d['email'], 'You are approved: Find a clinician',
            "Dear $first,\n\nGood news: we have checked your registration ({$d['register']} {$d['regnumber']}) and approved your listing in Find a clinician on ND Resources.\n\n"
            . "$money\n\nYour listing will be live within 1 working day at " . DIR_SITE . "/find-a-clinician/\n\n"
            . "To change your details at any time, just reply to this email.\n\nND Resources\nOne Medic Ltd, trading as ND Resources\n");

        // Tell hello@ what to publish (the private email stays in the application record, not on the site)
        $listing = ['applicationId' => $id, 'tier' => strtolower($plan), 'name' => $d['name'], 'title' => $d['title'], 'profession' => $d['profession'],
            'register' => ['body' => $d['register'], 'number' => $d['regnumber'], 'url' => ''], 'checked' => (new DateTimeImmutable($today))->format('F Y')];
        if (!empty($app['featuredUntil'])) $listing['featuredUntil'] = $app['featuredUntil'];
        dir_mail(DIR_TO, "Approved: {$d['name']} ($plan) - ready to publish",
            "You approved {$d['name']} ($plan" . (!empty($app['featuredUntil']) ? ", Featured free until " . dir_nice_date($app['featuredUntil']) : '') . ").\n"
            . "They have been emailed. Forward this email to Claude in the ND Resources project to publish the listing.\n\nReference: $id\n\n"
            . json_encode($listing, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n");
        dir_page('Approved', "<h1>Approved</h1><p>{$h($d['name'])} has been emailed to say they are approved." . (!empty($app['featuredUntil']) ? " Their Featured listing is free until " . $h(dir_nice_date($app['featuredUntil'])) . '.' : '') . "</p><p>We have also emailed you the details to publish the listing.</p>");
    }
    if ($action === 'decline') {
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
}

$rows = '';
foreach ($d as $k => $v) if ($v !== '') $rows .= '<tr><th>' . $h(ucfirst(str_replace('_', ' ', $k))) . '</th><td>' . nl2br($h($v)) . '</td></tr>';
$status = $app['status'] ?? 'new';
$done = $status !== 'new'
    ? "<p class=note>This application was <strong>{$h($status)}</strong> on {$h(dir_nice_date($app['approved'] ?? $app['declined'] ?? $today))}." . (!empty($app['featuredUntil']) ? " Featured free until {$h(dir_nice_date($app['featuredUntil']))}." : '') . "</p>"
    : "<p class=note>" . ($offer ? "Offer used: <strong>{$h($offer['label'])}</strong>. " : '') . "Approving emails {$h($d['email'])} straight away.</p>"
      . "<form method=post><input type=hidden name=id value='{$h($id)}'><input type=hidden name=t value='{$h($t)}'><input type=hidden name=action value=approve><button>Approve {$h($d['name'])}</button></form>"
      . "<form method=post><input type=hidden name=id value='{$h($id)}'><input type=hidden name=t value='{$h($t)}'><input type=hidden name=action value=decline><details><summary>Decline instead</summary><p><label>Reason (sent to them, optional)<br><textarea name=reason rows=3></textarea></label></p><button class=quiet>Decline and email them</button></details></form>";
dir_page('Review application', "<h1>Review: {$h($d['name'])}</h1>"
    . "<p><strong>1. Check the register.</strong> <a class='btn quiet' href='{$h(dir_register_url($d['register']))}' target=_blank rel=noopener>Open the {$h($d['register'])} register</a><br>Look up <strong>{$h($d['regnumber'])}</strong> ({$h($d['name'])}) and check the registration is current with no restrictions.</p>"
    . "<p><strong>2. Decide.</strong></p>$done<table>$rows</table>");
