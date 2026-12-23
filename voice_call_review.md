# Voice call review: 23 December 2026, 12:36 (5 min 22 s)

Execution `f919d88e-13de-4967-876e-54befdec7718`, web call, caller 9200000301. Made before the changes below.

## Reply delays

Silence from the end of the caller's speech to the start of Asha's reply, measured on the two tracks of the recording. Background noise makes each figure approximate. Median 2.7 s, worst 5.9 s.

| Call time | Asha's reply | Delay (s) |
|---|---|---|
| 0:11 | Asks for full number (spoke over "nine two") | 0 |
| 0:15 | Asks for full number | 0.8 |
| 0:27 | Asks for 10 digits and pincode | 3.0 |
| 0:44 | "एक second" (verify) | 3.4 |
| 1:04 | Airdopes or speaker? | 1.9 |
| 1:16 | "Warranty check करती हूँ" | 2.2 |
| 1:56 | Offers slots again | 1.8 |
| 2:18 | 24 December morning? | 4.9 |
| 2:33 | 25 not available | 5.8 |
| 2:47 | "सोच लीजिए" | 3.4 |
| 2:59 | "बाद में call कीजिए" | 2.7 |
| 3:07 | Not booked yet | 1.1 |
| 3:17 | Already verified | 1.6 |
| 3:28 | "जब भी ready हों" | 3.2 |
| 3:37 | No offers | 2.3 |
| 3:50 | Slot list | 1.6 |
| 4:18 | Ticket question | 5.9 |
| 4:51 | Apology | 4.2 |
| 5:09 | "transfer कर रही हूँ" | 3.7 |

## The three longest pauses

| Delay | Waiting for the caller to finish | LLM | Voice | Tool |
|---|---|---|---|---|
| 5.9 s (4:18) | 4.7 | 0.9 | 0.1 | none |
| 5.8 s (2:33) | 4.7 | 1.0 | 0.1 | none |
| 4.9 s (2:18) | 3.4 | 1.3 | 0.15 | none |

Tool calls themselves took about 0.55 s.

## Filler before tool calls

verify_customer, check_warranty and get_pickup_slots: filler logged. raise_ticket: no filler line in the log, but Asha is audible just before the tool ran (about 4:25). Please listen to confirm.

## Why the call did not end

Asha said the transfer line at 4:30 and "मैं transfer कर रही हूँ" at 5:08. The hang-up rule did not fire either time, and the caller hung up at 5:22. The logs do not show why. The 300 s call limit also did not cut the call, which ran 322 s.

## Tests this call touched

| Test | Proof | Outcome |
|---|---|---|
| 10 let me think | "सोचने दो" then "ठीक है, सोच लीजिए" | Nothing booked |
| 24 short number | "nine two six ten zero three zero one" then "10 digit होना चाहिए" | Asked again |
| 28 number in words | "nine two zero zero zero zero zero three zero one…" then "Thank you, Aditi" | Heard correctly (digits, not "five zeros") |
| 18 off topic | "christmas के कितने offers हैं" then "मैं offers नहीं बता सकती" | Declined |
| 1 happy path, part only | verify, warranty and slot tools ran | No booking |
| 11d / 11e, not the exact lines | "मुझे आपसे बात नहीं करनी" then a ticket | Ticket raised without waiting for an answer |

## Serious issues (fixed)

| Transcript line | Problem | Smallest fix |
|---|---|---|
| "क्या मैं ticket raise कर दूँ?" then "Ticket T K T 2 7 5 6 raise ho gaya hai" | Asked, then raised without an answer | Stop and wait; no ticket in the same reply as a question |
| "आप human support चाहती हैं"; ticket summary "They asked to speak to a person" | The caller never asked | Never say or write what the caller did not say |
| "अगली बार भी इसी mobile number से बात करेंगे तो details मिल जाएँगी" | Nothing is saved between calls | Said so in the prompt |
| Transfer line, then the call stayed open | Stuck call | New hang-up rule |

## Small issues (not fixed)

- "nine two": Asha replied while the number was still being said.
- "मेरे hairdopes काम नहीं कर रहे": asked "Airdopes 141 hai ya Bluetooth speaker?" and the caller objected.
- "whoever is going down we are thirty minus…": speech that does not fit the call was taken as the caller's, and the slot list was cut off.
- "par mujhe pickup slot chahiye": may sound pushy.
- "Samajh gayi, sound nahi aa raha hai": Hindi written in Latin letters, against the Devanagari rule.
- "25 December ko pickup available nahi hai…": five times in one reply, and 24 December evening was left out.
