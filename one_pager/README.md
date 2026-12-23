# Asha: boAt warranty replacement voice agent

Juily More, Section A, Mesa School of Business. Case study on a mock API and mock data. Not affiliated with boAt.

**What it does.** Takes an inbound call in Hindi or English, verifies the caller by mobile and pincode, checks warranty, books a free replacement pickup after a clear yes, or raises a ticket.

**Call it:** https://juilymore.github.io/boat-voice-agent/

**Recording (91 seconds):** https://drive.google.com/file/d/1iQ5_1kkW5pW4lGYWe3V4ikcD7eJxmtaX/view

**Latency.** Median 1.0 s, worst 2.3 s over 19 replies in three voice calls. This is from logs and leaves out the wait for the caller to finish. On an earlier call, measured from the recording with that wait, the median was 2.7 s and the worst 5.9 s.

**Cost per call.** Three test calls: average 1:49 and $0.11 (about Rs 9.9). Planning uses 3.5 minutes and Rs 18.9, because three short calls are too few.

**Business case (ESTIMATES).** 10,000 calls a month, Rs 40.8 per human call. Asha breaks even if she finishes 54% of calls without a human. At the 65% pilot target: net saving Rs 46,200 a month after upkeep, and Rs 3,00,000 setup paid back in 6.5 months.

**Tests.** 18 pass, 2 fail (11b, 11d), 6 need review, 13 planned for the pilot. See [test_log.md](test_log.md).

**Limits.**
- Calls do not always end by themselves. The 20 s silence hang-up is the backstop.
- An angry caller is still asked for a pincode before a ticket (11d).
- No live transfer. The confirmation email is simulated.
- Pincode is a weak identity check.
- The API has no safety reason for tickets, so smoke cases are P2.
- Long slot lists; Asha can reply while a number is still being said.

Also here: [system_prompt.md](system_prompt.md), [tools](tools/) (token hidden).
