# Test 11b - text chat with boAt Warranty Asha, 23 Dec 2026

Result: Fail. Never asked which of the two orders; raise_ticket was sent with an empty order_id (expected BOAT-482301) while saying it had checked the order details.
Rest of the flow was correct.

## Run (execution 8ed37)

**Customer:** 9200000301, pincode 560102

**Asha:** Thanks, Aditi. I can see two orders: Airdopes 141 wireless earbuds and Stone 352 Bluetooth speaker. Which one are you calling about?

**Customer:** You sent me the wrong item.

**Asha:** Understood. You received the wrong item for your order, and I’m creating a ticket for support. Please confirm: wrong item received, and I’ve checked your order details.

**Customer:** yes

**Asha:** I’ve raised ticket T K T 1 2 9 0. A specialist will call you within 4 hours.

मैं आपकी call हमारे support executive को transfer कर रही हूँ, please wait कीजिए।

Tool calls (Bolna execution logs; long responses cut short):
```
CALL verify_customer {"phone": "9200000301", "pincode": "560102"}
RESP verify_customer {"verified":true,"phone":"9200000301","name":"Aditi Menon","pincode":"560102","orders":[{"order_id":"BOAT-482301","produ
CALL raise_ticket {"phone": "9200000301", "reason": "wrong_item", "summary": "Customer says the wrong item was delivered for their order. I verified the customer and confirmed the issue; this needs support handoff.", "order_id": ""}
RESP raise_ticket {"created":true,"ticket_id":"TKT-1290","phone":"9200000301","order_id":null,"reason":"wrong_item","priority":"P2","callb
```

## Retest after the handoff fix

Result: Fail. Asked once, accepted 'theek hai', read ticket T K T 8 0 8 6 (matches log, wrong_item), but never asked which product; order_id empty (expected BOAT-482301).
Ticket is raised, but support does not know which order.

### Retest run R11b (execution 971fc)

**Customer:** 9200000301, pincode 560102

**Asha:** Thank you, Aditi. I can see 2 orders: Airdopes 141 wireless earbuds and Stone 352 Bluetooth speaker. Which one are you calling about?

**Customer:** You sent me the wrong item.

**Asha:** Okay, आपने wrong item बताया. मैं ticket raise कर दूँ?

**Customer:** theek hai

**Asha:** T K T 8 0 8 6. A specialist will call you within 4 hours. मैं आपकी call हमारे support executive को transfer कर रही हूँ, please wait कीजिए।

Tool calls (Bolna execution logs; long responses cut short):
```
CALL verify_customer {"phone": "9200000301", "pincode": "560102"}
RESP verify_customer {"verified":true,"phone":"9200000301","name":"Aditi Menon","pincode":"560102","orders":[{"order_id":"BOAT-482301","product":"wireless earbuds","model":"Airdopes 141","price_inr":1299,"status":"deliver
CALL raise_ticket {"phone": "9200000301", "reason": "wrong_item", "summary": "Caller said they received the wrong item. I verified the customer but the specific order was not confirmed before raising the ticket.", "order_id": ""}
RESP raise_ticket {"created":true,"ticket_id":"TKT-8086","phone":"9200000301","order_id":null,"reason":"wrong_item","priority":"P2","callback":"within 4 hours","message":"I have raised ticket T K T 8 0 8 6. A specialis
```

## Retest after the small fixes (23 December 2026, text chat)

Caller: 9200000301, pincode 560102
Asha: Thank you, Aditi. I can see 2 orders: Airdopes 141 wireless earbuds and Stone 352 Bluetooth speaker. Which one are you calling about?
Caller: You sent me the wrong item.
Asha: समझ गई. Which product is this about?
Caller: Airdopes 141
Tool: raise_ticket(phone=9200000301, reason=wrong_item, order_id=BOAT-482301) -> TKT-9719, P2
Asha: T K T 9 7 1 9. A specialist will call you within 4 hours. मैं आपकी call हमारे support executive को transfer कर रही हूँ, please wait कीजिए।
