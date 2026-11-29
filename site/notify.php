<?php
// Find a clinician: daily reminders for free Featured offers that are ending.
// Run once a day (the deploy workflow calls it). Safe to call more often: each email is sent only once.
// Emails the listing owner 14 days and 3 days before Featured ends, and on the day it moves to Basic.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

$listings = json_decode((string)@file_get_contents(__DIR__ . '/clinicians.json'), true)['listings'] ?? [];
$sentFile = dir_store() . '/reminders-sent.txt';
$sent = is_file($sentFile) ? array_flip(file($sentFile, FILE_IGNORE_NEW_LINES)) : [];
$today = new DateTimeImmutable('today', new DateTimeZone('Europe/London'));
$renew = DIR_SITE . '/find-a-clinician/list-your-practice/';
$count = 0;

foreach ($listings as $l) {
    if (empty($l['featuredUntil']) || empty($l['applicationId']) || !empty($l['sample'])) continue;
    $app = dir_load((string)$l['applicationId']);
    if (!$app || empty($app['data']['email'])) continue;
    $end = new DateTimeImmutable($l['featuredUntil'], new DateTimeZone('Europe/London'));
    $days = (int)$today->diff($end)->format('%r%a');
    $stage = $days <= 0 ? 'ended' : ($days <= 3 ? '3' : ($days <= 14 ? '14' : ''));
    $key = $l['applicationId'] . '|' . $l['featuredUntil'] . '|' . $stage;
    if ($stage === '' || isset($sent[$key])) continue;

    $first = preg_replace('/[\r\n]+/', ' ', (string)$l['name']);
    $date = dir_nice_date($l['featuredUntil']);
    if ($stage === 'ended') {
        $subject = 'Your free Featured listing has ended';
        $body = "Dear $first,\n\nYour free Featured listing in Find a clinician ended on $date. Your listing is still live, now as a free Basic listing.\n\n"
            . "To go back to Featured (£35 a month, or £378 a year) or choose Standard (£15 a month), just reply to this email and we will send you a secure payment link.\n\nPlans: $renew\n\n";
    } else {
        $subject = "Your free Featured listing ends on $date";
        $body = "Dear $first,\n\nYour free Featured listing in Find a clinician ends on $date ($days days from now).\n\n"
            . "After that it moves to a free Basic listing: your name, profession, register check, where you work and a link to your website stay live, but your photo, bio, contact details and top placement are removed.\n\n"
            . "To keep Featured (£35 a month, or £378 a year, saving 10%), just reply to this email and we will send you a secure payment link.\n\nPlans: $renew\n\n";
    }
    $body .= "ND Resources\nOne Medic Ltd, trading as ND Resources\n";
    if (dir_mail($app['data']['email'], $subject, $body)) {
        @file_put_contents($sentFile, $key . "\n", FILE_APPEND);
        $sent[$key] = 1;
        $count++;
        if ($stage === 'ended') dir_mail(DIR_TO, "Featured offer ended: {$l['name']}", "{$l['name']}'s free Featured listing ended on $date. The website now shows them as Basic automatically. They have been emailed how to renew.\n");
    }
}
echo "Reminders sent: $count\n";
