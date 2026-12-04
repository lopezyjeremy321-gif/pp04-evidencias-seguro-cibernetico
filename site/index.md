---
title: "Cyber insurance evidence for Microsoft 365 users | Jeiperd"
description: "Answer your cyber insurance questionnaire with evidence: read-only checks of MFA, admins and forwarding, and an incident plan. From US$600. Ask by email."
url: "https://pp04-evidencias-seguro-cibernetico.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

## Why it matters

- Insurers now ask for MFA, EDR, restorable backups and an incident plan, and more of them verify instead of trusting a checkbox.
- A verified case: the insurer of the City of Hamilton (Canada) denied about CA$5 million in claims after the February 2024 ransomware attack because incomplete MFA was the root cause; the city carried the full recovery cost, about CA$18.3 million (CBC, Global News).
- A wrong answer on the questionnaire can cost more than the gap itself.

## Demo: “Clínica Dental Brisa (demo)”

A synthetic Microsoft 365 tenant for an invented Florida dental clinic with 18 users, exported in the real Graph and Exchange Online formats. Seeded on purpose: users without MFA, an admin without MFA, forwarding to personal mailboxes, MFA for all only in report mode, RDP open to the internet. Figures from verificacion/resultados.json.

**4**users without MFA found (1 is a global admin)

**2**rules forwarding mail to external mailboxes

**32**insurer questions mapped to evidence

**5 / 5**acceptance criteria met

