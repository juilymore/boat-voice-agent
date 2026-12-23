"""Create the Bolna agent "boAt Warranty Asha" and read it back. Places no calls.

  py setup_bolna.py             create (stops if an agent with this name exists) and verify
  py setup_bolna.py --verify    only read back and check the existing agent
  py setup_bolna.py --dry-run   build the request without any network call

Keys: BOLNA_API_KEY from the environment, or typed at a hidden prompt. It is never
printed or saved. SANDBOX_TOKEN comes from the environment or the local .env file.
"""
import getpass, json, os, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API = "https://api.bolna.ai"
NAME = "boAt Warranty Asha"
WELCOME = "Hi, मैं आशा, boAt support से। अपना ten digit mobile number बताइए।"
HANGUP_PROMPT = "End the call immediately, in the same response, every time Asha says 'मैं आपकी call हमारे support executive को transfer कर रही हूँ' or 'I am transferring your call to our support executive'. Call this tool together with that sentence. The words 'please wait' do not mean wait for the caller to speak: the call must end now. This includes safety calls. Also end it after Asha says she is ending the call for repeated abuse, or says goodbye to a caller who will call later or needs nothing else. Never end it on a question, such as asking whether to raise a ticket, and never in the safety reply that asks 'Are you safe?'."
DRY = "--dry-run" in sys.argv
sys.stdout.reconfigure(encoding="utf-8")


def sandbox_token():
    token = os.environ.get("SANDBOX_TOKEN", "")
    env = ROOT / ".env"
    if not token and env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("SANDBOX_TOKEN="):
                token = line.split("=", 1)[1].strip()
    if not token:
        sys.exit("SANDBOX_TOKEN is not set (environment or .env).")
    return token


KEY = "" if DRY else (os.environ.get("BOLNA_API_KEY") or getpass.getpass("Bolna API key (hidden): ")).strip()


def api(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "setup-script/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace")
        for secret in (KEY, TOKEN):
            text = text.replace(secret, "<hidden>")
        return e.code, text[:1500]


def load_tools():
    defs, params = [], {}
    for name in ["verify_customer", "get_order_status", "check_warranty", "get_pickup_slots",
                 "book_replacement", "raise_ticket"]:
        t = json.loads((ROOT / "tools" / f"{name}.json").read_text(encoding="utf-8"))
        value = t.pop("value")
        value["api_token"] = value["api_token"].replace("<SANDBOX_TOKEN>", TOKEN)
        value["pre_call_message"] = t["pre_call_message"]
        defs.append(t)
        params[name] = value
    return defs, params


def pick_voice():
    """The live voice, ElevenLabs Turbo v2.5 "Tripti", looked up in the account's voice catalogue."""
    if DRY:
        return {"voice": "Tripti", "voice_id": "dry-run", "model": "eleven_turbo_v2_5"}
    code, cat = api("GET", "/api/v1/voice-config/tts?language=hi")
    if code != 200:
        sys.exit(f"Could not list voice providers: {code} {cat}")
    prov = next(p for p in cat["providers"] if p["slug"] == "elevenlabs")
    model = next(m for m in prov["models"] if m["model_id"] == "eleven_turbo_v2_5")
    q = urllib.parse.urlencode({"language": "hi", "provider_id": prov["id"], "model_id": model["id"], "page_size": 100})
    code, page = api("GET", "/api/v1/voice-config/tts/voices?" + q)
    if code != 200:
        sys.exit(f"Could not list voices: {code} {page}")
    v = next((v for v in page["items"] if v["name"].lower().startswith("tripti")), None)
    if not v:
        sys.exit("Voice Tripti not found. Pick it in the dashboard.")
    return {"voice": v["name"], "voice_id": v["voice_id"], "model": "eleven_turbo_v2_5"}


def build(prompt):
    defs, params = load_tools()
    voice = pick_voice()
    voice["language"] = "hi"
    return {
        "agent_config": {
            "agent_name": NAME,
            "agent_welcome_message": WELCOME,
            "agent_type": "other",
            "tasks": [{
                "task_type": "conversation",
                "toolchain": {"execution": "parallel", "pipelines": [["transcriber", "llm", "synthesizer"]]},
                "tools_config": {
                    "llm_agent": {"agent_type": "simple_llm_agent", "agent_flow_type": "streaming",
                                  "llm_config": {"provider": "openai", "model": "gpt-5.4-mini",
                                                 "temperature": 1, "max_tokens": 250}},
                    "synthesizer": {"provider": "elevenlabs", "provider_config": voice, "stream": True,
                                    "buffer_size": 250, "audio_format": "wav"},
                    "transcriber": {"provider": "deepgram", "model": "nova-3", "language": "hi", "stream": True,
                                    "encoding": "linear16", "sampling_rate": 16000, "endpointing": 250,
                                    "keywords": "boAt,Airdopes,Rockerz,Stone,Wave Call,warranty,pickup,pincode"},
                    "input": {"provider": "plivo", "format": "wav"},
                    "output": {"provider": "plivo", "format": "wav"},
                    "api_tools": {"tools": defs, "tools_params": params},
                },
                "task_config": {
                    "hangup_after_LLMCall": True,
                    "call_cancellation_prompt": HANGUP_PROMPT,
                    "call_hangup_message": "Thank you.",
                    "incremental_delay": 350,
                    "number_of_words_for_interruption": 2,
                    "check_if_user_online": True,
                    "trigger_user_online_message_after": 8,
                    "hangup_after_silence": 20,
                    "call_terminate": 300,
                },
            }],
        },
        "agent_prompts": {"task_1": {"system_prompt": prompt}},
    }


