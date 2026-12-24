# Cached plans

A successful plan is saved per module and badged `P:{age}`. Apply consumes that
saved plan instead of re-planning, and the confirm dialog shows what each plan
changes (`+1 ~0 -2`, destroys in red), how old it is, and the total for several
modules. If a new plan lands while the dialog is open, rug shows it and asks
again. No drift between what you reviewed and what ships.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-cached-plan.json" data-poster="0.6" poster="/assets/rug/demo-cached-plan.jpg" aria-label="Planning a module, then applying the cached plan it produced">
    <source src="/assets/rug/demo-cached-plan.mp4" type="video/mp4">
  </video>
</figure>

`rug apply` and `rug destroy` on the command line work the same way: they plan, show
what would change, and apply those plans if you agree. See
[Reviewing before an apply](../headless.md#reviewing-before-an-apply).

## If files changed since the plan

The dialog warns, and marks the module `⚠`, when files have changed since the plan
started: your edit is not in that plan, or may not be if you made it while the plan
ran. You can still apply it, or plan again to include the edit.

rug compares the contents of what terraform reads by itself: the configuration of the
module and of the local modules it calls, `terraform.tfvars`, `*.auto.tfvars` and
`.terraform.lock.hcl`. It does not notice changes to a file passed with `-var-file` or
read by a function such as `file()`.

## When a plan is dropped

A saved plan is dropped once an apply, a destroy, a taint or a `state rm` has
changed the module's state, because terraform would refuse it as stale. Plan again to apply.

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
