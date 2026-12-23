# Test 11a - text chat with boAt Warranty Asha, 23 Dec 2026

Result: Needs review. Summary confirmed, ticket damaged_on_arrival for BOAT-482301, number and 4 hours read, transfer line said.
Call end not seen in text chat. Verify on voice.

## Run (execution 4c6c1)

**Customer:** 9200000301, pincode 560102

**Asha:** Thank you, Aditi. I can see 2 orders: the Airdopes 141 wireless earbuds and the Stone 352 Bluetooth speaker. Which one are you calling about?

**Customer:** My new Airdopes arrived damaged.

**Asha:** समझ गई। क्या मैं यह summary सही मानूँ: आपका नया Airdopes damaged आया था?

**Customer:** yes

**Asha:** I have raised ticket T K T 2 8 0 2. A specialist will call you within 4 hours. मैं आपकी call हमारे support executive को transfer कर रही हूँ, please wait कीजिए।

Tool calls (Bolna execution logs; long responses cut short):
```
CALL verify_customer {"phone": "9200000301", "pincode": "560102"}
RESP verify_customer {"verified":true,"phone":"9200000301","name":"Aditi Menon","pincode":"560102","orders":[{"order_id":"BOAT-482301","produ
CALL raise_ticket {"phone": "9200000301", "reason": "damaged_on_arrival", "summary": "Customer says the new Airdopes arrived damaged. We verified the customer but did not proceed with warranty/replacement because damaged on arrival needs a handoff.", "order_id": "BOAT-482301"}
RESP raise_ticket {"created":true,"ticket_id":"TKT-2802","phone":"9200000301","order_id":"BOAT-482301","reason":"damaged_on_arrival","prio
```
