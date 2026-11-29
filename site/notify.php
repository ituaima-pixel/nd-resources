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
if ($changed) dir_publish();
echo "Reminders sent: $count\n";
