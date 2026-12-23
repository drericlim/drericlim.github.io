<?php
// Copy to config.php on IONOS and fill in there. NEVER commit config.php: this repository is public.
return [
    'recipients'       => ['first@example.com', 'second@example.com'],
    'mailbox'          => 'form@example.com',   // an IONOS mailbox on Professor Lim's own domain
    'mailbox_password' => '',
    'smtp_host'        => 'smtp.ionos.co.uk',
    'smtp_port'        => 587,
    'smtp_security'    => 'tls',
    'allowed_sites'    => ['https://www.drericlim.com', 'https://drericlim.com', 'https://drericlim.github.io'],
];