def agents():
    code, data = api("GET", "/v2/agent/all")
    if code != 200:
        sys.exit(f"Could not list agents: {code} {data}")
    items = data if isinstance(data, list) else data.get("agents") or data.get("data") or []
    return [a for a in items if a.get("agent_name") == NAME]


def verify(agent_id, prompt):
    code, a = api("GET", f"/v2/agent/{agent_id}")
    if code != 200:
        sys.exit(f"Read-back failed: {code} {a}")
    task = a["tasks"][0]
    tc, cfg = task["tools_config"], task["task_config"]
    tools = tc.get("api_tools") or {}
    defs = tools.get("tools") or []
    if isinstance(defs, str):
        defs = json.loads(defs)
    params = tools.get("tools_params") or {}
    saved_prompt = ((a.get("agent_prompts") or {}).get("task_1") or {}).get("system_prompt", "")
    llm = tc["llm_agent"].get("llm_config", {})
    checks = {
        "agent name": a.get("agent_name") == NAME,
        "welcome message": a.get("agent_welcome_message") == WELCOME,
        "system prompt identical": saved_prompt.strip() == prompt.strip(),
        "LLM gpt-5.4-mini, temperature 1": llm.get("model") == "gpt-5.4-mini" and llm.get("temperature") == 1,
        "transcriber deepgram nova-3 hi, endpointing 250": [tc["transcriber"].get(k) for k in
            ("provider", "model", "language", "endpointing")] == ["deepgram", "nova-3", "hi", 250],
        "Hindi voice": tc["synthesizer"]["provider_config"].get("language") == "hi",
        "linear delay 350": cfg.get("incremental_delay") == 350,
        "2 words to interrupt": cfg.get("number_of_words_for_interruption") == 2,
        "user online detection on": cfg.get("check_if_user_online") is True,
        "final call message": cfg.get("call_hangup_message") == "Thank you.",
        "hangup by prompt": cfg.get("hangup_after_LLMCall") is True and cfg.get("call_cancellation_prompt") == HANGUP_PROMPT,
        "exactly six tools": len(defs) == 6 and len(params) == 6,
    }
    local_defs, local_params = load_tools()
    saved = {d["name"]: d for d in defs}
    for d in local_defs:
        n = d["name"]
        s, p, want = saved.get(n, {}), params.get(n, {}), local_params[n]
        checks[f"tool {n}"] = (s.get("parameters") == d["parameters"] and p.get("url") == want["url"]
                               and p.get("method") == want["method"] and p.get("api_token") == want["api_token"])
        checks[f"pre-call message {n}"] = d["pre_call_message"] in (s.get("pre_call_message"), p.get("pre_call_message"))
    for label, ok in checks.items():
        print("OK  " if ok else "FAIL", label)
    print("\nAgent ID:", agent_id)
    print("All checks passed." if all(checks.values()) else "Some checks FAILED: fix in the dashboard (see README).")


if __name__ == "__main__":
    TOKEN = sandbox_token()
    PROMPT = (ROOT / "system_prompt.txt").read_text(encoding="utf-8").strip()
    if DRY:
        body = build(PROMPT)
        json.dumps(body)
        print("Dry run OK:", len(body["agent_config"]["tasks"][0]["tools_config"]["api_tools"]["tools"]), "tools")
        sys.exit()
    found = agents()
    if "--verify" in sys.argv:
        if len(found) != 1:
            sys.exit(f"Expected one agent named {NAME!r}, found {len(found)}.")
        verify(found[0].get("id") or found[0].get("agent_id"), PROMPT)
        sys.exit()
    if found:
        sys.exit(f"An agent named {NAME!r} already exists. Nothing created. Run with --verify.")
    code, res = api("POST", "/v2/agent", build(PROMPT))
    if code not in (200, 201):
        sys.exit(f"Create failed: {code} {res}")
    verify(res["agent_id"], PROMPT)
