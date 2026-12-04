<?php
// Training courses: receives the "Training for teams" quote form on /training/#teams.
// Emails the request to hello@ (reply goes to the buyer) and sends the buyer a receipt with the team prices.
// Elina then sends one Stripe invoice and gives each learner access at /learn.php?grant=1.
declare(strict_types=1);
require __DIR__ . '/directory-lib.php';

$wantsJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
function finish(bool $ok, string $message, int $code = 200): void {
    global $wantsJson;
    http_response_code($code);
    header('Cache-Control: no-store');
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $message]);
        exit;
    }
    dir_page('Training for teams', '<h1>' . ($ok ? 'Thank you' : 'Sorry') . '</h1><p>' . htmlspecialchars($message) . "</p><p><a href='/training/#teams'>Back to Training for teams</a></p>", '', "<a href='/training/'>Training courses</a>", "<a href='/training/'>Training courses</a><a href='/training/terms/'>Course terms</a>");
    exit;
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') finish(false, 'Please use the form on the Training courses page.', 405);
if (trim((string)($_POST['website_url'] ?? '')) !== '') finish(true, 'Thank you. We have your request.');

$f = function (string $k, int $max = 300): string {
    $v = $_POST[$k] ?? '';
    if (is_array($v)) $v = implode(', ', array_map('strval', $v));
    return dir_clean(str_replace(["\r", "\n"], ' ', (string)$v), $max);
};
$name = $f('name', 120); $email = $f('email', 200); $org = $f('org', 200);
$learners = (int)$f('learners', 6); $notes = dir_clean((string)($_POST['notes'] ?? ''), 1500);
$courses = $f('courses', 1200);
if ($name === '' || $org === '' || $email === '') finish(false, 'Please fill in your name, email and organisation.', 422);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) finish(false, 'Please check your email address and try again.', 422);
if ($learners < 3 || $learners > 500) finish(false, 'Team prices are for 3 or more learners. For 1 or 2 people, buy each course on its page.', 422);

// Simple flood guard: at most 5 requests an hour from one address
$dir = dir_store() . '/team-requests'; if (!is_dir($dir)) @mkdir($dir, 0700, true);
$ipKey = substr(hash('sha256', (string)($_SERVER['REMOTE_ADDR'] ?? '')), 0, 16);
$recent = array_filter(glob("$dir/*-$ipKey.json") ?: [], fn($x) => filemtime($x) > time() - 3600);
if (count($recent) >= 5) finish(false, 'Thank you, we already have your request. We will reply soon.', 429);

$percent = $learners >= 10 ? 20 : 15;
$id = gmdate('Ymd-His') . '-' . $ipKey;
@file_put_contents("$dir/$id.json", json_encode(compact('name', 'email', 'org', 'learners', 'courses', 'notes', 'percent') + ['at' => gmdate('c')], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));

$text = "New team quote request for training courses.\n\n"
    . "Name: $name\nEmail: $email\nOrganisation: $org\nLearners: $learners\nTeam discount: $percent%\n"
    . "Courses: " . ($courses ?: 'not chosen yet') . "\n\nNotes:\n" . ($notes ?: '(none)') . "\n\n"
    . "Next steps:\n1. Reply to agree the courses and names.\n2. Send one invoice from Stripe (Invoices > Create), with $percent% off the course prices.\n"
    . "3. When it is paid, give each learner their course at " . DIR_SITE . "/learn.php?grant=1\n";
if (!dir_mail(DIR_TO, "Team quote request: $org ($learners learners)", $text, $email)) finish(false, 'Sorry, we could not send your request. Please email hello@neurodivergentresources.co.uk.', 500);

dir_mail($email, 'Your team training request: ND Resources',
    "Hello $name,\n\nThank you for asking about training for $org. We have your request for $learners learners"
    . ($courses ? " (" . $courses . ")" : '') . ".\n\nTeam prices: 3 to 9 learners get 15% off, and 10 or more get 20% off any mix of courses and bundles. "
    . "Your team qualifies for $percent% off.\n\nWe will reply within two working days to confirm the courses and learners, then send one invoice. "
    . "When it is paid, each learner gets an email with their own log-in link and 12 months' access.\n\n"
    . "Course details: " . DIR_SITE . "/training/\nCourse terms: " . DIR_SITE . "/training/terms/\n\nND Resources\nhello@neurodivergentresources.co.uk\n");

finish(true, "Thank you. We have your request for $learners learners ($percent% team discount) and have emailed a copy to $email. We will reply within two working days.");
