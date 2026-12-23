<?php
// Receives the contact form on drericlim.com and emails it to the practice.
// Runs on Professor Lim's IONOS web space. It keeps no copy of any message.
// The addresses and mailbox password live in config.php, on IONOS only: never in this public repository.
declare(strict_types=1);
ini_set('display_errors', '0');

require __DIR__ . '/PHPMailer/PHPMailer.php';
require __DIR__ . '/PHPMailer/SMTP.php';
require __DIR__ . '/PHPMailer/Exception.php';
$config = require __DIR__ . '/config.php';

const TOPICS = [
    'consult'  => 'A private consultation',
    'care'     => 'My care or treatment',
    'research' => 'Research and clinical trials',
    'teaching' => 'virtual Grand Rounds or teaching',
    'media'    => 'Media or speaking',
    'other'    => 'Something else',
];
const SCANS = ['yes' => 'Yes', 'no' => 'No', 'unsure' => 'Not sure'];

// The page asks for JSON; a browser without JavaScript gets a short page instead.
function finish(int $status, string $text): never
{
    http_response_code($status);
    header('Cache-Control: no-store');
    if (str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json')) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $status === 200, 'message' => $text]);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        echo '<!DOCTYPE html><html lang="en-GB"><meta charset="UTF-8"><meta name="viewport" content="width=device-width">'
            . '<meta name="robots" content="noindex"><title>Contact Professor Eric Lim</title>'
            . '<body style="font:17px/1.6 sans-serif;max-width:34em;margin:4em auto;padding:0 1em"><p>' . htmlspecialchars($text)
            . '</p><p><a href="https://www.drericlim.com/contact-us">Back to the website</a></p></body></html>';
    }
    exit;
}

function field(string $name, int $max): string
{
    $value = $_POST[$name] ?? '';
    if (!is_string($value) || !mb_check_encoding($value, 'UTF-8') || mb_strlen($value) > $max) {
        finish(422, 'Please check your details and try again.');
    }
    return trim($value);
}

function line(string $name, int $max): string
{
    return trim(preg_replace('/[\x00-\x1F\x7F]+/', ' ', field($name, $max)));
}

$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
header('Vary: Origin');
if (!in_array($origin, $config['allowed_sites'], true)) {
    finish(403, 'Please send your message from the contact page.');
}
header('Access-Control-Allow-Origin: ' . $origin);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Allow: POST');
    finish(405, 'Please send your message from the contact page.');
}

$thanks = 'Thank you. Your message has been sent and we will reply by email or phone.';
if (field('website', 500) !== '') {
    finish(200, $thanks); // hidden field: only automated senders fill it in
}

$topic   = TOPICS[line('topic', 20)] ?? null;
$first   = line('first_name', 100);
$last    = line('last_name', 100);
$email   = line('email', 254);
$phone   = line('phone', 50);
$scans   = SCANS[line('scans', 20)] ?? null;
$message = field('message', 10000);
if ($topic === null || $first === '' || $last === '' || $message === '' || line('consent', 10) === ''
    || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    finish(422, 'Please check your details and try again.');
}

$body = "Enquiry: $topic\nName: $first $last\nEmail: $email\nPhone: " . ($phone ?: 'not given') . "\n";
if ($topic === TOPICS['consult']) {
    $body .= 'Already had a scan or diagnosis: ' . ($scans ?? 'not answered') . "\n";
}
$body .= "\nMessage:\n$message\n\n--\nSent from the contact form on drericlim.com. Reply to this email to answer $first directly.\n";

try {
    $mail = new PHPMailer\PHPMailer\PHPMailer(true);
    $mail->isSMTP();
    $mail->Host       = $config['smtp_host'];
    $mail->Port       = $config['smtp_port'];
    $mail->SMTPSecure = $config['smtp_security'];
    $mail->SMTPAuth   = true;
    $mail->Username   = $config['mailbox'];
    $mail->Password   = $config['mailbox_password'];
    $mail->Timeout    = 20;
    $mail->CharSet    = 'UTF-8';
    $mail->setFrom($config['mailbox'], 'drericlim.com contact form');
    foreach ($config['recipients'] as $address) {
        $mail->addAddress($address);
    }
    $mail->addReplyTo($email, "$first $last");
    $mail->Subject = "Website enquiry: $topic";
    $mail->Body    = $body;
    $mail->send();
} catch (Throwable $e) {
    error_log('Contact form: email not sent (' . get_class($e) . ')'); // no patient details in the log
    finish(502, 'Sorry, your message could not be sent. Please try again, or call us.');
}
finish(200, $thanks);
