<?php
// Find a clinician: Stripe tells this page when a clinician pays, changes plan or cancels.
// The payment links carry ?client_reference_id=<listing id>, so a finished checkout names its listing.
// Events for anything else in the Stripe account (other websites, other products) are ignored.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');

function done(int $code, string $msg): void { http_response_code($code); echo $msg, "\n"; exit; }

$body = (string)file_get_contents('php://input');
$secret = dir_stripe_secret();
if ($secret === '') done(503, 'Webhook secret not set yet');

// Check the Stripe-Signature header (t=timestamp, v1=HMAC-SHA256 of "timestamp.body")
$sig = (string)($_SERVER['HTTP_STRIPE_SIGNATURE'] ?? '');
$ts = 0; $v1 = [];
foreach (explode(',', $sig) as $part) {
    [$k, $v] = array_pad(explode('=', trim($part), 2), 2, '');
    if ($k === 't') $ts = (int)$v;
    if ($k === 'v1') $v1[] = $v;
}
$expected = hash_hmac('sha256', $ts . '.' . $body, $secret);
$ok = false;
foreach ($v1 as $s) if (hash_equals($expected, $s)) $ok = true;
if (!$ok || abs(time() - $ts) > 600) done(400, 'Bad signature');

$event = json_decode($body, true);
$type = $event['type'] ?? '';
$obj = $event['data']['object'] ?? [];

function by_subscription(string $sub): ?array {
    if ($sub === '') return null;
    foreach (dir_listings_all() as $r) if (($r['stripe']['subscription'] ?? '') === $sub) return $r;
    return null;
}
function set_tier(array &$rec, string $tier): void {
    $rec['listing']['tier'] = $tier;
    if ($tier !== 'featured' || !empty($rec['stripe']['active'])) unset($rec['listing']['featuredUntil']);
}
function first_name(array $rec): string { return preg_replace('/[\r\n]+/', ' ', (string)$rec['listing']['name']); }
function sign_off(): string { return "\nND Resources\nOne Medic Ltd, trading as ND Resources\n"; }

// ---- Printable packs: payment links carry metadata nd_pack=<pack id> (copied onto the checkout session) ----
if ($type === 'checkout.session.completed' && !empty($obj['metadata']['nd_pack'])) {
    require_once __DIR__ . '/downloads-lib.php';
    $packId = (string)$obj['metadata']['nd_pack'];
    $session = (string)($obj['id'] ?? '');
    $pack = dl_pack($packId);
    $email = (string)($obj['customer_details']['email'] ?? ($obj['customer_email'] ?? ''));
    $paid = (int)($obj['amount_total'] ?? 0);
    if (!$pack || $session === '') {
        dir_mail(DIR_TO, 'Check printable order', "Stripe reported a printable pack payment for \"$packId\" that this website doesn't recognise (session $session, " . dl_money($paid) . ", $email). Please check it in Stripe.\n");
        done(200, 'Unknown pack');
    }
    // Paid less than the price (a link edited by hand, for example): don't deliver, tell the owner
    if (($obj['payment_status'] ?? '') !== 'paid' || ($paid < (int)$pack['price'] && empty($obj['total_details']['amount_discount']))) {
        dir_mail(DIR_TO, "Check printable order: {$pack['title']}", "A payment for {$pack['title']} came through as " . dl_money($paid) . " (status " . ($obj['payment_status'] ?? '?') . "), not " . dl_money((int)$pack['price']) . ". The download was NOT sent. Session $session, buyer $email. Please check it in Stripe.\n");
        done(200, 'Amount or status does not match');
    }
    $key = dl_order_key($session);
    $of = dl_store('orders') . "/$key.json";
    if (is_file($of)) done(200, 'Order already saved');
    dl_write($of, ['pack' => $packId, 'email' => $email, 'paid' => $paid, 'session' => $session, 'created' => date('c'), 'downloads' => new stdClass()]);
    $link = dl_order_link($key);
    $titles = array_map(fn($p) => $p['title'], dl_pack_files($pack));
    $list = implode("\n", array_map(fn($t) => "- $t", $titles));
    if ($email !== '') {
        $text = "Hello,\n\nThank you for buying {$pack['title']} from ND Resources (" . dl_money($paid) . ").\n\nDownload your " . (count($titles) > 1 ? 'packs' : 'pack') . " here:\n$link\n\n$list\n\n"
              . "Keep this email: the link works on any device, so you can download again later. Print as many copies as you need for your own family, classroom or clinic, but please don't share the file itself.\n\n"
              . "You asked for the download straight away when you paid, so the 14-day cancellation period for digital content does not apply once the download has started. If a file is faulty or doesn't download, reply to this email and we will put it right.\n\n"
              . "Stripe sends your receipt separately.\n\nWarm wishes,\nND Resources\nOne Medic Ltd, trading as ND Resources\n";
        $html = dl_email_html('<p style="margin:0 0 12px">Hello,</p><p style="margin:0 0 12px">Thank you for buying <strong>' . htmlspecialchars($pack['title']) . '</strong> from ND Resources (' . dl_money($paid) . ').</p>'
              . dl_button($link, count($titles) > 1 ? 'Download your packs' : 'Download your pack')
              . '<ul style="padding-left:20px;margin:0 0 12px">' . implode('', array_map(fn($t) => '<li>' . htmlspecialchars($t) . '</li>', $titles)) . '</ul>'
              . '<p style="margin:0 0 12px">Keep this email: the link works on any device, so you can download again later. Print as many copies as you need for your own family, classroom or clinic, but please don’t share the file itself.</p>'
              . '<p style="margin:0 0 12px;font-size:14px;color:#55626a">You asked for the download straight away when you paid, so the 14-day cancellation period for digital content does not apply once the download has started. If a file is faulty or doesn’t download, reply to this email and we will put it right. Stripe sends your receipt separately.</p>'
              . '<p style="margin:0">Warm wishes,<br>ND Resources</p>');
        dl_mail($email, "Your download: {$pack['title']}", $text, $html);
    }
    dir_mail(DIR_TO, "Sold: {$pack['title']} (" . dl_money($paid) . ")", "Someone bought {$pack['title']} for " . dl_money($paid) . ". Buyer: $email\nTheir download link (if they ask for it again): $link\n");
    done(200, 'Pack order saved');
}

