<?php
// BULLOK Properties: receives the two website forms and forwards them by email.
// Nothing is written to disk or to a database.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

const TO = 'hola@bullokproperties.es';
const FROM = 'hola@bullokproperties.es';

function out(int $code, array $body): void {
    http_response_code($code);
    echo json_encode($body);
    exit;
}
function field(string $key, int $max): string {
    $v = isset($_POST[$key]) && is_string($_POST[$key]) ? $_POST[$key] : '';
    $v = trim(str_replace("\0", '', $v));
    if (function_exists('mb_substr')) { $v = mb_substr($v, 0, $max, 'UTF-8'); } else { $v = substr($v, 0, $max); }
    return $v;
}
function oneline(string $v): string {
    return trim(preg_replace('/[\r\n\t]+/', ' ', $v));
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { out(405, ['ok' => false, 'error' => 'method']); }

// Only accept posts that come from our own pages.
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && !preg_match('#^https://(www\.)?bullokproperties\.es$#i', $origin)) { out(403, ['ok' => false, 'error' => 'origin']); }

// Hidden field that people never see or fill in; automated senders usually do.
if (field('website', 200) !== '') { out(200, ['ok' => true]); }
// A person needs a few seconds to fill in the form.
$elapsed = (int) field('elapsed', 12);
if ($elapsed < 3) { out(200, ['ok' => true]); }

$form   = field('form', 20) === 'dossier' ? 'dossier' : 'enquiry';
$name   = oneline(field('name', 120));
$email  = oneline(field('email', 200));
$lang   = in_array(field('lang', 5), ['en', 'es', 'de'], true) ? field('lang', 5) : 'en';
$stage  = oneline(field('stage', 120));
$dead   = oneline(field('deadline', 120));
$source = oneline(field('source', 120));
$msg    = field('msg', 4000);
$ok     = field('ok', 5);

if ($name === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || $ok === '') { out(422, ['ok' => false, 'error' => 'fields']); }
if ($form === 'enquiry' && $stage === '') { out(422, ['ok' => false, 'error' => 'fields']); }

if ($form === 'dossier') {
    $subject = 'Dossier request from the website';
    $body = "Someone asked for the case dossier.\n\nName: $name\nEmail: $email\nPage language: $lang\n";
} else {
    $subject = 'Property enquiry from the website';
    $body = "Name: $name\nEmail: $email\nPage language: $lang\nStage: $stage\nDeadline: " . ($dead !== '' ? $dead : '-')
          . "\nFound us through: " . ($source !== '' ? $source : '-') . "\n\n" . ($msg !== '' ? $msg : '(no message)') . "\n";
}
$body .= "\n--\nSent from the form on bullokproperties.es. Reply to this email to answer the sender.\n";

$headers = [
    'From: BULLOK website <' . FROM . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
];
$sent = @mail(TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-f' . FROM);
if (!$sent) { out(500, ['ok' => false, 'error' => 'mail']); }
out(200, ['ok' => true]);
