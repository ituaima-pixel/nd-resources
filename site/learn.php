<?php
// Training courses: the learning area. Learners log in with an emailed link (no passwords), read lessons,
// write reflections, take the quiz and download their certificate and reflective log as a PDF.
// Anyone can check a certificate at /learn.php?verify=<number>.
//
//   /learn.php                     my courses (or log in)
//   /learn.php?c=<course>&l=<n>    lesson n (0 = first)
//   /learn.php?c=<course>&media=module-1.mp4   lesson video, captions (.vtt) or poster (.jpg)
//   /learn.php?c=<course>&quiz     end-of-course quiz
//   /learn.php?c=<course>&cert     certificate PDF (after passing)
//   /learn.php?grant               give someone a course (admins only: team licences, refunds, gifts)

declare(strict_types=1);
require __DIR__ . '/course-lib.php';

$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
$self = '/learn.php';
const CPD_CSS = '.main{max-width:48rem}.crumbs{font-size:.92rem;color:var(--muted);margin:0 0 1rem}.crumbs a{color:var(--muted)}'
  . '.lesson h2{margin-top:2rem}.lesson h3{font-family:var(--display);font-weight:600;font-size:1.1rem;margin:1.6rem 0 .3rem}.lesson ul,.lesson ol{padding-left:1.3rem;margin:0 0 1rem}.lesson li{margin:.25rem 0}'
  . '.lesson figure{margin:1.5rem 0;text-align:center}.lesson figure img{max-width:100%;height:auto}.lesson figcaption{color:var(--muted);font-size:.9rem;margin-top:.4rem}'
  . '.box{border-radius:12px;padding:1rem 1.1rem;margin:1.4rem 0;background:var(--surface);border:1px solid var(--line)}.box>:last-child{margin-bottom:0}.box h3{margin-top:0!important}.box.case{border-left:5px solid var(--accent)}.box.key{background:var(--ok);border-color:transparent}.box.warn{background:var(--notice);border-color:transparent}'
  . '.lesson table{font-size:.95rem}.lesson th{width:auto;background:var(--sunk)}'
  . '.reflect{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:1rem 1.1rem;margin:2rem 0 1rem}.reflect label.f{margin:0}textarea{min-height:9rem;resize:vertical}'
  . '.pager{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin:1.5rem 0 0}'
  . '.steps{list-style:none;padding:0;margin:0 0 1.4rem;display:grid;gap:.4rem}.steps li{display:flex;gap:.6rem;align-items:baseline}.steps .tick{flex:none;width:1.4rem;text-align:center;font-weight:700;color:var(--accent)}'
  . '.cards{display:grid;gap:1rem;margin:0 0 1.5rem}.card{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:1.1rem 1.2rem}.card h2{margin:0 0 .3rem;font-size:1.2rem}.bar{height:.55rem;background:var(--sunk);border-radius:99px;overflow:hidden;margin:.6rem 0}.bar span{display:block;height:100%;background:var(--accent)}'
  . 'fieldset.q{display:block;margin:0 0 1.2rem}fieldset.q legend{font-weight:700;line-height:1.4;padding:0 .3rem}fieldset.q label.c{margin:.45rem 0}.right{color:var(--accent);font-weight:700}.wrong{color:#a4372b;font-weight:700}'
  . '.stars{display:flex;flex-direction:row-reverse;justify-content:flex-end;gap:.15rem;margin:0 0 1.2rem;position:relative}.stars input{position:absolute;opacity:0;width:1px;height:1px}.stars label{font-size:2rem;line-height:1;cursor:pointer;color:var(--line);padding:0 .1rem}'
  . '.stars input:checked~label,.stars label:hover,.stars label:hover~label{color:#c08a2e}.stars input:focus-visible+label{outline:3px solid var(--accent);outline-offset:2px;border-radius:4px}'
  . '.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}.feedback{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:1.1rem 1.2rem;margin:2rem 0 1rem}.feedback h2{margin-top:0}.feedback textarea{min-height:6rem}'
  . 'select{font:inherit;padding:.55rem;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);max-width:100%}';
function page(string $title, string $html): void {
    dir_page($title, $html, CPD_CSS . CPD_ACT_CSS, "<a href='/training/'>Training courses</a>", "<a href='/training/'>Training courses</a><a href='/training/terms/'>Course terms</a>");
}

