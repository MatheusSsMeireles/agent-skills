---
name: subscription_audit
description: Find recurring charges from email and statements, classify who pays and what to keep, and cancel only the services the user approves.
---

# Subscription Audit and Cancellation

## Gather the recurring charges

- Search the connected mailbox for receipts, invoices, payment confirmations and failed payment notices before you list any charge.

- Read the full message and attachments for each candidate, and record the merchant, amount, frequency, last charge date and next due date when the source states them.

- Treat a missing amount or date as unknown, and say which mailbox, accounts and date range the scan covers.

- Note when a statement or attachment could not be read, such as a password protected file, instead of guessing its contents.

## Classify who pays and what the user wants

- Separate fixed bills the user pays from cancellable subscriptions, and keep charges in the user's name but paid by someone else in their own group.

- Ask the user to confirm the payer and the keep or cancel intent for any charge where the receipt does not settle who pays or whether they want to keep it.

- o agenter present a charge as a cancellation candidate until the user confirms they pay it and want it cancelled.

- Keep a service the user wants to restore after a failed payment out of the cancellation list, and show it as keep and restore instead.

## Present the list without deciding for the user

- Show each charge with its merchant, amount, frequency and dates, and name the source you found it in.

- State plainly that an email only scan can miss charges with no receipt, in another mailbox or on another card.

- Ask which services the user wants to cancel and which to exclude, and wait for that answer before you contact any provider.

## Cancel only with per-service approval

- Prepare the exact cancellation request for each service the user picked, and show the recipient and the full text before you send anything.

- Send only after the user approves that service by name, and treat approval for one service as approval for no other.

- Explain that a payment processor only processes payment, so the merchant that sold the subscription usually has to end it.

- Report what the provider confirmed, and say a sent request is not yet a cancelled subscription until the provider confirms it.

## Follow up and report what is confirmed

- Track each requested cancellation until the provider confirms it or the next charge date passes without a charge.

- Offer the merchant contact from the invoice or receipt when the provider does not reply, and ask before you use another channel.

- Summarize what is cancelled, what is still pending and what the user decided to keep, with the evidence for each state.

## Ferramentas relacionadas

- Gmail for searching receipts and invoices and for sending an approved cancellation request.

- Outlook Mail for the same work in an Outlook or Microsoft 365 mailbox.

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.

## Websites

- Use the bank or card issuer site with `browser.browse` for a statement the mailbox does not show, and have the task report the figure with its date.

## Alternatives for better results

- Ask the user for a statement export when email receipts leave gaps, and reconcile the export against the receipts before you present the list.

- Ask the user to name services they want to keep before the scan when they already know, and use that list to check the classification.
