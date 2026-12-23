# boAt Warranty Asha

**Call Asha:** https://juilymore.github.io/boat-voice-agent/ · [One-page note](one_pager/README.md) · [Call recording](https://drive.google.com/file/d/1iQ5_1kkW5pW4lGYWe3V4ikcD7eJxmtaX/view)

**Known limit:** calls do not always end by themselves. The 20 s silence hang-up is the backstop.

Inbound voice agent on Bolna: verifies the caller, checks warranty, books a free replacement pickup, or raises a ticket.
Mesa School case study by Juily More, Section A. Mock API and mock data. Not affiliated with or endorsed by boAt.

**Status:** the agent is created and saved in the Bolna dashboard. Agent ID `85e52368-2542-47f0-84af-54a31fba7e96`. Text-chat tests have started (results in `eval_set.xlsx`, transcripts in `transcripts/`); voice tests are pending. On 23 December 2026 the handoff rules and call settings were changed, saved and read back (see `DECISIONS.md`).

**Public call page:** https://juilymore.github.io/boat-voice-agent/ (repo https://github.com/juilymore/boat-voice-agent; only `index.html` and `.gitignore` are pushed). No call has been made from it yet.

All six saved tools hold the class sandbox token (checked in the dashboard). The token is not stored in this folder.

## Flow

```mermaid
flowchart TD
    A[Phone + pincode] --> V[verify_customer]
    V -- number not found --> A1[Ask to check mobile number]
    V -- verified false --> A2[Ask pincode again]
    A1 -- fails again --> H[Offer a human, then raise_ticket]
    A2 -- fails again --> H
    V -- order status only --> O[get_order_status]
    V --> P[Product and fault] --> W[check_warranty]
    W -- not eligible --> T
    W -- replacement exists --> E[Read number and pickup; book nothing]
    W -- eligible --> S[get_pickup_slots]
    S -- no slots --> T
    S --> C{Clear yes to read-back?}
    C -- no --> S
    C -- yes --> B[book_replacement] --> R[Read RPL number; say email sent - simulated]
    X[Damaged, wrong item, refund, angry, human, safety] --> T[raise_ticket]
    T --> L[Say transfer line, end call]
```

## Files

| File | What it is |
|---|---|
| `system_prompt.txt` | The system prompt |
| `tools/*.json` | Six tools; token shown as `<SANDBOX_TOKEN>` |
| `setup_bolna.py` | Optional API check of the saved agent (not run against Bolna) |
| `eval_set.xlsx` | 39 test rows, summary formulas and a fix log |
| `test_script.md` | The first 12 test calls: what to say and pass rules |
| Pitch deck | 10 slides in Google Slides, not in this repo |
| `backup/` | Earlier eval set, deck and prompt |

## Sandbox token

The six tools in Bolna use `Bearer` plus the token from the case PDF (page 5). If you re-add a tool from `tools/`, replace `<SANDBOX_TOKEN>`, then click **Save agent**: submitting the tool alone does not save it. Do not put the real token in this repo.

## Saved settings (read back from the dashboard)

| Setting | Value |
|---|---|
| LLM | OpenAI gpt-5.4-mini, temperature 1 (locked), max 250 tokens, verbosity and reasoning effort Low |
| Transcriber | Deepgram `nova-3`, Hindi, endpointing 250, product keywords |
| Voice | ElevenLabs Eleven Turbo v2.5, "Tripti - Calm and Clear" (the dashboard default for Hindi) |
| Linear delay / words to interrupt | 350 ms / 2 |
| User online detection | On, after 8 s |
| Noise cancellation / ambient noise | On at 85 / None |
| Final message | "Thank you." |
| Hangup | By prompt; also after 20 s of silence; call limit 300 s |
| Cost shown | $0.06 per minute (Standard rate) |

The silence timeout, call limit and noise settings were not in the brief; they are my choice, for callers in noisy places.

To check the agent through the API after saving (needs `SANDBOX_TOKEN` set, and asks for the Bolna key at a hidden prompt):

```powershell
py setup_bolna.py --verify
```

## Manual checks

- [x] Prompt, settings and six tools saved; no Transfer Call tool.
- [x] Sandbox token in all six saved tools.
- [ ] Transcriber understands Hindi and English in the same call.
- [x] `raise_ticket` works with no order ID (seen in chat tests: sent empty, ticket created).
- [ ] Hindi voice sounds right; IDs are read one character at a time.
- [ ] One web call end to end (test 1), then read the tool calls in Call History.
- [ ] You have a link the grader can open; put it on slide 4 with the recording.
- [ ] Fill slide 7 pass/fail and latency from real calls only.

## Testing

Run the calls in `test_script.md` first, and record every result in `eval_set.xlsx`. Release needs every Critical row and all 13 official tests to pass.

Copies in Google Drive (private; edits there do not change the files here):

- [Eval set](https://docs.google.com/spreadsheets/d/1NeAhuhw6Vseb5z256SmYV2zeZwwP_H8V_hGkIadWzyU/edit)
- [Pitch deck](https://docs.google.com/presentation/d/116liaWXIIDLqFVXBYgq9xERweDK3vL7JzyZmj2MmhRE/edit)

## Limits

- The API has no safety reason for tickets, so smoke, fire or injury cases are sent as `other` and come back as P2. boAt should add a safety reason before going live.
- Pilot improvement: the safety reply asks "Are you safe?" but says nothing if the answer is no. Add "If you are not safe, move away and call 112".
- Pilot improvement: slot lists can be long. In a voice call one reply listed five pickups. Offer two or three, then ask.
- Pilot improvement: Asha can reply while the caller is still saying their mobile number. Wait for all 10 digits.
- The confirmation email is simulated. Nothing is sent, but the caller is told it was.
- No live transfer: the agent raises a ticket, says the transfer line and ends the call.
- No Telegram or email integration.
- Verification is phone plus pincode only.
- The order tools accept any order ID and do not check who is asking. Only the prompt and tool descriptions stop Asha using another customer's ID. The real fix is an ownership check in the API.
- Mock API and mock data. A booking may change later results for the same order (not tested).