Each questionnaire item with its current state, evidence and fix
| No. | Question | Status | Evidence | Fix |
| Q01 | Is MFA required for email access, including web and mobile? | Partial | The “MFA for all” policy exists but is report-only: it is not enforced.checked automatically | Switch the “MFA for all users” policy from report-only to on, after everyone has registered MFA. |
| Q02 | Do all users have a second factor registered? | Does not meet | 4 of 18 active users without MFA: recepcion, jose.ortiz, mateo.gil, it.externo.checked automatically | Register Microsoft Authenticator for each listed user (15 minutes each, in person). |
| Q03 | Is MFA required for every account with administrative privileges? | Does not meet | Admin without MFA registered: it.externo (Global Administrator). The admin MFA policy will ask them to register, and whoever has the password could do it first.checked automatically | Register phishing-resistant MFA (FIDO2 key or passkey) on every admin account today. |
| Q04 | Is MFA required for all remote network access (VPN, remote desktop, support tools)? | Does not meet | The practice software is managed over direct RDP, with no VPN or MFA.client's statement | VPN or gateway with MFA for all remote access; no direct RDP. |
| Q05 | Is legacy authentication (POP, IMAP, basic SMTP) that bypasses MFA blocked? | Does not meet | The policy blocking legacy authentication exists but is off.checked automatically | Turn on the conditional access policy that blocks legacy authentication. |
| Q06 | How many accounts hold global admin rights, and are they separate from daily-use accounts? | Partial | 2 global admins: admin.brisa, it.externo; without MFA: it.externo.checked automatically | Keep 2 global admins on admin-only accounts; give the vendor a lesser role with MFA. |
| Q07 | Are leavers' accounts disabled on their last day? | Partial | There is a leaver checklist, but a receptionist who left in 2025 kept a license until last month.client's statement | Disable the account and remove the license on the last day; review monthly. |
| Q08 | Do staff use an approved password manager? | Does not meet | Shared passwords live in a spreadsheet.client's statement | Business password manager (Bitwarden, 1Password) with shared vaults. |
| Q09 | Are there rules forwarding email to external mailboxes? | Does not meet | 2 rules forward to external mailboxes: facturacion → cobros.brisa@outlook.example; recepcion → recepcion.brisa@gmail.example.checked automatically | Delete the rules forwarding to personal mailboxes and tell each person why. |
| Q10 | Is automatic forwarding of email outside the organization blocked? | Does not meet | The outbound policy allows forwarding out (AutoForwardingMode = On).checked automatically | Set AutoForwardingMode to Off in the outbound spam policy. |
| Q11 | Does the domain have SPF, DKIM and DMARC with a quarantine or reject policy? | Partial | SPF ok, DKIM brecha, DMARC p=none.checked automatically | Turn on DKIM signing and move DMARC to p=quarantine after reviewing reports (see the DMARC lab, PP02). |
| Q12 | Is inbound email filtered for phishing, malicious attachments and links? | Meets | Microsoft Defender for Office 365 Plan 1 included in Business Premium.client's statement | — |
| Q13 | Is mailbox and tenant audit logging enabled? | Meets | Unified audit logging is on.checked automatically | — |
| Q14 | Do all endpoints and servers run a managed EDR (endpoint detection and response)? | Partial | Defender for Business on 15 of 18 devices; the X-ray PC and two laptops are missing.client's statement | Install EDR on the missing devices, including the X-ray PC. |
| Q15 | Are critical patches applied within 14 days? | Partial | Automatic Windows Update on workstations; the server is patched by hand monthly.client's statement | Automatic patching for the server too, with a weekly window. |
| Q16 | Are there systems past end of vendor support? | Does not meet | The X-ray PC still runs Windows 10 without ESU (end of support: October 14, 2025).client's statement | Buy ESU or isolate the device on its own network with no internet. |
| Q17 | Are laptop disks encrypted? | Partial | BitLocker on 10 of 12 laptops.client's statement | BitLocker on every laptop, recovery key escrowed in Entra ID. |
| Q18 | Is there an up-to-date inventory of devices and software? | Partial | Spreadsheet inventory, last updated in March.client's statement | Automatic inventory from Intune/Defender. |
| Q19 | Is remote desktop (RDP) or another admin service open to the internet? | Does not meet | Open to the internet per public data: 3389: RDP (escritorio remoto).checked automatically | Close port 3389 to the internet and provide remote access via VPN or a gateway with MFA. |
| Q20 | Do public services use current TLS with valid certificates? | Partial | TLSv1.3, but the certificate expires in 17 days.checked automatically | Renew the certificate or enable auto-renewal. |
| Q21 | How do vendors (practice software, IT) access your systems, and with MFA? | Does not meet | The practice-software vendor uses RDP and the IT provider unattended TeamViewer, both without MFA.client's statement | Vendor access only through a tool with MFA and recorded sessions. |
| Q22 | Are critical data backed up at least daily? | Meets | Daily backup of the practice database to the NAS (Veeam).client's statement | — |
| Q23 | Is there an offline or immutable backup copy? | Does not meet | The NAS sits on the same network and domain; no offline or immutable copy.client's statement | One copy off the network: immutable cloud storage or a rotated off-site disk. |
| Q24 | Are Microsoft 365 / Google Workspace mail and files backed up? | Does not meet | No backup of mail or OneDrive outside Microsoft.client's statement | Back up mail and OneDrive with a Microsoft 365 backup service. |
| Q25 | Has a full restore been tested in the last 12 months? How long did it take? | Meets | Test on 2026-11-20: Practice-software database (appointments, charts, billing) from the previous night's NAS backup; 47 minutes; verified by Ana Pérez, gerente (demo).checked automatically | — |
| Q26 | Does staff receive security training at least yearly? | Does not meet | No training in the last 12 months.client's statement | Yearly 45-minute training in Spanish and English, with attendance records. |
| Q27 | Are phishing simulations run? | Does not meet | Never.client's statement | Quarterly simulation with the Defender simulator included in the license. |
| Q28 | Is there a written, tested incident response plan? | Does not meet | No written plan. This pack's template is provided to complete.client's statement | Complete the plan template (plantillas/) and run a one-hour tabletop. |
| Q29 | Are bank-detail changes and new payments confirmed by phone on a known number? | Does not meet | Vendor bank changes are accepted by email.client's statement | Written rule: every bank change is confirmed by calling a known number. |
| Q30 | Do you know whom to call (insurer, counsel, IT) during an incident? | Partial | The insurer's number is known; counsel and the response firm are not.client's statement | Printed incident contact list, also in the plan. |
| Q31 | How many personal or health records do you hold, and where? | Meets | About 6,200 patients in the practice software (local server) and X-rays on the NAS.client's statement | — |
| Q32 | Which critical vendors hold your data, and do contracts include security clauses? | Partial | Contract with the practice-software vendor; no security clauses with the IT provider.client's statement | Add security and breach-notice clauses to contracts. |

