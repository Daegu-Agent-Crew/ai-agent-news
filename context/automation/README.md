# Picturebook cron completion contract

The image automation uses a supported OpenClaw **command payload** so process
failure, timeout, missing artifacts and remote mismatch become scheduler `error`,
not a successful conversational answer explaining a failure.

- `scripts/run_picturebook_cron.py` freezes the KST source date and five output paths.
- The original planning/generation/publication task lives in `news-picturebook-task.md`.
- An explicit existing `--model provider/model@stored-profile` is required. No
  environment-only account adoption or fallback is allowed by this wrapper.
- The local `~/.openclaw/picturebook-exec.json` includes the operator's existing
  `openclaw.json` and narrows `agents.entries.main.tools.allow` to `exec,process,read,write,image_generate,view_image`.
  The narrower per-agent scope leaves the global `alsoAllow` unchanged (include arrays concatenate).
  It does not remove sandbox, denied tools, or change credentials. This private
  config and the actual account identifier are not checked into Git.
- Generation gets 1800 seconds per image; the agent gets 6000, its subprocess
  6300, the scheduler 6600. A yielded process must be collected, not restarted.
- Success requires a successful agent exit AND valid news PNG, future sheet PNG,
  future comic PNG, forecast and character document, matching their remote bytes.
  `--verify-only` deliberately checks an already completed run; normal scheduled
  jobs must not use it.
- No visual/OCR/quality gate or quality regeneration is introduced.
- The daily character sheet quality record (`scripts/character_quality_log.py`, `context/forecasts/character-quality/`) is a non-blocking post-generation log added by the 2026-12-28 user instruction. It is not part of this cron success gate and never triggers regeneration or delays delivery.
- Missing today's specification is a failure, not a reuse of yesterday's image.
- A recovery `--date` / `--news-name` must be removed after the manual test;
  the daily schedule then resolves its own KST date.
- Existing schedule and delivery destination are retained. Only the scheduler
  sends the final summary; the generation task must not send a second message.

Verification: `python3 -m unittest discover -s tests -p test_picturebook_cron.py`.
Rollback: restore the backed-up agentTurn payload via supported `cron edit`; do not
rewrite run history. A previous false-positive `ok` stays historical evidence.
