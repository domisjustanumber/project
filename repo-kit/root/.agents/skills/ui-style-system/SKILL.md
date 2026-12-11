---
name: ui-style-system
description: Use this skill before you change the UI (a screen, a component, a style, a colour, an icon, a dialog or a tooltip), and when the UI style check or its hook reports a finding.
---

# UI style system

This skill uses ASD-STE100 Simplified Technical English.
The UI rules of [`AGENTS.md`](../../../AGENTS.md) also apply. They name the components and the
decisions of this repository.
The UI of this repository uses one style system: tokens, shared components and one scale. A new
variant of a control makes the UI less consistent and makes each later change slower. This skill
tells how to make a UI change in the system.

## Where the system is

- The tokens are in `{{UI_TOKEN_FILE}}`. Only the token files define a colour, a ramp value or a
  z-index value.
- The shared components are in `{{UI_COMPONENT_DIR}}`.
- {{UI_STYLE_SOURCE}}
- The design notes are in {{UI_DESIGN_NOTES}}.

## Steps

1. Find the parts that you need before you write code.
   - Search `{{UI_COMPONENT_DIR}}` for a component that does the job. Search the CSS files for a
     class that does the job.
   - Find a screen that has the same kind of part, and use the same component and the same classes.
2. Use the shared part when one is there.
   - A button, a checkbox, a switch, a select, a dialog, a tooltip or an icon: use the shared
     component or class. Raw `<button>`, `<select>`, checkbox `<input>`, `<dialog>`,
     `role="dialog"`, `role="switch"` and inline `<svg>` stay in `{{UI_COMPONENT_DIR}}`.
   - A colour: use a semantic token, for example a text, surface, border or status token. Ramp
     tokens such as `--gray-800`, hex values, `rgb()` and `hsl()` stay in the token files.
   - A layer: use a z-index token.
   - A size: use a step of the type scale or the corner scale.
   - A layout: use a utility class or a class in the CSS file of the screen. Keep `style={{...}}`
     for a value that changes at run time.
3. When the shared part does not do the job, extend it.
   - Add a prop or a variant to the shared component. Keep its default the same, so that each
     current caller stays the same.
   - Add the new class or token to the shared files, not to the screen.
   - When the shared style comes from another repository, make the change there first.
   - When a new kind of part is necessary, ask the user before you make it. Tell which shared part
     you examined and why it does not do the job.
4. Keep the disabled state, the focus state and the status colours in the shared component. Dim a
   disabled control by colour, not by opacity. A disabled control must stay readable on its fill.
5. Run the check before you commit.
   - Run `uv run python tools/check_ui_style.py` on the files that you changed. Fix each finding.
   - When the check reports a count that is lower than the baseline, run
     `uv run python tools/check_ui_style.py --write-baseline` and commit the new baseline in the
     same commit.
   - A raised count of the baseline needs the agreement of the user and a decision entry.
   The step is done when the check reports no finding over the baseline.
6. When a rule of the system is wrong for a real case, tell the user. The fix goes to the shared
   part, the scale or the check, not to the screen.

## The check

`tools/check_ui_style.py` reads the table `[check_ui_style]` of `kit.toml`. It reports undefined
tokens, literal colours, ramp tokens, raw elements, z-index numbers, inline styles, sizes off the
scale, and a changed style copy. The pre-commit hook runs it on the files of the commit. The agent
hook `tools/ui_style_hook.py` runs it on each UI file that an agent edits. Claude Code reads the hook
from `.claude/settings.json`; the header of the hook gives the entry. Another agent can run the same
command after each edit.

The ratchet baseline holds the count of each rule for each file. A file fails when a count goes up.
`undefined-token` and `copy-drift` are always errors.