### Downloads

- [Evidence pack, English (PDF)](https://pp04-evidencias-seguro-cibernetico.vercel.app/informes/paquete_en.pdf)
- [Evidence pack, Spanish (PDF)](https://pp04-evidencias-seguro-cibernetico.vercel.app/informes/paquete_es.pdf)
- [Incident response plan template EN/ES](https://pp04-evidencias-seguro-cibernetico.vercel.app/plantillas/PLAN-RESPUESTA-INCIDENTES.md)
- [70-second video (text on screen)](https://pp04-evidencias-seguro-cibernetico.vercel.app/media/demo.mp4)

### Also tested on a real domain

The external checks (SPF, DKIM, DMARC, TLS and public port data) ran against jeiperdservices.com, Jeremy's own domain: SPF ok, DKIM ok, DMARC ok (p=quarantine), TLS ok, risky ports open: none.

## How it works

- The client's admin approves a read-only app (Microsoft Graph) or token (Google Admin SDK). Exchange settings are exported with Get-* cmdlets only.
- The parsers read who has MFA, who is an admin, conditional access (and whether it is enforced or only reporting), forwarding rules and audit logging.
- Passive external checks of the domain: SPF, DKIM, DMARC, TLS and public data on exposed ports (nothing is scanned).
- The client records a restore test and answers what can't be read automatically (EDR, backups, training, payments), each with an attachment.
- Each insurer question gets a status, the evidence and the fix, in a PDF in English and Spanish, plus an incident response plan template.

### Who it is for

The manager of a Florida dental clinic who has to renew the policy and just received a 40-question questionnaire. Best sold as a second step or through the clinic's IT provider or broker, never cold: it needs admin consent.

## Price

Evidence pack for up to 50 users: from US$600, including the restore-test guide and the incident plan template filled in with you. MSPs: white-label rate per tenant.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## What this is not

- Not insurance advice and no guarantee of coverage. It documents the technical state on a date; what to answer is the client's decision with their broker.
- Read-only. No permission that writes, ever. Credentials live in .env, never in the repository; client data stays out of git.
- The clinic, its users and its domain are invented; no real tenant was used. The live connectors are written and unit-tested but have not run against a real tenant yet.

[GitHub](https://github.com/lopezyjeremy321-gif/pp04-evidencias-seguro-cibernetico)

## Frequently asked questions

### How much does a cyber insurance evidence pack cost for a small business?

From US$600 for up to 50 users, including the restore-test guide and the incident plan template filled in with you. MSPs get a white-label rate per tenant.

### Does the evidence check need write access to our Microsoft 365 or Google Workspace?

No. Your admin approves a read-only app (Microsoft Graph) or token (Google Admin SDK), Exchange settings are exported with Get-* cmdlets only, and no permission that writes is ever used.

### What do I need to provide for the cyber insurance evidence pack besides admin consent?

A recorded restore test and answers to what can't be read automatically, such as EDR, backups, training and payments, each with an attachment.

### Will the evidence pack make sure my cyber insurance claim is covered?

No. It is not insurance advice and it does not promise coverage; it documents the technical state on a date, and what to answer is your decision with your broker.

### Does the domain check scan my network for open ports?

No. The external checks of SPF, DKIM, DMARC, TLS and exposed ports are passive and use public data; nothing is scanned.

### Is Clínica Dental Brisa a real client?

No. The clinic, its users and its domain are invented and no real tenant was used; the live connectors are unit-tested but have not run against a real tenant yet.

### What is a cyber insurance evidence pack, in plain terms?

It is a PDF that takes each typical insurer question and shows the actual state, the evidence and the gap with its fix. It is built from read-only checks of Microsoft 365 or Google Workspace and of your domain.

### Who is the cyber insurance evidence pack meant for?

Businesses of 5 to 50 people, their IT providers and their insurance brokers. The typical case is a clinic manager renewing a policy who just received a long security questionnaire.

### Which Microsoft 365 settings does the evidence check read?

Who has MFA registered, who holds admin roles, conditional access policies and whether they are enforced, inbox forwarding rules, the outbound forwarding policy and audit logging.

### Does the evidence pack work with Google Workspace or only with Microsoft 365?

Both are supported: Microsoft 365 through a read-only Graph app and Google Workspace through a read-only Admin SDK token. Testing the Workspace connector on a test domain is still listed as pending.

### Why does an MFA policy in report-only mode count as only partial?

Report-only logs what the policy would do but does not enforce it, so people can still sign in without MFA. It is a common mistake, so the pack marks it partial instead of met.

### Why is an admin without MFA flagged even when there is an MFA policy for admins?

If the admin has no method registered, whoever has the password can register their own method first. The pack marks it as not met and suggests phishing-resistant MFA, such as a FIDO2 key or a passkey.

### Why do forwarding rules to personal mailboxes matter for cyber insurance?

They send company mail, possibly with patient or billing data, outside your control, and attackers often set them up after taking over a mailbox. The pack lists each rule it finds and where it forwards.

### What is legacy authentication, and why should a small business block it?

It covers older protocols such as POP, IMAP and basic SMTP that cannot ask for MFA, so a stolen password alone is enough to get in. The pack checks whether the policy that blocks them is turned on.

### Does the evidence pack check SPF, DKIM and DMARC on my domain?

Yes. It reads your public DNS records and reports whether DMARC is at quarantine or reject; a p=none policy shows as partial, with the steps to move forward.

### How does the pack know if remote desktop is open to the internet without scanning me?

It reads public data on exposed ports from Shodan InternetDB, so nothing is sent to your network. In the demo it found RDP open on port 3389.

### What does the TLS check on my public site look for?

It opens a normal TLS connection and reports the protocol version and when the certificate expires. In the demo the protocol was fine but the certificate expired in 17 days.

### Which insurer questions are checked automatically and which ones do I answer myself?

Of the 32 questions, 12 are checked automatically from the exports and external checks. The rest, such as EDR, backups, training and payment checks, are your statement with an attachment.

### How does the report separate what was verified from what I declared?

Each answer is labeled either checked automatically or client's statement, so your broker can see which evidence came straight from the systems.

### Are the 32 questions copied from a specific insurer's form?

No. They are my own wording of what small-business questionnaires usually ask, grouped by topic, and each insurer's form is mapped onto them.

### What topics do the insurer questions in the pack cover?

MFA, accounts, email, devices, network, backups, people, incidents and data: from admin accounts and patching to offline backups and confirming bank changes by phone.

### What is a restore test, and how do I record one for the insurer?

You restore real data from a backup and note what was restored, from which backup, how long it took and who checked it. In the demo, the practice database was restored in 47 minutes.

### Why do cyber insurers ask about offline or immutable backups?

Ransomware often tries to encrypt or delete backups it can reach on the same network. A copy off the network or on immutable storage survives that, so the pack marks a gap if your only copy sits on the same network.

### Do I need a separate backup of Microsoft 365 mail and OneDrive files?

The pack asks about it and marks a gap when mail and files have no backup outside Microsoft. The suggested fix is a Microsoft 365 backup service.

### What does the incident response plan template include?

Who decides and whom to call, step-by-step actions for ransomware and for a compromised mailbox or payment fraud, a payment verification rule and what to do afterward. It is meant to be printed and kept off the network.

### Why should bank-detail changes be confirmed by phone?

Payment fraud often starts with an email asking to change a vendor's bank account. A written rule to call a number you already had, never the one in the email, is a simple control questionnaires ask about.

### What is EDR, and does the pack verify it on our devices?

EDR, endpoint detection and response, watches devices for malicious behavior. Today the pack records it as your statement with an attachment; reading it directly from Defender for Business is pending.

### Do you apply the fixes in our tenant, or just tell us what to change?

The check is read-only, so each gap comes with a concrete fix that you or your IT provider apply, such as turning a policy from report-only to on or deleting a forwarding rule.

### Can my IT provider resell the evidence pack under their own brand?

Yes. MSPs get a white-label rate per tenant, and the pack is meant to reach clients through their IT provider or broker.

### Why is the evidence pack not sold cold to businesses?

It needs a tenant admin to consent to a read-only app, so it works best as a second step introduced by someone the business already trusts, such as its IT provider or broker.

### Where are the credentials for the read-only app kept?

In a local .env file, never in the repository, and client data stays out of git.

### Can we remove the read-only access once the evidence pack is done?

Yes. Your admin can withdraw consent for the app from the admin center whenever they choose; the delivered report does not depend on keeping that access.

### Will the evidence check change any setting in our Microsoft 365 tenant?

No. The connectors only send GET requests and the Exchange export only runs Get-* cmdlets, and the unit tests check that the connector never sends anything else.

### What does our admin actually have to do for the Microsoft 365 check?

Approve the read-only Graph app and run the Exchange export script, which only uses Get-* cmdlets. Everything else is read from the cloud tenant and from public domain data.

### Can I see a sample evidence pack before ordering one?

Yes. The page has the demo clinic's pack as PDFs in English and Spanish, the incident plan template and a 70-second video.

### Has the domain check been tried on a real domain?

Yes, on jeiperdservices.com, Jeremy's own domain: SPF, DKIM and TLS were fine, DMARC was at quarantine and no risky ports were open.

### What did the demo find in the invented dental clinic's tenant?

4 of 18 active users without MFA, one of them a global admin, 2 rules forwarding to personal mailboxes, MFA for all only in report mode and RDP open. Result: 5 questions met, 11 partial and 16 not met.

### Are disabled accounts and guest users counted as missing MFA?

No. Disabled accounts and guests are ignored, so they do not inflate the count of users without MFA.

### Does the pack record how many patient or personal records we store?

Yes, as your statement: how many personal or health records you hold and where. In the demo, about 6,200 patients in the practice software on a local server.

### What does the pack say about an old Windows 10 PC running medical equipment?

It is flagged as a system past vendor support if it has no extended updates. The suggested fix is to buy ESU or isolate the device on its own network with no internet.

### How does vendor remote access show up in the evidence pack?

You state how vendors connect. In the demo, direct RDP and unattended TeamViewer without MFA were marked not met, with the fix of a tool that has MFA and records sessions.

### Is the evidence pack code open source?

Yes, the code is published on GitHub under the MIT license.

### Is the evidence pack in English and Spanish?

Yes. You get the pack in both languages, and the incident plan template is bilingual too.

### How do I order an evidence pack, and what time zone do you work in?

Book a 15-minute call from the page or write to jeremy@jeiperdservices.com. I work from the Dominican Republic, UTC-4.

### Can I cancel the evidence pack after paying?

Yes. If you cancel before work starts you get back what you paid minus payment processor fees; once work has started, the work done up to that day is charged.

### What happens to our tenant data after the pack is delivered?

It is used only for the agreed work, never published or kept in public repositories, and deleted 30 days after the work ends unless you ask otherwise in writing.

### Will an evidence pack lower my cyber insurance premium?

Nobody can promise that; the premium is the insurer's decision. The pack documents your technical state on a date so you and your broker answer the questionnaire with evidence.

### What if I already ticked yes on a question where the setting is only partial?

That is the case the pack is built to catch, since a wrong answer can cost more than the gap itself. Talk to your broker about how to correct it; this is not insurance or legal advice.

### Has an insurance broker reviewed the 32 questions?

Not yet. Having a broker or an MSP check that the questions match the forms they see is listed as pending in the repository.

### How long does it take to fix the users without MFA?

In the demo's fix list, registering Microsoft Authenticator takes about 15 minutes per user, done in person. The policy is switched on after everyone has registered.
