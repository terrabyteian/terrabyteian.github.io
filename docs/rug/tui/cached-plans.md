# Cached plans

A successful plan is saved per module and badged `P:{age}`. Apply consumes that
saved plan instead of re-planning, and the confirm dialog shows which plan
it will use and how old it is. If a new plan lands while the dialog is open,
rug shows it and asks again. No drift between what you reviewed and what ships.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-cached-plan.json" data-poster="0.6" poster="/assets/rug/demo-cached-plan.jpg" aria-label="Planning a module, then applying the cached plan it produced">
    <source src="/assets/rug/demo-cached-plan.mp4" type="video/mp4">
  </video>
</figure>

## Plans never touch disk

Plan output can contain secrets, so saved plans are never written to the
filesystem. rug holds each plan in memory (Linux) or in an unlinked anonymous
file (macOS) and hands it to terraform via `/dev/fd`, so it has no filesystem
path and vanishes when rug exits, even on a crash.

## Targeted plans

A plan made from the [state explorer](state-explorer.md#targeting) with
`-target=` addresses is cached too. Its badge carries a `·T{n}` suffix —
`P:{age}·T{n}` — and applying it warns you in the confirm dialog and lists
exactly which addresses the apply covers.
