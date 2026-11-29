<?php
// Find a clinician: receives the "List your practice" application form and emails it to hello@.
// A copy of each application is also saved outside the public web folder, in case an email goes missing.
// Answers JSON to the page's script, or shows a short page if JavaScript is off.

declare(strict_types=1);

const TO = 'hello@neurodivergentresources.co.uk';
const FROM = 'ND Resources website <noreply@neurodivergentresources.co.uk>';
// Discount codes: code => what it gives. Checked here only, never shown on the website.
const CODES = [
    'FEATURED-ZJ6H85' => 'Featured plan free (owner code)',
];
const MAX_FILE = 5 * 1024 * 1024;
const FILE_TYPES = ['application/pdf' => 'pdf', 'image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];

$wantsJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function finish(bool $ok, string $message, int $code = 200): void {
    global $wantsJson;
    http_response_code($code);
    header('Cache-Control: no-store');
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $message]);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        $m = htmlspecialchars($message, ENT_QUOTES);
        echo "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content=noindex><title>Application</title>"
           . "<body style='font-family:Verdana,sans-serif;max-width:40rem;margin:3rem auto;padding:0 16px;line-height:1.6'><h1>" . ($ok ? 'Thank you' : 'Sorry') . "</h1><p>$m</p>"
           . "<p><a href='/find-a-clinician/list-your-practice/'>Back to List your practice</a></p></body>";
    }
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') finish(false, 'Please use the form on the List your practice page.', 405);

// Bots fill in the hidden "website_url" field; people never see it
if (trim((string)($_POST['website_url'] ?? '')) !== '') finish(true, 'Thank you. We have your application.');

function field(string $name, int $max = 300): string {
    $v = $_POST[$name] ?? '';
    if (is_array($v)) $v = implode(', ', array_map('strval', $v));
    $v = trim(str_replace("\0", '', (string)$v));
    return mb_substr($v, 0, $max);
}

$labels = [
    'name' => 'Name', 'title' => 'Job title', 'profession' => 'Profession', 'register' => 'Register',
    'regnumber' => 'Registration number', 'tier' => 'Plan', 'billing' => 'Billing', 'conditions' => 'Conditions',
    'services' => 'Services', 'ages' => 'Age groups', 'online' => 'Works online', 'towns' => 'Towns and regions',
    'fees' => 'Fees from', 'waiting' => 'Waiting time', 'funding' => 'Funding', 'rtc' => 'Right to Choose contract',
    'languages' => 'Languages', 'website' => 'Website', 'code' => 'Discount code', 'email' => 'Email (private, for us)', 'public_email' => 'Public email',
    'phone' => 'Public phone', 'bio' => 'Bio', 'notes' => 'Anything else',
];
$data = [];
foreach ($labels as $k => $label) $data[$k] = field($k, in_array($k, ['bio', 'notes'], true) ? 2000 : 400);

foreach (['name', 'profession', 'register', 'regnumber', 'tier', 'email'] as $req) {
    if ($data[$req] === '') finish(false, 'Please fill in all the required fields and try again.', 422);
}
$codeNote = '';
if ($data['code'] !== '') {
    $c = strtoupper(preg_replace('/\s+/', '', $data['code']));
    if (!isset(CODES[$c])) finish(false, 'Sorry, that discount code is not valid. Check it, or leave the box empty.', 422);
    $data['code'] = $c . ' (' . CODES[$c] . ')';
    $codeNote = CODES[$c];
}
if (!filter_var($data['email'], FILTER_VALIDATE_EMAIL)) finish(false, 'Please check your email address and try again.', 422);
if (empty($_POST['agree'])) finish(false, 'Please tick the box to agree to the directory terms.', 422);