// Training courses: the course payment links carry ?client_reference_id=cpd-<course or bundle id>
if ($type === 'checkout.session.completed' && strpos((string)($obj['client_reference_id'] ?? ''), 'cpd-') === 0) {
    require_once __DIR__ . '/course-lib.php';
    $ref = substr((string)$obj['client_reference_id'], 4);
    $un = cpd_unlocks($ref);
    $email = strtolower(trim((string)($obj['customer_details']['email'] ?? $obj['customer_email'] ?? '')));
    $paid = (int)($obj['amount_total'] ?? -1);
    $session = preg_replace('/[^A-Za-z0-9_]/', '', (string)($obj['id'] ?? ''));
    if (!$un || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
        dir_mail(DIR_TO, 'Check course payment', "Stripe sent a training course payment we couldn't match (reference cpd-$ref, email $email, " . number_format($paid / 100, 2) . " GBP, session $session). Nobody was given access. Give access by hand at " . DIR_SITE . "/learn.php?grant=1\n");
        done(200, 'Unknown CPD purchase');
    }
    // Stripe can send the same event twice: only act once per checkout
    $flag = cpd_sub('payments') . '/' . ($session ?: hash('sha256', $body));
    if (is_file($flag)) done(200, 'Already done');
    @file_put_contents($flag, json_encode(['ref' => $ref, 'email' => $email, 'paid' => $paid, 'at' => gmdate('c')]));
    // A discount code can lower the price, so only flag payments above zero that are lower than expected
    if ($paid >= 0 && $paid < $un['price'] * 100 && empty($obj['total_details']['amount_discount'])) {
        dir_mail(DIR_TO, "Check course payment: $email", "$email paid " . number_format($paid / 100, 2) . " GBP for {$un['title']} (price £{$un['price']}). Access was given anyway; check it in Stripe.\n");
    }
    cpd_grant($email, $un['courses'], 'stripe ' . $session);
    $name = trim((string)($obj['customer_details']['name'] ?? ''));
    dir_mail($email, "Your course is ready: {$un['title']}",
        "Dear " . ($name !== '' ? preg_replace('/[\r\n]+/', ' ', $name) : 'colleague') . ",\n\nThank you for buying {$un['title']}. You have 12 months' access.\n\n"
        . "Start here (this link works for 7 days):\n" . cpd_login_link($email, 7 * 1440) . "\n\n"
        . "Any time after that, log in at " . DIR_SITE . "/learn.php with this email address and we'll send you a new link.\n\n"
        . "Work through the lessons at your own pace, write a short reflection after each one, then take the quiz. When you pass, you can download your CPD certificate and reflective log.\n\n"
        . "Questions or a problem? Just reply to this email.\n" . sign_off());
    dir_mail(DIR_TO, "Course sold: {$un['title']} (£" . number_format($paid / 100, 2) . ")", "$email bought {$un['title']}. They have been emailed a log-in link.\n");
    done(200, 'CPD access given');
}

