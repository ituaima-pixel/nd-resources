<?php
// Find a clinician: daily reminders for free Featured offers that are ending.
// Run once a day (the deploy workflow calls it). Safe to call more often: each email is sent only once.
// Emails the listing owner 14 days and 3 days before Featured ends, and on the day it moves to Basic.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

$sentFile = dir_store() . '/reminders-sent.txt';
$sent = is_file($sentFile) ? array_flip(file($sentFile, FILE_IGNORE_NEW_LINES)) : [];
$today = new DateTimeImmutable('today', new DateTimeZone('Europe/London'));
$count = 0;
$changed = false;

foreach (dir_listings_all() as $rec) {
    $l = $rec['listing'] ?? [];
    if (empty($l['featuredUntil']) || !empty($rec['stripe']['active']) || ($rec['status'] ?? '') !== 'live') continue;
    $end = new DateTimeImmutable($l['featuredUntil'], new DateTimeZone('Europe/London'));
    $days = (int)$today->diff($end)->format('%r%a');
    $stage = $days <= 0 ? 'ended' : ($days <= 3 ? '3' : ($days <= 14 ? '14' : ''));
    $key = $rec['id'] . '|' . $l['featuredUntil'] . '|' . $stage;
    if ($stage === '') continue;
    $date = dir_nice_date($l['featuredUntil']);
    if ($stage === 'ended') {
        // The free offer is over: show the listing as Basic from now on
        $rec['listing']['tier'] = 'basic';
        $rec['listing']['offerEnded'] = $l['featuredUntil'];
        unset($rec['listing']['featuredUntil']);
        dir_listing_save($rec);
        $changed = true;
    }
    if (isset($sent[$key])) continue;

    $first = preg_replace('/[\r\n]+/', ' ', (string)$l['name']);
    $m = dir_pay_link('Featured', 'Monthly', $rec['id'], $rec['email']);
    $y = dir_pay_link('Featured', 'Yearly', $rec['id'], $rec['email']);
    $s = dir_pay_link('Standard', 'Monthly', $rec['id'], $rec['email']);
    $links = $m ? "Featured, £35 a month: $m\nFeatured, £378 a year (save 10%): $y\nStandard, £15 a month: $s\n\nYour listing switches over automatically as soon as you pay." : "Just reply to this email and we will send you a secure payment link.";
    if ($stage === 'ended') {
        $subject = 'Your free Featured listing has ended';
        $body = "Dear $first,\n\nYour free Featured listing in Find a clinician ended on $date. Your listing is still live, now as a free Basic listing.\n\nTo go back to Featured, or choose Standard:\n$links\n\n";
    } else {
        $subject = "Your free Featured listing ends on $date";
        $body = "Dear $first,\n\nYour free Featured listing in Find a clinician ends on $date ($days days from now).\n\n"
            . "After that it moves to a free Basic listing: your name, profession, register check, where you work and a link to your website stay live, but your photo, bio, contact details and top placement are removed.\n\n"
            . "To keep Featured:\n$links\n\n";
    }
    $body .= "ND Resources\nOne Medic Ltd, trading as ND Resources\n";
    if (dir_mail($rec['email'], $subject, $body)) {
        @file_put_contents($sentFile, $key . "\n", FILE_APPEND);
        $sent[$key] = 1;
        $count++;
        if ($stage === 'ended') dir_mail(DIR_TO, "Featured offer ended: {$l['name']}", "{$l['name']}'s free Featured listing ended on $date. The website now shows them as Basic automatically. They have been emailed how to renew.\n");
    }
}

