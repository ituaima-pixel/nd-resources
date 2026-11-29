<?php
// Find a clinician: receives the "List your practice" application form.
// Saves the application outside public_html, emails it to hello@ with one-click Approve / Decline links,
// and sends the applicant a receipt. Answers JSON to the page's script, or a short page if JavaScript is off.

declare(strict_types=1);
require __DIR__ . '/directory-lib.php';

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
        exit;
    }
    dir_page('Application', '<h1>' . ($ok ? 'Thank you' : 'Sorry') . '</h1><p>' . htmlspecialchars($message) . "</p><p><a href='/find-a-clinician/list-your-practice/'>Back to List your practice</a></p>");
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
    'regnumber' => 'Registration number', 'tier' => 'Plan', 'billing' => 'Billing', 'code' => 'Discount code',
    'conditions' => 'Conditions', 'services' => 'Services', 'ages' => 'Age groups', 'online' => 'Works online',
    'towns' => 'Towns', 'regions' => 'Regions', 'fees' => 'Fees from', 'waiting' => 'Waiting time', 'funding' => 'Funding',
    'rtc' => 'Right to Choose contract', 'languages' => 'Languages', 'website' => 'Website',
    'email' => 'Email (private, for us)', 'public_email' => 'Public email', 'phone' => 'Public phone',
    'bio' => 'Bio', 'notes' => 'Anything else',
];
$data = [];
foreach ($labels as $k => $label) $data[$k] = field($k, in_array($k, ['bio', 'notes'], true) ? 2000 : 400);

foreach (['name', 'profession', 'register', 'regnumber', 'tier', 'email'] as $req) {
    if ($data[$req] === '') finish(false, 'Please fill in all the required fields and try again.', 422);
}
if (!filter_var($data['email'], FILTER_VALIDATE_EMAIL)) finish(false, 'Please check your email address and try again.', 422);
if (empty($_POST['agree'])) finish(false, 'Please tick the box to agree to the directory terms.', 422);

// Discount code: valid, and (for one-time offers) not used before by this clinician
$offer = null;
if ($data['code'] !== '') {
    $c = strtoupper(preg_replace('/\s+/', '', $data['code']));
    if (!isset(DIR_CODES[$c])) finish(false, 'Sorry, that discount code is not valid. Check it, or leave the box empty.', 422);
    $offer = DIR_CODES[$c] + ['code' => $c];
    if ($offer['once']) {
        $who = [strtolower($data['email']), strtoupper(preg_replace('/\s+/', '', $data['regnumber']))];
        $usesFile = dir_store() . '/code-uses.txt';
        foreach (is_file($usesFile) ? file($usesFile, FILE_IGNORE_NEW_LINES) : [] as $line) {
            [$code, $em, $reg] = array_pad(explode('|', $line), 3, '');
            if ($code === $c && ($em === $who[0] || ($reg !== '' && $reg !== 'NONE' && $reg === $who[1]))) {
                finish(false, 'Sorry, this offer can only be used once per clinician, and it has already been used with these details.', 422);
            }
        }
    }
    $data['code'] = $c . ' (' . $offer['label'] . ')';
}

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

$id = gmdate('Ymd-His') . '-' . bin2hex(random_bytes(3));
$app = ['id' => $id, 'received' => gmdate('c'), 'status' => 'new', 'data' => $data, 'offer' => $offer, 'files' => array_column($files, 'name')];
dir_save($id, $app);
foreach ($files as $f) @file_put_contents(dir_store() . "/$id-{$f['name']}", $f['body']);
$saved = dir_load($id) !== null;
if ($offer && $offer['once']) @file_put_contents(dir_store() . '/code-uses.txt', $offer['code'] . '|' . strtolower($data['email']) . '|' . strtoupper(preg_replace('/\s+/', '', $data['regnumber'])) . "\n", FILE_APPEND);

$review = DIR_SITE . '/approve.php?id=' . $id . '&t=' . dir_token($id);
$text = "New Find a clinician application\n" . ($offer ? "OFFER: {$offer['label']}. No payment needed.\n" : '') . "\n"
    . "1. Check the register: " . dir_register_url($data['register']) . "\n   ({$data['register']} {$data['regnumber']}, {$data['name']})\n"
    . "2. Approve or decline in one click: $review\n\n";
foreach ($labels as $k => $label) if ($data[$k] !== '') $text .= "$label: {$data[$k]}\n";
$text .= "\nFiles attached: " . ($files ? implode(', ', array_column($files, 'label')) : 'none') . "\nReference: $id\n";
$cleanName = preg_replace('/[\r\n"<>]+/', ' ', $data['name']);
$sent = dir_mail(DIR_TO, 'Directory application: ' . $cleanName . ' (' . ($offer ? 'Featured offer' : $data['tier']) . ')', $text, $data['email'], $files);

if (!$sent && !$saved) finish(false, 'Sorry, something went wrong sending your application. Please email hello@neurodivergentresources.co.uk instead.', 500);

// Receipt to the applicant (fixed wording, so the form cannot be used to send anything else)
$first = preg_replace('/[\r\n]+/', ' ', $data['name']);
dir_mail($data['email'], 'We have your application: Find a clinician',
    "Dear $first,\n\nThank you for applying to list your practice in Find a clinician on ND Resources.\n\n"
    . "What happens next:\n1. We check your professional registration ({$data['register']} {$data['regnumber']}).\n"
    . "2. We email you as soon as you are approved" . ($offer ? ". Your offer was accepted: {$offer['label']}, so there is nothing to pay" : ", with a secure payment link for paid plans") . ".\n"
    . "3. Your listing goes live.\n\nIf anything in your application needs changing, just reply to this email.\n\n"
    . "ND Resources\n" . DIR_SITE . "/find-a-clinician/\nOne Medic Ltd, trading as ND Resources\n");

finish(true, ($offer ? 'Your discount code was accepted: ' . $offer['label'] . '. ' : '') . 'Thank you. We have your application and have emailed a receipt to ' . $data['email'] . '. We will email you again as soon as your registration is checked.');
