---
name: comment_dm_lead_delivery
description: Design and test a keyword comment to direct message delivery flow by verifying the reachable channel, the executor and its real capabilities on each account before promising gates or file delivery.
---

# Comment to DM Lead Delivery

Use this when a post invites people to comment a keyword to receive a file, checklist, link or other material, and when designing, configuring or testing the delivery flow behind that call to action.

## Start from the identity you actually have

- Deliver in the same channel where the person commented unless you already hold a verified contact for another channel. A comment gives you a social account to message, not a phone number, email address or messaging app contact.

- Move delivery to WhatsApp, email or SMS only when the person supplied that contact and agreed to receive the material there. o agenter write a call to action that promises delivery on a channel you cannot reach the commenter on.

- Keep the public call to action, the caption, the on-screen text and the spoken script naming the same delivery channel. Change all of them together when the channel changes.

## Name the executor for each account

- Write down, per account, who or what executes each step before promising the flow. The user, Muse, a connected automation tool and a manual reply are different executors with different abilities.

- Check what the user's own systems already do on each account before designing around them. A tool active on one profile may be inactive, unconfigured or unable to run the same flow on another.

- Verify each capability in the actual executor instead of assuming it from the platform. Keyword matching, public comment replies, direct messages, buttons or quick replies, follower checks, file attachments and link delivery each need their own confirmation.

- Mark every unverified capability as still to confirm in the plan and in any message to the user. Present the flow as designed, not as working, until a live test proves each step.

## Design gates only from verified abilities

- Add a confirmation step before delivery when the executor supports it, with a button where buttons exist and a typed reply keyword where they do not. Keep the wording of each message and button ready to paste into the configuration.

- Add a follower gate only when the executor can actually check whether the person follows the account they commented on. When it cannot, drop the gate for that account and ask for the follow without blocking delivery, instead of promising a check nobody performs.

- Prepare the material in a form the executor can send. When file attachments are unsupported, deliver pages as images, a download link or copyable text, and say which form was chosen.

- Reply publicly to the keyword comment telling the person to check their direct messages, so the delivery is visible to other readers and the commenter knows where to look.

## Test both branches before announcing

- Test with distinct keywords for each branch when the trigger allows it, so a follower test and a non-follower test can be told apart. Check first whether the trigger matches an exact keyword or a contained word, since that decides whether test variants fire at all.

- Run the non-follower branch and the follower branch separately. Confirm what each one receives, and confirm the material is withheld where a gate is supposed to withhold it.

- Watch for an automation that is already active before sending anything yourself. A reply that arrives seconds after the test comment means another system executed, and duplicating its messages corrupts the test.

- Report the test by step, naming which executor acted, what arrived in the comment and in direct messages, and which branch or capability remains untested.

## Ferramentas relacionadas

- Instagram for reading comments and followers on the account that posted.

- Instagram Messages for reading and sending the direct messages that carry the material.

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.

## Alternatives for better results

- Put a useful prompt, worksheet or next step inside the delivered material itself, so the file helps the person act on it instead of only listing points.

- Offer the follow as an optional button on the delivery message when no follower gate exists, which earns follows without blocking anyone.