// Optional files: insurance certificate and photo
$files = [];
foreach (['insurance' => 'Insurance certificate', 'photo' => 'Photo'] as $key => $label) {
    $f = $_FILES[$key] ?? null;
    if (!$f || ($f['error'] ?? UPLOAD_ERR_NO_FILE) === UPLOAD_ERR_NO_FILE) continue;
    if ($f['error'] !== UPLOAD_ERR_OK || $f['size'] > MAX_FILE) finish(false, "$label: please send a file under 5 MB.", 422);
    $type = (new finfo(FILEINFO_MIME_TYPE))->file($f['tmp_name']) ?: '';
    if (!isset(FILE_TYPES[$type])) finish(false, "$label: please send a PDF, JPG, PNG or WebP file.", 422);
    $files[] = ['label' => $label, 'name' => $key . '.' . FILE_TYPES[$type], 'type' => $type, 'body' => file_get_contents($f['tmp_name'])];
}

$when = gmdate('Y-m-d H:i') . ' UTC';
$text = "New Find a clinician application ($when)\n" . ($codeNote ? "DISCOUNT CODE USED: $codeNote. No payment needed.\n" : '') . "\n";
foreach ($labels as $k => $label) if ($data[$k] !== '') $text .= "$label: {$data[$k]}\n";
$text .= "\nFiles attached: " . ($files ? implode(', ', array_column($files, 'label')) : 'none') . "\n";
$text .= "\nNext: check the register entry, then reply to this email with the Stripe payment link for their plan (Basic is free).\n";

// Save a copy outside public_html (one folder up), so nothing is lost if an email fails
$saved = false;
$dir = dirname(__DIR__) . '/directory-applications';
if (is_dir($dir) || @mkdir($dir, 0700, true)) {
    $id = gmdate('Ymd-His') . '-' . bin2hex(random_bytes(3));
    $saved = @file_put_contents("$dir/$id.txt", $text) !== false;
    foreach ($files as $f) @file_put_contents("$dir/$id-{$f['name']}", $f['body']);
}

$cleanName = preg_replace('/[\r\n"<>]+/', ' ', $data['name']);
$subject = '=?UTF-8?B?' . base64_encode('Directory application: ' . $cleanName . ' (' . ($codeNote ?: $data['tier']) . ')') . '?=';
$boundary = 'nd' . bin2hex(random_bytes(12));
$headers = "From: " . FROM . "\r\nReply-To: " . $data['email'] . "\r\nMIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$boundary\"";
$body = "--$boundary\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($text)) ;
foreach ($files as $f) {
    $body .= "--$boundary\r\nContent-Type: {$f['type']}; name=\"{$f['name']}\"\r\nContent-Disposition: attachment; filename=\"{$f['name']}\"\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($f['body']));
}
$body .= "--$boundary--\r\n";
$sent = @mail(TO, $subject, $body, $headers);

// Automatic receipt to the applicant (fixed wording, so it cannot be used to send anything else)
if ($sent || $saved) {
    $first = preg_replace('/[\r\n]+/', ' ', $data['name']);
    $receipt = "Dear $first,\n\nThank you for applying to list your practice in Find a clinician on ND Resources.\n\n"
        . "What happens next:\n1. We check your professional registration ({$data['register']} {$data['regnumber']}).\n"
        . "2. Once approved, we email you to confirm" . ($codeNote ? " (your discount code was accepted: $codeNote, so there is nothing to pay)" : ", with a secure payment link for paid plans") . ".\n"
        . "3. Your listing goes live.\n\nIf anything in your application needs changing, just reply to this email.\n\n"
        . "ND Resources\nhttps://www.neurodivergentresources.co.uk/find-a-clinician/\nOne Medic Ltd, trading as ND Resources\n";
    @mail($data['email'], '=?UTF-8?B?' . base64_encode('We have your application: Find a clinician') . '?=',
        chunk_split(base64_encode($receipt)),
        "From: " . FROM . "\r\nReply-To: " . TO . "\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64");
}
if ($sent || $saved) finish(true, ($codeNote ? 'Your discount code was accepted: ' . $codeNote . '. ' : '') . 'Thank you. We have your application, and we have emailed a receipt to ' . $data['email'] . '. We will confirm as soon as your registration is checked.');
finish(false, 'Sorry, something went wrong sending your application. Please email hello@neurodivergentresources.co.uk instead.', 500);