// ---- Directory upkeep (added 3 Dec 2026) ----
// Each email goes once: its key is saved in reminders-sent.txt.
function once(string $key, string $to, string $subject, string $body): bool {
    global $sent, $sentFile, $count;
    if (isset($sent[$key])) return false;
    if (!dir_mail($to, $subject, $body . "ND Resources\nOne Medic Ltd, trading as ND Resources\n")) return false;
    @file_put_contents($sentFile, $key . "\n", FILE_APPEND);
    $sent[$key] = 1;
    $count++;
    return true;
}
$due = [];   // registration rechecks for the owner
foreach (dir_listings_all() as $rec) {
    if (($rec['status'] ?? '') !== 'live' || empty($rec['created'])) continue;
    $l = $rec['listing'] ?? [];
    $first = preg_replace('/[\r\n]+/', ' ', (string)($l['name'] ?? ''));
    $url = DIR_SITE . "/find-a-clinician/{$rec['id']}/";
    $age = (int)(new DateTimeImmutable(substr($rec['created'], 0, 10)))->diff($today)->format('%a');
    $plan = $rec['plan'] ?? 'Basic';
    $stripe = $rec['stripe'] ?? [];

    // 1. Approved for a paid plan but never paid: two friendly nudges, 7 and 21 days after approval
    if (isset(DIR_PRICES[$plan]) && empty($stripe) && empty($l['featuredUntil']) && empty($l['offerEnded']) && ($l['tier'] ?? 'basic') === 'basic') {
        foreach ([7, 21] as $n) {
            if ($age >= $n && $age < $n + 7 && ($pay = dir_pay_text($plan, $rec['billing'] ?? 'Monthly', $rec['id'], $rec['email']))) {
                once("{$rec['id']}|unpaid|$n", $rec['email'], "Finish setting up your $plan listing",
                    "Dear $first,\n\nYour listing in Find a clinician is live as a free Basic listing: $url\n\n"
                    . "You chose the $plan plan, which adds your photo, bio, contact details and higher placement. It switches on as soon as you pay:\n$pay\n\n"
                    . "Happy to stay on Basic? Then there is nothing to do, and we won't remind you again" . ($n === 21 ? '' : ' after one more note') . ".\n\n");
            }
        }
    }

    // 2. Yearly plans: a heads-up 14 days before Stripe renews (renewal = the anniversary of the first payment)
    if (!empty($stripe['active']) && ($stripe['billing'] ?? '') === 'Yearly' && !empty($stripe['since'])) {
        $since = new DateTimeImmutable($stripe['since'], new DateTimeZone('Europe/London'));
        $years = max(1, (int)$since->diff($today)->format('%y') + 1);
        $renew = $since->modify("+$years years");
        $left = (int)$today->diff($renew)->format('%r%a');
        if ($left >= 0 && $left <= 14) {
            $price = number_format(DIR_PRICES[$stripe['plan']][1] / 100, 0);
            once("{$rec['id']}|renew|" . $renew->format('Y-m-d'), $rec['email'], "Your yearly listing renews on " . dir_nice_date($renew->format('Y-m-d')),
                "Dear $first,\n\nThis is a reminder that your yearly {$stripe['plan']} listing in Find a clinician renews on " . dir_nice_date($renew->format('Y-m-d')) . " for £$price. Stripe takes the payment automatically, so there is nothing to do if you would like to stay listed.\n\n"
                . "Your listing: $url\nTo change your card or plan, or to cancel before it renews: " . DIR_PORTAL_LINK . "\n\n");
        }
    }

    // 3. Once a year, ask the clinician to check their details are still right
    if ($age >= 365 && $age % 365 < 7) {
        $yr = intdiv($age, 365);
        once("{$rec['id']}|details|$yr", $rec['email'], 'Are your Find a clinician details still right?',
            "Dear $first,\n\nIt's been " . ($yr === 1 ? 'a year' : "$yr years") . " since your listing went live in Find a clinician: $url\n\n"
            . "Please take a minute to check that your services, fees, waiting time and contact details are still right. Log in with your email (no password needed) at " . DIR_SITE . "/account.php\n\nIf you no longer want to be listed, just reply and we will remove it.\n\n");
    }

    // 4. Registration checked more than 11 months ago: remind the owner to recheck (one email lists them all)
    $checked = !empty($l['checked']) ? DateTimeImmutable::createFromFormat('!F Y', $l['checked'], new DateTimeZone('Europe/London')) : false;
    if ($checked && $checked->modify('+11 months') <= $today) $due[] = $rec;
}
if ($due) {
    $lines = '';
    foreach ($due as $rec) {
        $l = $rec['listing'];
        $app = dir_load((string)($rec['app'] ?? ''));
        $reg = $app ? trim(($app['data']['register'] ?? '') . ' ' . ($app['data']['regnumber'] ?? '')) : ($l['register'] ?? '');
        $lines .= "- {$l['name']} ({$l['profession']}), last checked {$l['checked']}. Register: $reg " . ($app ? dir_register_url($app['data']['register'] ?? '') : '') . "\n";
    }
    once('recheck|' . $today->format('Y-m'), DIR_TO, 'Directory: ' . count($due) . ' registration check' . (count($due) === 1 ? '' : 's') . ' due',
        "These Find a clinician listings were last checked against their register 11 or more months ago. Please check each one is still registered:\n\n$lines\n"
        . "If someone is no longer registered, use Hide on their review page (the link in their original application email). To record a new check, tell Claude in the project, which updates the \"checked\" month.\n\n");
}

if ($changed) dir_publish();
echo "Reminders sent: $count\n";
