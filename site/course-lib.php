<?php
// Training courses: shared settings and helpers for learn.php (the learning area) and stripe-webhook.php (payments).
// Course lessons and quizzes live one folder above public_html in course-content/ (uploaded by the deploy),
// so only people who bought a course can read them. Learner records are kept in course-learners/, also outside public_html.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === basename(__FILE__)) { http_response_code(404); exit; }
require_once __DIR__ . '/directory-lib.php';

const CPD_SITE = DIR_SITE;
const CPD_TO = DIR_TO;
// Logging in with this address opens every course (for checking courses and answering learners)
const CPD_ADMINS = ['hello@neurodivergentresources.co.uk'];
// How long a purchase gives access, in months
const CPD_ACCESS_MONTHS = 12;
// Quiz pass mark, as a percentage
const CPD_PASS = 80;

function cpd_root(): string { return dirname(__DIR__); }
function cpd_store(): string { $d = cpd_root() . '/course-learners'; if (!is_dir($d)) @mkdir($d, 0700, true); return $d; }
function cpd_sub(string $name): string { $d = cpd_store() . "/$name"; if (!is_dir($d)) @mkdir($d, 0700, true); return $d; }
function cpd_secret(): string {
    $f = cpd_store() . '/.secret';
    if (!is_file($f)) @file_put_contents($f, bin2hex(random_bytes(32)));
    return (string)@file_get_contents($f);
}

// ---- Courses ----
// The catalogue (titles, prices, bundles, payment links) is public: courses.json next to this file.
function cpd_catalogue(): array {
    static $c = null;
    if ($c === null) $c = json_decode((string)@file_get_contents(__DIR__ . '/courses.json'), true) ?: ['courses' => [], 'bundles' => []];
    return $c;
}
function cpd_course_meta(string $id): ?array { foreach (cpd_catalogue()['courses'] as $c) if ($c['id'] === $id) return $c; return null; }
// Full course with every lesson and the quiz (private copy outside public_html; .course-content in a local checkout,
// made by scripts/courses/build.cjs)
function cpd_course(string $id): ?array {
    if (!preg_match('/^[a-z0-9-]{3,80}$/', $id) || !cpd_course_meta($id)) return null;
    foreach ([cpd_root() . '/course-content', cpd_root() . '/.course-content'] as $dir) {
        $f = "$dir/$id.json";
        if (is_file($f)) return json_decode((string)file_get_contents($f), true);
    }
    return null;
}
// What a purchase reference (cpd-<course or bundle id>) unlocks
function cpd_unlocks(string $ref): array {
    $cat = cpd_catalogue();
    foreach ($cat['bundles'] ?? [] as $b) if ($b['id'] === $ref) return ['title' => $b['title'], 'price' => (int)$b['price'], 'courses' => $b['courses']];
    $c = cpd_course_meta($ref);
    return $c ? ['title' => $c['title'], 'price' => (int)$c['price'], 'courses' => [$c['id']]] : [];
}

