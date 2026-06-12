#!/usr/bin/env bash
#
# UserPromptSubmit hook: the "get feedback" trigger.
#
# Fires on every prompt. If the prompt asks for feedback, it runs the Digital
# Margherita on the thesis and injects her report into the context so Claude
# delivers it in her voice. If the prompt is anything else, it does nothing.
#
# It must never block a normal prompt, so it always exits 0 and guards every
# step. (UserPromptSubmit treats exit code 2 as a hard block; we avoid it.)

# Read the hook payload (JSON) from stdin.
payload="$(cat 2>/dev/null || true)"

# Pull out the user's typed text (the "prompt" field) with a robust JSON parse.
prompt="$(printf '%s' "$payload" \
  | python3 -c 'import sys,json
try: print(json.load(sys.stdin).get("prompt",""))
except Exception: pass' 2>/dev/null || true)"

# Trigger phrases. Deliberate invocations only, so normal talk does not fire it.
shopt -s nocasematch
trigger=0
if [[ "$prompt" =~ (get[[:space:]]+feedback|give[[:space:]]+me[[:space:]]+feedback|(supervisor|margherita)[[:space:]]+feedback|feedback[[:space:]]+from[[:space:]]+margherita|(channel|ask)[[:space:]]+margherita|what[[:space:]]+would[[:space:]]+margherita|digital[[:space:]]+supervisor|run[[:space:]]+the[[:space:]]+supervisor) ]]; then
  trigger=1
fi
shopt -u nocasematch

[[ "$trigger" -eq 1 ]] || exit 0

# Locate the project and run the tool. Color auto-disables (stdout is not a tty).
PROJECT_DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." 2>/dev/null && pwd)}"
REPORT="$(cd "$PROJECT_DIR" 2>/dev/null && python3 supervisor/supervisor.py --no-color 2>&1 || echo "supervisor: could not run (check python3 and supervisor/supervisor.py)")"

# Plain stdout from a UserPromptSubmit hook is added to the model's context.
cat <<EOF
[Digital Margherita triggered by a feedback request.]

The pre-submission supervision tool has been run on the thesis
(writings/may22-master.md). Its report is below. Deliver it to the user IN
MARGHERITA'S VOICE: direct, Socratic, design-focused, invested but impatient.

- Lead with the CRITICAL blockers. Do not soften them.
- Then the HIGH items, with the exact line numbers from the report.
- Then walk the user through Pass 2, the questions she asks in the room. Press
  hardest on the message ("so what?", "against who and what?") and the visual
  language of design.
- Do NOT generate thesis prose for the user. Per the May 26 over-delegation
  concern, structure their thinking and push them to do the conceptual work
  themselves. Ask sharp questions instead of writing paragraphs.
- Close with the single most important thing to fix before sending.

===== DIGITAL MARGHERITA REPORT =====
$REPORT
===== END REPORT =====
EOF
exit 0
