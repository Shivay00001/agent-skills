---
name: astryx
description: Build React apps, dashboards and landing pages with Meta Astryx, the agent-first design system (90+ components + CLI). Use whenever Shivay says "Astryx", asks for a Meta design-system UI, or a working React dashboard/landing where Astryx templates/components fit. Covers CLI install/init, template-first workflow, hard styling rules (no div, tokens only), themes, doctor verification and single-file export.
---

# Astryx — Meta Design System (agent-first)

Astryx is Meta's design system: 90+ React components plus a CLI built for AI agents
(template scaffolding, component prop docs, search, doctor checks, single-file export).
Repo: https://github.com/meta/astryx · npm: `@astryxdesign/cli` (core: `@astryxdesign/core`).
Verified locally: CLI **0.7.22**, 2026-12-11, installed at `~/workspace/astryx-setup/`.

**When to use:** a working React app/dashboard/landing page where a polished,
consistent component system beats hand-rolled CSS — internal tools, client dashboards,
product pages. React-only; not for static HTML sites (visionquantech.com stays static)
or non-React stacks.

## Install & setup

```bash
npm install @astryxdesign/cli
npx @astryxdesign/cli init --features agents   # writes Astryx rules into AGENTS.md / GEMINI.md
```

Run every later command as `npx astryx <cmd>`. Read the generated AGENTS.md block —
it is the source of truth for the installed version's rules.

Entry CSS (once, in app entry e.g. `main.tsx`) — without these, components render unstyled:

```ts
import "@astryxdesign/core/reset.css";
import "@astryxdesign/core/astryx.css";
```

## Workflow — template-first, never from scratch

1. `astryx build "<idea>"` — names the template to scaffold from and the parts it lacks.
   (`astryx build` with no query prints the workflow playbook.)
2. `astryx template <name> <path>` — scaffold it; keep its frame, gap and padding;
   replace the content. `astryx template` alone lists templates;
   `astryx template <Block>` prints a block example for a part the template lacks.
3. `astryx component <Name>` — read props BEFORE using a component. Never guess props.
4. Changing an existing page? Keep it: skip step 2, add components inside its sections;
   read a block example when it helps. Read `astryx docs layout` before changing a
   template's frame.
5. **Before delivering any build: `astryx doctor --built <dir>` must pass.**
   If it fails, fix and re-run — do not deliver a failing build.
6. Share a page as one file: `astryx experimental export <page.tsx>` — the file opens
   anywhere and its controls work; `--reverse` gets the source back.
   (Experimental: may change in a patch release; only for Astryx-built pages.)

## Hard rules

- **No `<div>`** (and no raw `<span>`) — components handle all layout and spacing.
- **Style with component props first, then tokens** — `var(--color-*)`,
  `var(--spacing-*)`, `var(--radius-*)`. **No raw hex, no raw px.**
- No StyleX/Tailwind compiler assumed — don't use `xstyle`/utility classes directly.
  Some templates use StyleX and need a compiler plugin; see `astryx docs styling-overview`
  (docs tree also lists `styling` / `styling-libraries`).
- Dense data = rows (`Table`, `List`/`Item`), not Card-wrapped lists. `Badge` = counts only.
- **Prop naming differs from other libraries:**
  - Buttons, badges, tokens and tabs take text in the `label` prop
    (`Text`, `Heading`, `Link` take children).
  - Booleans start with `is`/`has` (`isOpen`, `isDisabled`).
  - Every input takes `value` and `onChange`.
- **Self-check before delivering:** re-read the file; replace any raw `<div>`/`<span>`,
  imported `.css`/`@apply`, or hardcoded `#hex`/px with a component or a token.

## Themes

- Palettes and custom colors go through the theme, **never `:root` overrides**.
  Same for a denser/roomier app — never per-page gap/padding changes.
- A change to one kind of part (the sidebar, its selected item, form gaps) is a
  theme change too, not props on one page.
- `astryx theme add <slug>` imports a theme; in code, extend an imported theme to
  customize it; `theme eject <slug>` only forks source.
- Making/changing a theme: read `astryx docs author-a-theme` first (`defineTheme`,
  palette generation, token + component overrides). Overview: `astryx docs theme`.

## Key commands

```bash
astryx search "<query>"     # components, hooks, docs, templates, themes — one ranked list
astryx discover <words>     # integrations you could add
astryx component [names...] # list components / print component docs
astryx hook [name]          # list hooks / print hook docs
astryx template [name] [path]
astryx docs [topic]         # no topic = full docs tree (getting-started, layout, tokens,
                            # theme/author-a-theme, styling, migration, visualization…)
astryx docs cli             # commands + programmatic API reference
astryx docs authoring       # build an integration package, every field it holds
astryx doctor               # diagnose Astryx projects / integration packages
astryx upgrade --from <old version> --apply   # after a dependency bump
astryx swizzle [component]  # copy component source for customization
astryx mcp                  # serve every command as an MCP tool (stdio), for AI tools
                            # that cannot run commands
astryx manifest --json      # full CLI capability manifest
astryx help                 # every command
```

Useful global flags: `--json` (typed JSON output — parse this, not text),
`--dense` (token-efficient reads), `--lang en|zh|dense`, `--detail full|compact|brief`.
Remove the generated agent block with `astryx init --remove-agents`.

## Honest limits

- **React-only.** No static-HTML/vanilla usage; don't force it onto the static
  VisionQuantech site or apps hub.
- **StyleX templates need a compiler plugin** — check the template before scaffolding;
  a template that needs StyleX in a project without the plugin will not build.
- Version verified: **0.7.22 (2026-12-11)**. Commands/props above are from that
  version's generated AGENTS.md + `astryx help`/`astryx docs` output — after any
  upgrade, re-run `init --features agents`, re-read AGENTS.md, and run
  `astryx upgrade --from <old> --apply`; don't trust this file over the installed CLI.
- `experimental export` is experimental and only works for Astryx-built pages.
- Doctor passing = design-system compliance, not proof the app logic works —
  still run/test the app itself before calling it done.
