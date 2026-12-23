# Decisions

## 23 December 2026: handoff fix and call settings

Why: tests 35, 11b, 11e, 19 and 23 pointed at the handoff. A caller told "I'm transferring you" with no ticket is lost.

### Prompt
- HANDOFF rewritten as four steps: get number and order; ask once; safety raises a ticket without asking; ticket number before the transfer line.
- For a ticket, "ok", "haan" or "theek hai" is enough. Booking still needs a clear yes.
- Not found: first ask to check the mobile number only; second time, say no order was found and ask if they want a person.
- **Rejected:** making the order ID compulsory. An upset or unverified caller may not have it.
- Previous prompt: `backup/system_prompt_v3.txt`.

### Settings (callers ring from noisy places; calls must not cut off early)

| Setting | Before | After |
|---|---|---|
| Noise cancellation | Off | On, 85 |
| Ambient noise | office-ambience | None |
| Words to interrupt | 2 | 2 |
| Endpointing | 250 ms | 250 ms |
| Linear delay | 450 ms | 450 ms |
| Total call limit | 600 s | 300 s |
| Hang up on silence | 25 s | 20 s |
| "Are you still there?" | 10 s | 8 s |

Read back after saving and reloading: settings match; prompt text matches `system_prompt.txt`.

### Retest results (text chat)

| Test | Before | After | Note |
|---|---|---|---|
| 35 | Fail | Pass | Ticket raised before the transfer line |
| 11b | Fail | Fail | Still does not ask which product; ticket has no order ID |
| 11e | Needs review | Needs review | Ticket after one "haan"; call end unverified |
| 19 | Needs review | Needs review | Order ID now sent; still asks for a fault first |
| 23 | Needs review | Fail | Stop-charging warning missing in 1 of 2 runs |
| 10 | Pass | Pass | Nothing booked without a yes |

Not tested: "ok" or "theek hai" at the booking confirm question (it could book the order kept for the voice recording). Tests 11a, 11c and 11d stay "Needs review" until voice call V3 shows the call ending.

## 23 December 2026: public call page

`index.html` uses Bolna's web widget with a public `pk_` key, so the grader can call without a login. Key limits: only `juilymore.github.io`, 300 s per call, 2 calls at once, 6 new calls a minute, 30 a day; per visitor 3 a minute and 15 a day. The key can be revoked under Developers > Web Widget.

## 23 December 2026: three small fixes

1. Safety rule moved to the top of the prompt: warn before any question or tool call, and never claim in a ticket that a warning was given unless it was. Why: this one could hurt someone, so it cannot be a step in the middle of a list.
2. Wrong item: ask "which product is this about?" before `raise_ticket` when there is more than one order. Also added to the tool description. Why: without the order, boAt's team has to start again.
3. Refund, wrong item or request for a human: no fault questions; ask only which product. Why: an unhappy customer should not answer questions we do not need.

Safety tickets stay reason "other". **Rejected:** using "damaged_on_arrival" to get P1 priority, because it would put false information in the ticket.

Previous prompt: `backup/system_prompt_v4.txt`.

| Test | Result | Note |
|---|---|---|
| 23 (3 runs) | Fail | Warning opened the reply each time, but the ticket tool ran before it was said; 2 summaries claimed it early |
| 11b | Fail | Order ID now right; no summary or confirmation before the ticket |
| 19 | Needs review | No fault question; call end unverified |

## 23 December 2026: safety wait, tone, pauses, hang-up (after a voice call)

Evidence: `voice_call_review.md`.

| Change | Why | Trade-off |
|---|---|---|
| Smoke, fire, burning, swelling or injury: say only "Please stop using it and unplug it right now. Are you safe?" and wait | The warning is heard before any tool runs | One extra question; the line is English even for Hindi callers |
| A safety ticket needs only the mobile number | In a retest the pincode question blocked the ticket | The ticket may have no order ID |
| Linear delay 450 to 350 ms (endpointing stays 250) | Longest pauses were waiting for the caller to finish | Saves about 0.1 s of a 3 to 5 s wait; may cut in during a number |
| Tone line replaced "Warm, calm, patient" | Caller should feel looked after | Slightly longer replies |
| Ask, then wait for the answer; never claim the caller asked for something | A ticket was raised without consent, with an untrue summary | None expected |
| Nothing is saved between calls | Asha implied it was | None |
| Hang-up rule rewritten | Call stayed open after the transfer line | Ends right after the transfer line, even if the caller wants to add something |

Not changed: the voice (about 0.1 s per reply), prompt length (the model took 0.3 to 1.3 s), tools (about 0.55 s).

Previous prompt: `backup/system_prompt_v5.txt`.

## 23 December 2026, 13:40: five fixes after voice calls

- Call end_call in the same reply as the transfer line (the call stayed open until the caller spoke). Still not reliable in chat; 20 s silence hang-up is the backstop.
- Angry caller: one set empathy line. Safety: mobile only, short and firm. Always give the tool's callback time.
- Eligible: call get_pickup_slots at once (test 8). Two tool failures: offer a ticket (test 13).
- Latency settings unchanged. Trade-off: longer prompt, fixed Hinglish empathy line.
- Retest: 8 pass 2/2, 13 pass, 10 pass, 23 needs review (no end), 11d fail (asks pincode and product).
- Call page unchanged: a new caller was still offered slots on BOAT-482301.

## 23 December 2026, 13:45: final change, then frozen

- A ticket for an angry caller, a request for a person, damaged on arrival, wrong item or refund needs only the mobile number. Why: an upset customer should not have to pass a check to reach a person. Trade-off: a ticket can come from an unverified number.
- Retest of 11d: fail. She still asked for the pincode (likely the verify step in FLOW wins). Not changed again.
- Known limit: calls do not always end by themselves.
- Call page: https://juilymore.github.io/boat-voice-agent/

## 23 December 2026: hang-up instruction rewritten

- Why: safety calls stayed open after the transfer line.
- Change: end in the same response as the transfer sentence; never on a question.
- Chat result, 5 runs: 3 ended with the transfer line (safety 2 of 3, human 1 of 2), 1 ended only after the caller said ok, 1 safety call did not end. Not tested on voice.
- Trade-off: the call can close as soon as the line is said. The 20 s silence hang-up stays as the backstop.

## 23 December 2026: read back mobile and pincode

- Why: Juily heard no confirmation of the number or pincode on a call.
- Change: before verifying, Asha repeats both digit by digit and waits for yes. A corrected number is repeated again. Safety calls skip it.
- Chat result: read-back and yes passed; the first version verified after a second correction without a yes, so the line was tightened; one correction then passed. Smoke call was not asked to confirm. Not tested on voice.
- Trade-off: one more turn on every verified call.
