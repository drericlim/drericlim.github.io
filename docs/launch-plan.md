# Launch plan: moving drericlim.com to the new site

**Launched on 24 December 2026**, on Professor Lim's go-ahead at 11am: domain moved at about 11:10am, HTTPS enforced at 11:16am. This file is kept as the record of what was changed and for the undo steps at the end.

## Where things stand (checked 23 December 2026)

- The domain's settings (DNS) are managed at **IONOS** (nameservers `ns1097.ui-dns.*`), in Professor Lim's account.
- Website records before the launch, which are also what the undo needs:

| Type | Host | Value | TTL |
|---|---|---|---|
| A | `@` (drericlim.com) | `198.185.159.144` (Squarespace) | 3600 |
| CNAME | `www` | `ext-cust.squarespace.com` | 3600 |

- **Email records, never to be changed:** MX `mx00.ionos.co.uk` and `mx01.ionos.co.uk`; the TXT record starting `v=spf1`; CNAMEs `_dmarc`, `autodiscover`, `s1-ionos._domainkey`, `s2-ionos._domainkey`, `s42582890._domainkey`; TXT `mailjet._domainkey` and `mailjet._d225bcc2`. Leave the `ftp` A record, `_domainconnect`, the TXT `_github-pages-challenge-drericlim` and the two CNAMEs to `verify.squarespace.com` (needed for an undo) too. Do not change the nameservers.
- There are no AAAA or CAA records on the domain.

## A day or more before (steps 1 and 2 done 23 December 2026)

1. Lower the TTL of the two website records above to 5 minutes (values unchanged), so that the change, and any undo, take effect quickly.
2. Verify the domain with GitHub: owner of the `drericlim` account or organisation, Settings, Pages, Add a domain, `drericlim.com`. Add the TXT record it shows (host `_github-pages-challenge-drericlim`) at IONOS. This stops anyone else claiming the address.
3. Check nobody has other work half finished in the repository, and that the latest Pages build succeeded.

## Launch

1. **Claude:** set `launched: true` in `_config.yml` and push to `main`. Check the test site now shows `index, follow` and that `/robots.txt` names the sitemap.
2. **GitHub:** repository Settings, Pages, Custom domain: `www.drericlim.com`, Save. GitHub adds a `CNAME` file by itself. The test address now forwards to www.drericlim.com, which is still the old site until step 3, so go straight on.
3. **IONOS:** Domains & SSL, drericlim.com, DNS.
   - Change the A record for `@` from `198.185.159.144` to `185.199.108.153`, and add three more A records for `@`: `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
   - Change the CNAME for `www` from `ext-cust.squarespace.com` to `drericlim.github.io`.
   - IONOS trap: adding an A record for `@` also adds the same record for `www` unless told not to, and deletes the `www` CNAME. That happened on the day; the `www` A records were deleted and the CNAME added again.
   - Do not activate the IONOS SSL certificate: GitHub supplies the certificate.
   - Touch nothing else.
4. **GitHub:** when Settings, Pages offers it, tick **Enforce HTTPS**. The security certificate can take from minutes to 24 hours; until it is ready some visitors may see a browser security warning.

## Checks after launch

Done on 24 December 2026, including a test message through the contact form, which Professor Lim confirmed works. Still to do, by him: the email test and Google Search Console.

- `https://www.drericlim.com/` and `https://drericlim.com/` both open the new site, with a padlock.
- Old addresses: `/re-constructions-surgery`, `/grand-rounds-2023`, `/my-personal-assistant`, `/what-i-do`.
- `/sitemap.xml` and `/robots.txt` open; a page's source says `index, follow`.
- A test message from the contact form arrives. Every film plays on `www.drericlim.com`: About, an archive lecture, and each patient page that has one (the patient films cannot play on the test address).
- An email sent to an address at drericlim.com, and a reply from it, both arrive.
- Submit `https://www.drericlim.com/sitemap.xml` in Google Search Console.
- The nightly Drive script needs no change: the test address forwards to the new one and it accepts `index, follow`.
- Update "Status" in `README.md`, `CLAUDE.md` and section 1 of the managers' guide.

## Undo

1. IONOS: put back the two records in the table above, and delete the three extra A records.
2. GitHub: Settings, Pages, Custom domain, Remove (this also removes the `CNAME` file).
3. Claude: set `launched: false` in `_config.yml`.

The old site is back within about an hour (5 minutes if the TTL was lowered). This works only while the Squarespace subscription is active and drericlim.com is still connected there, so **do not cancel Squarespace or disconnect the domain before 24 March 2027**. Save copies of the old news articles before cancelling.