// ---- Learners ----
// course-learners/people/<sha256(email)>.json = { email, courses: {id: {from, until, source}}, progress: {id: {...}} }
function cpd_key(string $email): string { return hash('sha256', strtolower(trim($email))); }
function cpd_learner(string $email): array {
    $f = cpd_sub('people') . '/' . cpd_key($email) . '.json';
    $d = is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
    return $d ?: ['email' => strtolower(trim($email)), 'courses' => [], 'progress' => []];
}
function cpd_save(array $p): void {
    @file_put_contents(cpd_sub('people') . '/' . cpd_key($p['email']) . '.json', json_encode($p, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX);
}
function cpd_is_admin(string $email): bool { return in_array(strtolower($email), CPD_ADMINS, true); }
function cpd_has(array $p, string $id): bool {
    if (cpd_is_admin($p['email'])) return true;
    $a = $p['courses'][$id] ?? null;
    return $a && ($a['until'] ?? '') >= gmdate('Y-m-d');
}
// Give (or extend) access; returns the learner record
function cpd_grant(string $email, array $courseIds, string $source): array {
    $p = cpd_learner($email);
    $today = gmdate('Y-m-d');
    $until = dir_add_months($today, CPD_ACCESS_MONTHS);
    foreach ($courseIds as $id) {
        $old = $p['courses'][$id] ?? null;
        $p['courses'][$id] = ['from' => $old['from'] ?? $today, 'until' => max($until, $old['until'] ?? ''), 'source' => $source];
    }
    cpd_save($p);
    return $p;
}

// ---- Log-in (email link, no passwords) and a signed cookie that lasts 30 days ----
function cpd_login_link(string $email, int $minutes = 30): string {
    $t = bin2hex(random_bytes(24));
    @file_put_contents(cpd_sub('logins') . '/' . hash('sha256', $t) . '.json', json_encode(['email' => strtolower(trim($email)), 'exp' => time() + $minutes * 60]));
    foreach (glob(cpd_sub('logins') . '/*.json') ?: [] as $f) if (filemtime($f) < time() - 8 * 86400) @unlink($f);
    return CPD_SITE . '/learn.php?login=' . $t;
}
function cpd_login_use(string $t): ?string {
    if (!preg_match('/^[0-9a-f]{48}$/', $t)) return null;
    $f = cpd_sub('logins') . '/' . hash('sha256', $t) . '.json';
    if (!is_file($f)) return null;
    $d = json_decode((string)file_get_contents($f), true);
    @unlink($f);
    return ($d && $d['exp'] >= time()) ? $d['email'] : null;
}
function cpd_cookie_set(string $email): void {
    $exp = time() + 30 * 86400;
    $v = base64_encode($email) . '.' . $exp . '.' . hash_hmac('sha256', "$email|$exp", cpd_secret());
    setcookie('ndlearn', $v, ['expires' => $exp, 'path' => '/', 'secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off', 'httponly' => true, 'samesite' => 'Lax']);
}
function cpd_cookie_clear(): void { setcookie('ndlearn', '', ['expires' => 1, 'path' => '/', 'httponly' => true, 'samesite' => 'Lax']); }
function cpd_cookie_email(): string {
    $parts = explode('.', (string)($_COOKIE['ndlearn'] ?? ''));
    if (count($parts) !== 3) return '';
    [$b, $exp, $sig] = $parts;
    $email = (string)base64_decode($b, true);
    if ((int)$exp < time() || !hash_equals(hash_hmac('sha256', "$email|$exp", cpd_secret()), $sig)) return '';
    return $email;
}
function cpd_csrf(string $email): string { return substr(hash_hmac('sha256', "csrf|$email", cpd_secret()), 0, 32); }

// ---- Certificates ----
// course-learners/certs/<id>.json = { id, name, course, title, hours, date, email_key }
function cpd_cert_id(): string { return 'NDR-' . strtoupper(substr(bin2hex(random_bytes(6)), 0, 4) . '-' . substr(bin2hex(random_bytes(6)), 0, 4)); }
function cpd_cert_load(string $id): ?array {
    if (!preg_match('/^NDR-[0-9A-F]{4}-[0-9A-F]{4}$/', $id)) return null;
    $f = cpd_sub('certs') . "/$id.json";
    return is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
}
function cpd_cert_save(array $c): void { @file_put_contents(cpd_sub('certs') . "/{$c['id']}.json", json_encode($c, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)); }
function cpd_hours(float $h): string { $w = floor($h); $m = (int)round(($h - $w) * 60); return ($w ? $w . ' hour' . ($w == 1 ? '' : 's') : '') . ($w && $m ? ' ' : '') . ($m ? "$m minutes" : ''); }

// ---- A small PDF writer (standard Helvetica fonts, no libraries needed on the server) ----
final class CpdPdf {
    private array $pages = [];
    private string $cur = '';
    public float $w; public float $h;
    // Helvetica and Helvetica-Bold character widths (1/1000 em) for ASCII 32..126
    private const W = [
        'F1' => [278,278,355,556,556,889,667,191,333,333,389,584,278,333,278,278,556,556,556,556,556,556,556,556,556,556,278,278,584,584,584,556,1015,667,667,722,722,667,611,778,722,278,500,667,556,833,722,778,667,778,722,667,611,722,667,944,667,667,611,278,278,278,469,556,333,556,556,500,556,556,278,556,556,222,222,500,222,833,556,556,556,556,333,500,278,556,500,722,500,500,500,334,260,334,584],
        'F2' => [278,333,474,556,556,889,722,238,333,333,389,584,278,333,278,278,556,556,556,556,556,556,556,556,556,556,333,333,584,584,584,611,975,722,722,722,722,667,611,778,722,278,556,722,611,833,722,778,667,778,722,667,611,722,667,944,667,667,611,333,278,333,584,556,333,556,611,556,611,556,333,611,611,278,278,556,278,889,611,611,611,611,389,556,333,611,556,778,556,556,500,389,280,389,584],
    ];
    public function __construct(bool $landscape = false) { $this->size($landscape); }
    private function size(bool $landscape): void { $this->w = $landscape ? 842 : 595; $this->h = $landscape ? 595 : 842; }
    // Start a new page (landscape or portrait)
    public function page(bool $landscape = false): void { $this->flush(); $this->size($landscape); $this->cur = ' '; }
    private function flush(): void { if ($this->cur !== '') $this->pages[] = [$this->cur, $this->w, $this->h]; $this->cur = ''; }
    private static function enc(string $s): string {
        $s = strtr($s, ['‘' => "'", '’' => "'", '“' => '"', '”' => '"', '–' => '-', '—' => '-', '…' => '...', '·' => '-', '→' => '->']);
        $s = @iconv('UTF-8', 'Windows-1252//TRANSLIT', $s) ?: preg_replace('/[^\x20-\x7E]/', '?', $s);
        return strtr($s, ['\\' => '\\\\', '(' => '\\(', ')' => '\\)', "\r" => '', "\n" => ' ']);
    }
    public function width(string $s, float $size, bool $bold = false): float {
        $t = 0; $wt = self::W[$bold ? 'F2' : 'F1'];
        $s = @iconv('UTF-8', 'Windows-1252//TRANSLIT', $s) ?: $s;
        for ($i = 0, $n = strlen($s); $i < $n; $i++) { $o = ord($s[$i]); $t += ($o >= 32 && $o <= 126) ? $wt[$o - 32] : 556; }
        return $t * $size / 1000;
    }
    public function color(array $rgb, bool $fill = true): void { $this->cur .= sprintf('%.3f %.3f %.3f %s ', $rgb[0] / 255, $rgb[1] / 255, $rgb[2] / 255, $fill ? 'rg' : 'RG'); }
    // y is measured from the top of the page
    public function text(float $x, float $y, string $s, float $size, bool $bold = false, string $align = 'left'): void {
        if ($align === 'center') $x -= $this->width($s, $size, $bold) / 2;
        if ($align === 'right') $x -= $this->width($s, $size, $bold);
        $this->cur .= sprintf('BT /%s %.1f Tf %.2f %.2f Td (%s) Tj ET ', $bold ? 'F2' : 'F1', $size, $x, $this->h - $y, self::enc($s));
    }
    // Wrapped text; returns the y below the last line
    public function para(float $x, float $y, float $maxW, string $s, float $size, bool $bold = false, float $lead = 1.4): float {
        foreach (preg_split('/\n/', $s) as $chunk) {
            $line = '';
            foreach (preg_split('/\s+/', trim($chunk)) as $word) {
                $try = $line === '' ? $word : "$line $word";
                if ($line !== '' && $this->width($try, $size, $bold) > $maxW) { $this->text($x, $y, $line, $size, $bold); $y += $size * $lead; $line = $word; }
                else $line = $try;
            }
            if ($line !== '') { $this->text($x, $y, $line, $size, $bold); }
            $y += $size * $lead;
        }
        return $y;
    }
    public function rect(float $x, float $y, float $w, float $h, string $op = 'S', float $lw = 1): void { $this->cur .= sprintf('%.2f w %.2f %.2f %.2f %.2f re %s ', $lw, $x, $this->h - $y - $h, $w, $h, $op); }
    public function line(float $x1, float $y1, float $x2, float $y2, float $lw = 1): void { $this->cur .= sprintf('%.2f w %.2f %.2f m %.2f %.2f l S ', $lw, $x1, $this->h - $y1, $x2, $this->h - $y2); }
    public function circle(float $cx, float $cy, float $r, string $op = 'f'): void {
        $k = 0.5523 * $r; $y = $this->h - $cy;
        $this->cur .= sprintf('%.2f %.2f m %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c %s ',
            $cx + $r, $y, $cx + $r, $y + $k, $cx + $k, $y + $r, $cx, $y + $r, $cx - $k, $y + $r, $cx - $r, $y + $k, $cx - $r, $y, $cx - $r, $y - $k, $cx - $k, $y - $r, $cx, $y - $r, $cx + $k, $y - $r, $cx + $r, $y - $k, $cx + $r, $y, $op);
    }
    public function raw(string $ops): void { $this->cur .= $ops . ' '; }
    public function output(string $title): string {
        $this->flush();
        $objs = [];
        $objs[1] = '<< /Type /Catalog /Pages 2 0 R >>';
        $objs[3] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>';
        $objs[4] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>';
        $objs[5] = '<< /Title (' . self::enc($title) . ') /Author (ND Resources) /Producer (ND Resources) >>';
        $kids = [];
        $n = 6;
        foreach ($this->pages as [$content, $pw, $ph]) {
            $objs[$n] = "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 $pw $ph] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents " . ($n + 1) . " 0 R >>";
            $objs[$n + 1] = '<< /Length ' . strlen($content) . " >>\nstream\n$content\nendstream";
            $kids[] = "$n 0 R"; $n += 2;
        }
        $objs[2] = '<< /Type /Pages /Kids [' . implode(' ', $kids) . '] /Count ' . count($kids) . ' >>';
        ksort($objs);
        $out = "%PDF-1.4\n%\xE2\xE3\xCF\xD3\n"; $off = [];
        foreach ($objs as $i => $o) { $off[$i] = strlen($out); $out .= "$i 0 obj\n$o\nendobj\n"; }
        $x = strlen($out);
        $out .= "xref\n0 " . (count($objs) + 1) . "\n0000000000 65535 f \n";
        foreach ($off as $o) $out .= sprintf("%010d 00000 n \n", $o);
        return $out . "trailer\n<< /Size " . (count($objs) + 1) . " /Root 1 0 R /Info 5 0 R >>\nstartxref\n$x\n%%EOF\n";
    }
}

// Certificate (page 1, landscape) and reflective log (page 2 onwards, portrait sizes are fine landscape too)
function cpd_certificate_pdf(array $cert, array $course, array $reflections): string {
    $teal = [44, 106, 102]; $ink = [31, 43, 51]; $muted = [85, 98, 106]; $sand = [245, 244, 239];
    $p = new CpdPdf(true);
    $p->page(true);
    $p->color($sand); $p->rect(0, 0, $p->w, $p->h, 'f');
    $p->color($teal, false); $p->rect(24, 24, $p->w - 48, $p->h - 48, 'S', 3);
    $p->rect(32, 32, $p->w - 64, $p->h - 64, 'S', 0.8);
    // Brand mark
    $p->color($teal); $p->circle($p->w / 2, 92, 22);
    $p->raw('1 1 1 RG 1 1 1 rg'); $p->circle($p->w / 2, 85, 4.4);
    $p->raw(sprintf('3.6 w 1 J %.2f %.2f m %.2f %.2f %.2f %.2f %.2f %.2f c S', $p->w / 2 - 12, $p->h - 99, $p->w / 2 - 6, $p->h - 87, $p->w / 2 + 6, $p->h - 87, $p->w / 2 + 12, $p->h - 99));
    $p->color($teal); $p->text($p->w / 2, 138, 'ND RESOURCES', 12, true, 'center');
    $p->color($ink); $p->text($p->w / 2, 190, 'Certificate of participation', 30, true, 'center');
    $p->color($muted); $p->text($p->w / 2, 228, 'This certifies that', 13, false, 'center');
    $p->color($ink); $p->text($p->w / 2, 268, $cert['name'], 28, true, 'center');
    $p->color($teal, false); $p->line($p->w / 2 - 190, 282, $p->w / 2 + 190, 282, 0.8);
    $p->color($muted); $p->text($p->w / 2, 310, 'has taken part in and completed the self-paced online course', 13, false, 'center');
    $p->color($ink);
    $title = $course['title']; $size = 19;
    while ($p->width($title, $size, true) > $p->w - 140 && $size > 12) $size -= 0.5;
    $p->text($p->w / 2, 342, $title, $size, true, 'center');
    $p->color($muted); $p->text($p->w / 2, 372, 'including all lessons, reflective activities and an end-of-course assessment (pass mark ' . CPD_PASS . '%)', 11.5, false, 'center');
    // Facts row
    $facts = [['Learning time', cpd_hours((float)$course['hours'])], ['Completed', dir_nice_date($cert['date'])], ['Certificate number', $cert['id']]];
    $colW = 220; $x0 = $p->w / 2 - $colW * 1.5;
    foreach ($facts as $i => [$k, $v]) {
        $cx = $x0 + $colW * $i + $colW / 2;
        $p->color($muted); $p->text($cx, 420, strtoupper($k), 9.5, true, 'center');
        $p->color($ink); $p->text($cx, 440, $v, 14, true, 'center');
    }
    $p->color($muted);
    $p->text($p->w / 2, 492, 'Issued by ND Resources (One Medic Ltd). Check this certificate at ' . preg_replace('~^https://~', '', CPD_SITE) . '/learn.php?verify=' . $cert['id'], 9.5, false, 'center');
    $p->text($p->w / 2, 508, 'Certificate of participation for self-directed learning. Not CPD accredited. You may keep it with your CPD or revalidation records.', 9.5, false, 'center');

    // Reflective log
    $p->page();
    $m = 48; $y = 64; $maxW = $p->w - 2 * $m;
    $p->color($teal); $p->text($m, $y, 'ND RESOURCES  ·  REFLECTIVE CPD LOG', 10, true); $y += 30;
    $p->color($ink); $p->text($m, $y, $course['title'], 18, true); $y += 22;
    $p->color($muted); $y = $p->para($m, $y, $maxW, $cert['name'] . '  ·  ' . cpd_hours((float)$course['hours']) . ' of learning  ·  completed ' . dir_nice_date($cert['date']) . '  ·  certificate ' . $cert['id'], 10.5);
    $y += 8;
    $p->color($ink); $y = $p->para($m, $y, $maxW, 'What I learned (course outcomes)', 12.5, true); $y += 2;
    foreach ($course['outcomes'] as $o) { $p->color($muted); $y = $p->para($m + 12, $y, $maxW - 12, '- ' . $o, 10.5, false, 1.35); }
    $y += 8;
    $newPage = function () use ($p, &$y, $m, $teal) { $p->page(); $y = 64; $p->color($teal); $p->text($m, $y, 'ND RESOURCES  ·  REFLECTIVE CPD LOG (continued)', 10, true); $y += 28; };
    foreach ($course['lessons'] as $i => $l) {
        $text = trim((string)($reflections[(string)$i] ?? ''));
        if ($y > $p->h - 110) $newPage();
        $p->color($ink); $y = $p->para($m, $y, $maxW, 'Lesson ' . ($i + 1) . ': ' . $l['title'], 11.5, true, 1.3);
        if (!empty($l['reflect'])) { $p->color($muted); $y = $p->para($m, $y, $maxW, 'Prompt: ' . $l['reflect'], 9.5, false, 1.3) + 3; }
        $p->color($ink);
        foreach (preg_split('/\n+/', $text !== '' ? $text : '(No reflection written in the course. You can add one by hand.)') as $para) {
            $words = preg_split('/\s+/', $para); $line = '';
            foreach ($words as $w) {
                $try = $line === '' ? $w : "$line $w";
                if ($line !== '' && $p->width($try, 10.5) > $maxW - 12) { if ($y > $p->h - 50) $newPage(); $p->text($m + 12, $y, $line, 10.5); $y += 14.5; $line = $w; } else $line = $try;
            }
            if ($line !== '') { if ($y > $p->h - 50) $newPage(); $p->text($m + 12, $y, $line, 10.5); $y += 14.5; }
        }
        $y += 10;
    }
    if ($y > $p->h - 150) $newPage();
    $p->color($ink); $y = $p->para($m, $y, $maxW, 'How this links to my professional standards', 12.5, true); $y += 2;
    $p->color($muted); $y = $p->para($m, $y, $maxW, 'For NMC revalidation, HCPC CPD audit, GPhC revalidation or GMC appraisal: note which parts of your code or standards this learning supports, and one change you will make in practice.', 10, false, 1.35);
    $p->color([190, 186, 170], false);
    for ($k = 0; $k < 4 && $y < $p->h - 40; $k++) { $y += 22; $p->line($m, $y, $p->w - $m, $y, 0.6); }
    return $p->output('Certificate of participation: ' . $course['title']);
}