if ($type === 'checkout.session.completed') {
    $rec = dir_listing_load((string)($obj['client_reference_id'] ?? ''));
    if (!$rec) done(200, 'Not a directory payment');
    $paid = dir_plan_from_amount((int)($obj['amount_total'] ?? -1));
    if (!$paid) {
        dir_mail(DIR_TO, "Check payment: {$rec['listing']['name']}", "Stripe says {$rec['listing']['name']} paid " . number_format(((int)($obj['amount_total'] ?? 0)) / 100, 2) . " GBP, which doesn't match a directory plan. Their listing was not changed. Please check it in Stripe.\n");
        done(200, 'Unknown amount');
    }
    [$plan, $billing] = $paid;
    $rec['stripe'] = ['customer' => (string)($obj['customer'] ?? ''), 'subscription' => (string)($obj['subscription'] ?? ''), 'plan' => $plan, 'billing' => $billing, 'active' => true, 'since' => gmdate('Y-m-d')];
    set_tier($rec, strtolower($plan));
    dir_listing_save($rec);
    dir_publish();
    $url = DIR_SITE . "/find-a-clinician/{$rec['id']}/";
    dir_mail($rec['email'], "Your $plan listing is live: Find a clinician",
        "Dear " . first_name($rec) . ",\n\nThank you for your payment. Your listing now shows as $plan: $url\n\n"
        . "To change your details, log in at " . DIR_SITE . "/account.php\n"
        . (DIR_PORTAL_LINK ? "To change your card, see receipts or cancel, use Stripe's billing page: " . DIR_PORTAL_LINK . "\n" : '') . sign_off());
    dir_mail(DIR_TO, "Paid: {$rec['listing']['name']} ($plan, $billing)", "{$rec['listing']['name']} paid for $plan ($billing). Their listing now shows as $plan: $url\n");
    done(200, 'Listing upgraded');
}

if ($type === 'customer.subscription.updated' || $type === 'customer.subscription.deleted') {
    $rec = by_subscription((string)($obj['id'] ?? ''));
    if (!$rec) done(200, 'Not a directory subscription');
    $status = (string)($obj['status'] ?? '');
    $url = DIR_SITE . "/find-a-clinician/{$rec['id']}/";
    if ($type === 'customer.subscription.deleted' || in_array($status, ['canceled', 'unpaid', 'incomplete_expired'], true)) {
        if (empty($rec['stripe']['active'])) done(200, 'Already ended');
        $rec['stripe']['active'] = false;
        $rec['stripe']['ended'] = gmdate('Y-m-d');
        set_tier($rec, 'basic');
        dir_listing_save($rec);
        dir_publish();
        dir_mail($rec['email'], 'Your paid listing has ended: Find a clinician',
            "Dear " . first_name($rec) . ",\n\nYour {$rec['stripe']['plan']} plan has ended. Your listing is still live as a free Basic listing: $url\n\n"
            . "To go back to a paid plan, see " . DIR_SITE . "/find-a-clinician/list-your-practice/ or just reply to this email.\n" . sign_off());
        dir_mail(DIR_TO, "Subscription ended: {$rec['listing']['name']}", "{$rec['listing']['name']}'s {$rec['stripe']['plan']} subscription ended. Their listing now shows as Basic automatically: $url\n");
        done(200, 'Listing moved to Basic');
    }
    if (in_array($status, ['active', 'trialing'], true)) {
        $item = $obj['items']['data'][0]['price'] ?? [];
        $paid = dir_plan_from_amount((int)($item['unit_amount'] ?? -1));
        if ($paid && ($paid[0] !== ($rec['stripe']['plan'] ?? '') || empty($rec['stripe']['active']))) {
            [$plan, $billing] = $paid;
            $rec['stripe'] = array_merge($rec['stripe'], ['plan' => $plan, 'billing' => $billing, 'active' => true]);
            set_tier($rec, strtolower($plan));
            dir_listing_save($rec);
            dir_publish();
            dir_mail(DIR_TO, "Plan changed: {$rec['listing']['name']} ($plan)", "{$rec['listing']['name']} is now on $plan ($billing): $url\n");
            done(200, 'Plan updated');
        }
    }
    done(200, 'No change');
}

if ($type === 'invoice.payment_failed') {
    $sub = (string)($obj['subscription'] ?? ($obj['parent']['subscription_details']['subscription'] ?? ''));
    $rec = by_subscription($sub);
    if (!$rec) done(200, 'Not a directory subscription');
    // A kind note to the clinician too, with the link to update their card (once per invoice)
    $inv = preg_replace('/[^A-Za-z0-9_]/', '', (string)($obj['id'] ?? ''));
    $flag = dir_store() . '/payment-failed-' . $inv;
    if ($inv !== '' && !is_file($flag)) {
        @touch($flag);
        dir_mail($rec['email'], 'Your Find a clinician payment did not go through',
            "Dear " . first_name($rec) . ",\n\nWe couldn't take the payment for your {$rec['stripe']['plan']} listing. This is often an expired or replaced card.\n\n"
            . "Stripe will try again over the next few days. To update your card now, use Stripe's billing page: " . DIR_PORTAL_LINK . "\n\n"
            . "If the payment can't be taken, your listing stays live as a free Basic listing, and you can switch back any time.\n" . sign_off());
    }
    dir_mail(DIR_TO, "Payment failed: {$rec['listing']['name']}", "A payment for {$rec['listing']['name']}'s {$rec['stripe']['plan']} listing failed. Stripe will retry and email them. If it keeps failing, Stripe cancels the subscription and the listing moves to Basic automatically. Nothing to do unless you want to contact them.\n");
    done(200, 'Noted');
}

done(200, 'Ignored');
