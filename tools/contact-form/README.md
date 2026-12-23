# Contact form: sending enquiries by email

GitHub Pages cannot send email, so the form on `/contact-us` posts to `contact.php`, a small script on Professor Lim's IONOS web space. The script emails each enquiry to the practice and keeps no copy. Formspark was considered and rejected on 23 Dec 2026: its terms forbid collecting health information.

**This repository is public.** The practice's email addresses and the mailbox password go only in `config.php` on IONOS.

## Setting it up

Needs: an IONOS package with PHP 8.1 or later, and a mailbox on Professor Lim's own domain to send from. IONOS requires the sender's domain to be in the contract.

1. In IONOS, create a sub-domain for the form with its own folder and an SSL certificate, and a mailbox to send from.
2. Upload `contact.php` and the folder `PHPMailer/` (the files `PHPMailer.php`, `SMTP.php` and `Exception.php` from `src/` of [PHPMailer](https://github.com/PHPMailer/PHPMailer) v7.5.0).
3. Copy `config.sample.php` to `config.php` in the same folder, and fill in the recipients, the mailbox and its password. Check the SMTP server name against the IONOS control panel.
4. In `contact-us/index.html`, replace `https://FORM-SERVICE-ENDPOINT` with the full https address of `contact.php`.
5. Send a test enquiry, and check that it reaches every recipient (look in junk mail too) and that Reply goes to the sender.

Until step 4 is done, the form shows "your message could not be sent" and the telephone number.

If enquiries stop arriving, check first whether the mailbox password was changed in IONOS.
