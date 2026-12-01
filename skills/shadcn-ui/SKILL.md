---
name: shadcn-ui
description: Work correctly with shadcn/ui - project context from `shadcn info`, CLI (init, add, search, docs, view, diff, apply presets), composition rules (FieldGroup forms, ToggleGroup, Card parts, Dialog titles, Empty, Skeleton, Badge), semantic theming with Tailwind v4 and OKLCH, restyling via cva, registries, MCP, and applying a DESIGN.md to a shadcn theme. Use in any project with components.json, when the user mentions shadcn, a registry (@shadcn, @tailark, owner/repo), a --preset code, or asks for forms, dashboards, settings pages or login screens on the web.
---

# shadcn/ui

Components are copied into the project as source by the CLI. Run commands with the project's runner (`npx shadcn@latest`, `pnpm dlx shadcn@latest`, `bunx --bun shadcn@latest`). For the official, always-current rules, the user can also install the upstream skill: `npx skills add shadcn/ui`.

## Context first

Run `npx shadcn@latest info --json` before any shadcn work. Read: `framework`, `tailwindVersion` (v4 uses `@theme inline`; v3 uses `tailwind.config`), `tailwindCssFile` (edit this one, never create another), `aliases` (never hardcode `@/`), `base` (`radix` → `asChild`, `base` → `render`), `iconLibrary` (never assume lucide), `isRSC` (`"use client"` for interactive components), `style`, `packageManager`, installed `components`, `resolvedPaths`.

## Workflow

1. Check installed components before adding; don't re-add.
2. Find: `npx shadcn@latest search @shadcn -q "sidebar"` (and community registries).
3. Docs before code: `npx shadcn@latest docs button dialog` and fetch the URLs. Don't guess APIs.
4. Add: `npx shadcn@latest add button card dialog`. Updating a modified component: `--dry-run` and `--diff <file>` first; never `--overwrite` without approval.
5. Read every added file. Fix composition, missing groups, wrong icon library, hardcoded import paths from third-party registries.
6. A block "from a registry" without a named registry → ask which one; never default.
7. Presets: `npx shadcn@latest preset decode <code>` to inspect; ask overwrite / partial (`apply <code> --only theme,font`) / merge / skip before switching. Never decode preset codes by hand.

## Principles

1. Existing components first; compose, don't reinvent (settings = Tabs + Card + Field; dashboard = Sidebar + Card + Chart + Table).
2. Built-in variants before custom styles (`variant="outline"`, `size="sm"`).
3. Semantic colors only: `bg-primary`, `text-muted-foreground`, `bg-background` — never `bg-blue-500`, never manual `dark:` color overrides.

## Rules

**Styling:** `className` for layout, not for recoloring or retypesetting components. `gap-*` not `space-*`. `size-*` for squares. `truncate`. `cn()` for conditionals. No manual `z-index` on overlays.

**Forms:** `FieldGroup` + `Field` + `FieldLabel` + `FieldDescription`; validation via `data-invalid` on `Field` and `aria-invalid` on the control. `InputGroup` with `InputGroupInput` / `InputGroupAddon` for inputs with buttons. 2–7 options → `ToggleGroup`. Related checkboxes/radios → `FieldSet` + `FieldLegend`.

**Composition:** items inside their group (`SelectGroup`, `DropdownMenuGroup`, `CommandGroup`). Dialog/Sheet/Drawer always have a Title (`sr-only` if hidden). Full Card parts (`CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`). `TabsTrigger` inside `TabsList`. `Avatar` with `AvatarFallback`. Buttons have no `isLoading` — compose `Spinner` + `data-icon` + `disabled`.

**Use components, not markup:** `Alert` for callouts, `Empty` for empty states, `Separator` not `<hr>`, `Skeleton` not `animate-pulse` divs, `Badge` not styled spans, toasts via the project's toast (Base UI `toast` or `sonner`).

**Icons:** in buttons use `data-icon="inline-start|inline-end"`, no size classes inside components, pass icon components not string keys.

| Need | Component |
| --- | --- |
| Overlays | `Dialog`, `Sheet`, `Drawer`, `AlertDialog` (confirm) |
| Feedback | toast, `Alert`, `Progress`, `Skeleton`, `Spinner` |
| Navigation | `Sidebar`, `NavigationMenu`, `Breadcrumb`, `Tabs`, `Pagination` |
| Command palette | `Command` in `Dialog` |
| Charts | `Chart` (Recharts) |
| Chat UI | `MessageScroller`, `Message`, `Bubble`, `Attachment`, `Marker`, `Trace` |

## Theming to the direction

shadcn's default look is a starting point, not the design. Apply `DESIGN.md`:

1. Map tokens onto shadcn's variables in `tailwindCssFile`: `--background`, `--foreground`, `--card`, `--popover`, `--primary`, `--primary-foreground`, `--secondary`, `--muted`, `--muted-foreground`, `--accent`, `--destructive`, `--border`, `--input`, `--ring`, `--radius`, chart and sidebar colors — light and `.dark`, in OKLCH. Add the project's extra roles (`--surface-raised`, motion curves) under `@theme`.
2. Pin the radius scale, shadows, fonts and type utilities.
3. Restyle by editing component `cva` variants (heights, radii, padding together), not by piling `className` overrides at call sites.
4. Add the polish the defaults lack: `active:scale-[0.97]` on Button, trigger-origin on popovers (`origin-(--radix-popover-content-transform-origin)`), exact transition properties (`motion-web`).
5. Verify: typecheck, no console errors, dark mode, no horizontal overflow.

## MCP

If the shadcn MCP server is configured, use it to search, browse and install registry items; same rules apply (explicit registry, read added files).