// ---- Public: check a certificate ----
if (isset($_GET['verify'])) {
    $form = "<form method=get><label class=f><span>Certificate number</span><input type=text name=verify required placeholder='NDR-1A2B-3C4D' autocomplete=off></label><button>Check</button></form>";
    if (trim((string)$_GET['verify']) === '') page('Check a certificate', "<h1>Check a certificate of participation</h1><p>Type the certificate number printed at the bottom of an ND Resources certificate of participation.</p>$form");
    $c = cpd_cert_load(strtoupper(trim((string)$_GET['verify'])));
    if (!$c) page('Certificate check', "<h1>Certificate not found</h1><p>We have no certificate with the number <strong>{$h($_GET['verify'])}</strong>. Check the number on the certificate, for example NDR-1A2B-3C4D.</p>$form");
    page('Certificate check', "<h1>Certificate is genuine</h1><p class=ok>This certificate of participation was issued by ND Resources.</p><table>"
        . "<tr><th>Name</th><td>{$h($c['name'])}</td></tr><tr><th>Course</th><td>{$h($c['title'])}</td></tr><tr><th>Learning time</th><td>{$h(cpd_hours((float)$c['hours']))}</td></tr>"
        . "<tr><th>Completed</th><td>{$h(dir_nice_date($c['date']))}</td></tr><tr><th>Certificate number</th><td>{$h($c['id'])}</td></tr></table>"
        . "<p class=muted>A certificate of participation in self-directed learning, issued by ND Resources (One Medic Ltd). The course is not CPD accredited.</p>");
}

// ---- Log in / out ----
if (isset($_GET['login'])) {
    $email = cpd_login_use((string)$_GET['login']);
    if (!$email) page('Link expired', "<h1>This link has expired</h1><p>Log-in links work once. <a href='$self'>Get a new link</a>.</p>");
    cpd_cookie_set($email);
    header("Location: $self", true, 303);
    exit;
}
if (isset($_GET['logout'])) { cpd_cookie_clear(); header("Location: $self?bye=1", true, 303); exit; }
$email = cpd_cookie_email();

if ($email === '') {
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $to = strtolower(trim((string)($_POST['email'] ?? '')));
        $known = filter_var($to, FILTER_VALIDATE_EMAIL) && (cpd_is_admin($to) || cpd_learner($to)['courses']);
        if ($known) {
            $throttle = cpd_sub('logins') . '/sent-' . cpd_key($to);
            if (!is_file($throttle) || filemtime($throttle) < time() - 60) {
                @touch($throttle);
                dir_mail($to, 'Your log-in link: ND Resources training courses',
                    "Hello,\n\nUse this link to log in to your ND Resources training courses:\n" . cpd_login_link($to) . "\n\n"
                    . "The link works once, for 30 minutes. After that you stay logged in on that device for 30 days.\n"
                    . "If you didn't ask for it, you can ignore this email.\n\nND Resources\nOne Medic Ltd, trading as ND Resources\n");
            }
        }
        page('Check your email', "<h1>Check your email</h1><p>If <strong>{$h($to)}</strong> has bought a course, we have emailed it a log-in link. It works once, for 30 minutes.</p><p class=note>Use the email address you paid with. Can't find the email? Check your spam folder, or email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a>.</p>");
    }
    page('Log in', (isset($_GET['bye']) ? "<p class=ok>You have logged out.</p>" : '')
        . (isset($_GET['paid']) ? "<p class=ok><strong>Thank you for your payment.</strong> We've emailed you a log-in link to start your course straight away (it can take a minute to arrive). It goes to the email address you paid with.</p>" : '')
        . "<h1>Your training courses</h1><p>Enter the email address you paid with and we'll email you a log-in link. No password needed.</p>"
        . "<form method=post><label class=f><span>Your email</span><input type=email name=email required autocomplete=email></label><button>Email me a log-in link</button></form>"
        . "<p><small>Not bought a course yet? <a href='/training/'>See the training courses</a>.</small></p>");
}

$me = cpd_learner($email);
$csrf = cpd_csrf($email);
$post = $_SERVER['REQUEST_METHOD'] === 'POST';
if ($post && !hash_equals($csrf, (string)($_POST['csrf'] ?? ''))) page('Try again', "<h1>Please try again</h1><p>That form had expired. <a href='$self'>Go back to your courses</a>.</p>");
$hidden = "<input type=hidden name=csrf value='$csrf'>";
$out = "<p class=crumbs><a href='$self'>My courses</a> · <a href='$self?logout=1'>Log out</a></p>";
if (isset($_GET['paid'])) $out .= "<p class=ok><strong>Thank you for your payment.</strong> Your new course shows below within a minute. If it isn't there yet, refresh the page.</p>";

// ---- Admins: give someone a course ----
if (isset($_GET['grant']) && cpd_is_admin($email)) {
    $msg = '';
    if ($post) {
        $to = strtolower(trim((string)($_POST['to'] ?? '')));
        $ref = (string)($_POST['ref'] ?? '');
        $un = cpd_unlocks($ref);
        if (filter_var($to, FILTER_VALIDATE_EMAIL) && $un) {
            cpd_grant($to, $un['courses'], 'given by ' . $email . ' ' . gmdate('Y-m-d'));
            if (!empty($_POST['send'])) dir_mail($to, "Your course is ready: {$un['title']}", "Hello,\n\nYou now have 12 months' access to {$un['title']} on ND Resources.\n\nStart here (this link works for 7 days; after that, log in at " . CPD_SITE . "/learn.php with this email address):\n" . cpd_login_link($to, 7 * 1440) . "\n\nND Resources\nOne Medic Ltd, trading as ND Resources\n");
            $msg = "<p class=ok>Done: {$h($to)} now has {$h($un['title'])} for 12 months" . (!empty($_POST['send']) ? ' and has been emailed a log-in link.' : '.') . "</p>";
        } else $msg = "<p class=note>Check the email address and choose a course.</p>";
    }
    $opts = '';
    foreach (cpd_catalogue()['courses'] as $c) $opts .= "<option value='{$h($c['id'])}'>{$h($c['title'])}</option>";
    foreach (cpd_catalogue()['bundles'] ?? [] as $b) $opts .= "<option value='{$h($b['id'])}'>{$h($b['title'])} (bundle)</option>";
    page('Give a course', $out . "<h1>Give someone a course</h1>$msg<p>For team licences, gifts or fixing a payment. They get 12 months from today.</p><form method=post>$hidden"
        . "<label class=f><span>Their email</span><input type=email name=to required></label><label class=f><span>Course</span><select name=ref required><option value=''>Choose</option>$opts</select></label>"
        . "<label class='c' style='margin:0 0 1.2rem'><input type=checkbox name=send value=1 checked> Email them a log-in link</label><button>Give access</button></form>");
}

// ---- My courses ----
$cid = (string)($_GET['c'] ?? '');
if ($cid === '') {
    $cards = '';
    foreach (cpd_catalogue()['courses'] as $meta) {
        if (!cpd_has($me, $meta['id'])) continue;
        $pr = $me['progress'][$meta['id']] ?? [];
        $n = count($meta['lessons']); $done = count($pr['done'] ?? []);
        $pct = (int)round(100 * min($done, $n) / max(1, $n));
        $until = cpd_is_admin($email) ? 'Admin access' : 'Access until ' . dir_nice_date($me['courses'][$meta['id']]['until']);
        $status = !empty($pr['passed']) ? "<strong class=right>Passed</strong> · <a href='$self?c={$meta['id']}&cert=1'>Download certificate of participation and reflective log (PDF)</a>" . (empty($pr['feedback']) ? " · <a href='$self?c={$meta['id']}&feedback=1'>Give feedback</a>" : '') : ($done >= $n ? "<a class=btn href='$self?c={$meta['id']}&quiz=1'>Take the quiz</a>" : "<a class=btn href='$self?c={$meta['id']}&l=" . min($done, $n - 1) . "'>" . ($done ? 'Carry on' : 'Start') . "</a>");
        $cards .= "<div class=card><h2>{$h($meta['title'])}</h2><p class=muted style='margin:0'>" . cpd_hours((float)$meta['hours']) . " of learning · $n lessons · {$h($until)}</p><div class=bar role=img aria-label='$done of $n lessons done'><span style='width:$pct%'></span></div><div class=row>$status</div></div>";
    }
    if ($cards === '') $cards = "<p class=note>No courses on this email address yet. <a href='/training/'>See the training courses</a>, or email <a href='mailto:hello@neurodivergentresources.co.uk'>hello@neurodivergentresources.co.uk</a> if you have paid and nothing shows here.</p>";
    page('My courses', $out . "<h1>My training courses</h1><p class=muted>Logged in as {$h($email)}.</p><div class=cards>$cards</div>"
        . (cpd_is_admin($email) ? "<p><a href='$self?grant=1'>Give someone a course</a></p>" : '')
        . "<p class=muted>Certificates can be checked by anyone at <a href='$self?verify='>this page</a> using the certificate number.</p>");
}

$meta = cpd_course_meta($cid);
if (!$meta || !cpd_has($me, $cid)) page('No access', $out . "<h1>You don't have this course</h1><p>It may have ended, or it was bought with another email address. <a href='/training/'>See the training courses</a>.</p>");
$course = cpd_course($cid);
if (!$course) page('Not ready', $out . "<h1>This course is being updated</h1><p>Please try again in a few minutes.</p>");
// ---- Lesson videos (only for people who have the course) ----
if (isset($_GET['media'])) {
    $f = cpd_media_path($cid, (string)$_GET['media']);
    if (!$f) { http_response_code(404); exit; }
    cpd_send_file($f);
}
$pr = $me['progress'][$cid] ?? ['done' => [], 'reflections' => [], 'attempts' => 0];
$n = count($course['lessons']);
$save = function () use (&$me, &$pr, $cid) { $me['progress'][$cid] = $pr; cpd_save($me); };
$out = "<p class=crumbs><a href='$self'>My courses</a> · {$h($course['title'])}</p>";

// ---- Feedback (after the quiz) ----
// Saved with the learner's progress and in course-learners/feedback/feedback.jsonl, and emailed to hello@.
$feedbackForm = function (bool $intro = true) use ($pr, $cid, $self, $hidden, $h): string {
    $f = $pr['feedback'] ?? [];
    $stars = '';
    for ($i = 5; $i >= 1; $i--) $stars .= "<input type=radio id=r$i name=rating value=$i required" . ((int)($f['rating'] ?? 0) === $i ? ' checked' : '') . "><label for=r$i title='$i out of 5'>★<span class=sr-only> $i out of 5</span></label>";
    return "<form method=post action='$self?c=$cid&feedback=1' class=feedback>$hidden"
        . ($intro ? "<h2>How was this course?</h2><p>Two minutes of feedback helps us improve the courses for everyone.</p>" : '')
        . "<p id=rating-label style='font-weight:700;margin:0 0 .3rem'>Your overall rating</p><div class=stars role=radiogroup aria-labelledby=rating-label>$stars</div>"
        . "<label class=f><span>What helped you most?</span><textarea name=helped maxlength=2000>{$h($f['helped'] ?? '')}</textarea></label>"
        . "<label class=f><span>What could be better?</span><textarea name=improve maxlength=2000>{$h($f['improve'] ?? '')}</textarea></label>"
        . "<label class=c style='margin:0 0 .8rem'><input type=checkbox name=quote value=1" . (!empty($f['quote']) ? ' checked' : '') . "> You can quote my comments on the ND Resources website</label>"
        . "<label class=f><span>If quoted, show me as (optional)</span><input type=text name=quote_as maxlength=80 placeholder='For example: Nurse prescriber, Leeds' value='{$h($f['quote_as'] ?? '')}'></label>"
        . "<p class=muted>Please don't include anything that could identify a patient. We never show your name or email unless you tell us how to show you above.</p>"
        . "<button>Send feedback</button></form>";
};
if (isset($_GET['feedback'])) {
    if (empty($pr['passed']) && !cpd_is_admin($email)) page('Not yet', $out . "<h1>Finish the course first</h1><p>You can give feedback once you have passed the quiz. <a href='$self?c=$cid'>Back to the course</a>.</p>");
    if ($post) {
        $rating = max(1, min(5, (int)($_POST['rating'] ?? 0)));
        $fb = ['rating' => $rating, 'helped' => dir_clean((string)($_POST['helped'] ?? ''), 2000), 'improve' => dir_clean((string)($_POST['improve'] ?? ''), 2000),
               'quote' => !empty($_POST['quote']), 'quote_as' => dir_clean((string)($_POST['quote_as'] ?? ''), 80), 'date' => gmdate('Y-m-d H:i')];
        $again = !empty($pr['feedback']);
        $pr['feedback'] = $fb; $save();
        @file_put_contents(cpd_sub('feedback') . '/feedback.jsonl', json_encode(['course' => $cid, 'email' => $email] + $fb, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n", FILE_APPEND | LOCK_EX);
        if (!cpd_is_admin($email)) dir_mail(CPD_TO, ($again ? 'Updated course feedback' : 'Course feedback') . ": {$course['title']} (" . str_repeat('★', $rating) . str_repeat('☆', 5 - $rating) . ")",
            "Course: {$course['title']}\nRating: $rating out of 5\nFrom: $email\n\nWhat helped most:\n" . ($fb['helped'] ?: '(blank)') . "\n\nWhat could be better:\n" . ($fb['improve'] ?: '(blank)')
            . "\n\nOK to quote on the website: " . ($fb['quote'] ? 'Yes' . ($fb['quote_as'] ? ", shown as: {$fb['quote_as']}" : ', no name given') : 'No') . "\n", $email);
        page('Thank you', $out . "<h1>Thank you for your feedback</h1><p class=ok>We read every comment and use it to improve the courses.</p><p><a class=btn href='$self'>Back to my courses</a></p>");
    }
    page('Feedback', $out . "<h1>Your feedback</h1>" . $feedbackForm(false));
}

// ---- Certificate PDF ----
if (isset($_GET['cert'])) {
    if (empty($pr['passed'])) page('Not yet', $out . "<h1>Pass the quiz first</h1><p><a href='$self?c=$cid&quiz=1'>Take the quiz</a>.</p>");
    if (empty($pr['cert'])) {
        if ($post && trim((string)($_POST['name'] ?? '')) !== '') {
            $c = ['id' => cpd_cert_id(), 'name' => dir_clean((string)$_POST['name'], 80), 'course' => $cid, 'title' => $course['title'], 'hours' => $course['hours'], 'date' => $pr['passed'], 'learner' => cpd_key($email)];
            cpd_cert_save($c);
            $pr['cert'] = $c['id']; $save();
            header("Location: $self?c=$cid&cert=1&dl=1", true, 303); exit;
        }
        page('Your certificate', $out . "<h1>Your certificate of participation</h1><p>Type your name as you want it on the certificate, for example with your professional title. You can't change it afterwards.</p>"
            . "<form method=post>$hidden<label class=f><span>Name on certificate</span><input type=text name=name required maxlength=80 autocomplete=name></label><button>Make my certificate</button></form>");
    }
    $c = cpd_cert_load($pr['cert']);
    if (!isset($_GET['dl'])) {
        page('Your certificate', $out . "<h1>Your certificate of participation is ready</h1><p class=ok>Certificate number <strong>{$h($c['id'])}</strong></p><p><a class=btn href='$self?c=$cid&cert=1&dl=1'>Download certificate of participation and reflective log (PDF)</a></p>"
            . "<p>Page 1 is your certificate of participation. The pages after it are your reflective log, with your own reflections from each lesson, which you can use as evidence for NMC revalidation, HCPC CPD, GPhC revalidation or appraisal.</p>"
            . "<p class=muted>Anyone can check it at " . CPD_SITE . "/learn.php?verify={$h($c['id'])}</p>"
            . (empty($pr['feedback']) ? $feedbackForm() : "<p class=muted>Thank you for your feedback. <a href='$self?c=$cid&feedback=1'>Change it</a>.</p>"));
    }
    $pdf = cpd_certificate_pdf($c, $course, $pr['reflections'] ?? []);
    header('Content-Type: application/pdf');
    header('Content-Disposition: attachment; filename="certificate-of-participation-' . $cid . '.pdf"');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    echo $pdf; exit;
}

// ---- Quiz ----
if (isset($_GET['quiz'])) {
    $quiz = $course['quiz'];
    if (count($pr['done'] ?? []) < $n && !cpd_is_admin($email)) page('Quiz', $out . "<h1>Finish the lessons first</h1><p>The quiz opens once you have read every lesson. <a href='$self?c=$cid&l=" . count($pr['done'] ?? []) . "'>Carry on</a>.</p>");
    if ($post) {
        $right = 0; $review = '';
        foreach ($quiz as $i => $q) {
            $a = isset($_POST["q$i"]) ? (int)$_POST["q$i"] : -1;
            $ok = $a === (int)$q['answer']; if ($ok) $right++;
            $review .= "<li><p><strong>{$h($q['q'])}</strong><br>" . ($ok ? "<span class=right>Correct.</span> " : "<span class=wrong>Not quite.</span> ") . "{$h($q['why'])}</p></li>";
        }
        $pct = (int)round(100 * $right / count($quiz));
        $pr['attempts'] = ($pr['attempts'] ?? 0) + 1;
        $pr['best'] = max($pr['best'] ?? 0, $pct);
        if ($pct >= CPD_PASS && empty($pr['passed'])) $pr['passed'] = gmdate('Y-m-d');
        $save();
        $passed = $pct >= CPD_PASS;
        page('Quiz result', $out . "<h1>" . ($passed ? 'Well done, you passed' : 'Not this time') . "</h1><p class=" . ($passed ? 'ok' : 'note') . ">You scored $right out of " . count($quiz) . " ($pct%). The pass mark is " . CPD_PASS . "%.</p>"
            . ($passed ? "<p><a class=btn href='$self?c=$cid&cert=1'>Get your certificate</a></p>" : "<p>Look back over the explanations below, then try again. There's no limit on attempts.</p><p><a class=btn href='$self?c=$cid&quiz=1'>Try again</a></p>")
            . "<h2>Answers explained</h2><ol>$review</ol>");
    }
    $form = '';
    foreach ($quiz as $i => $q) {
        $opts = '';
        foreach ($q['options'] as $j => $o) $opts .= "<label class=c><input type=radio name=q$i value=$j required> <span>{$h($o)}</span></label>";
        $form .= "<fieldset class=q><legend>" . ($i + 1) . ". {$h($q['q'])}</legend>$opts</fieldset>";
    }
    page('Quiz', $out . "<h1>End-of-course quiz</h1><p>" . count($quiz) . " questions. You need " . CPD_PASS . "% to pass, and you can try as many times as you like. Each answer is explained afterwards.</p><form method=post>$hidden$form<button>Check my answers</button></form>");
}

// ---- Lesson ----
$l = max(0, min($n - 1, (int)($_GET['l'] ?? 0)));
$lesson = $course['lessons'][$l];
if ($post) {
    $pr['reflections'][(string)$l] = dir_clean((string)($_POST['reflection'] ?? ''), 4000);
    if (!in_array($l, $pr['done'] ?? [], true)) $pr['done'][] = $l;
    $save();
    $next = $l + 1 < $n ? "$self?c=$cid&l=" . ($l + 1) : "$self?c=$cid&quiz=1";
    header('Location: ' . ((($_POST['go'] ?? '') === 'stay') ? "$self?c=$cid&l=$l&saved=1" : $next), true, 303);
    exit;
}
$steps = '';
foreach ($course['lessons'] as $i => $x) {
    $tick = in_array($i, $pr['done'] ?? [], true) ? '✓' : ($i === $l ? '›' : '');
    $steps .= "<li><span class=tick aria-hidden=true>$tick</span>" . ($i === $l ? "<strong>" . ($i + 1) . ". {$h($x['title'])}</strong>" : "<a href='$self?c=$cid&l=$i'>" . ($i + 1) . ". {$h($x['title'])}</a>") . "</li>";
}
$steps .= "<li><span class=tick aria-hidden=true>" . (!empty($pr['passed']) ? '✓' : '') . "</span><a href='$self?c=$cid&quiz=1'>Quiz and certificate</a></li>";
$reflection = $h($pr['reflections'][(string)$l] ?? '');
$isLast = $l + 1 >= $n;
page($lesson['title'], $out
    . "<details><summary>Lessons in this course</summary><ol class=steps>$steps</ol></details>"
    . "<p class=muted style='margin:1.2rem 0 .2rem'>Lesson " . ($l + 1) . " of $n · about {$lesson['minutes']} minutes</p><h1>{$h($lesson['title'])}</h1>"
    . (isset($_GET['saved']) ? "<p class=ok>Your reflection is saved.</p>" : '')
    . cpd_video_html($lesson['activities'] ?? [], "$self?c=$cid&media=module-" . (int)($lesson['activities']['video'] ?? 0))
    . "<div class=lesson>{$lesson['body']}</div>"
    . cpd_activities_html($lesson['activities'] ?? [], "$cid-$l")
    . "<form method=post class=reflect>$hidden<label class=f for=reflection><span>Reflect</span></label><p>{$h($lesson['reflect'])}</p>"
    . "<textarea id=reflection name=reflection maxlength=4000 placeholder='A few sentences is enough. Never include anything that could identify a patient.'>$reflection</textarea>"
    . "<p class=muted style='margin:.5rem 0 1rem'>Your reflections go into the reflective log with your certificate. Only you can see them.</p>"
    . "<div class=pager><button name=go value=next>" . ($isLast ? 'Save and go to the quiz' : 'Save and next lesson') . "</button><button class=quiet name=go value=stay>Save reflection</button></div></form>"
    . ($l > 0 ? "<p><a href='$self?c=$cid&l=" . ($l - 1) . "'>&larr; Previous lesson</a></p>" : ''));
