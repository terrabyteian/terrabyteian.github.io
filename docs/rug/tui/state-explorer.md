# State explorer

Press `s` on any module to open the state explorer: resources grouped by child
module, tainted resources flagged, `/` filtering by address, and ++enter++ to
inspect any resource's attributes as highlighted JSON.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-explorer.json" data-poster="0.3" poster="/assets/rug/demo-explorer.jpg" aria-label="Browsing 48 state resources grouped by module, filtering, and inspecting one">
    <source src="/assets/rug/demo-explorer.mp4" type="video/mp4">
  </video>
</figure>

Resources are grouped by child module: a header row like `▸ module.net (3)`
sits above its indented member resources.

The explorer shows the state terraform itself would use: the active
workspace's file for a local backend, or the output of `state pull` for a
remote one.

## Sensitive values

The attribute view hides every value the state file lists as sensitive —
values fed from a `sensitive = true` variable, and provider-sensitive
attributes such as `random_password.result` where the state records them — as
`tofu state show` does. They show as `(sensitive)` until you press `v`, and
revealing them lasts only until you leave that resource.

## Targeting

++space++ on a module header selects the whole module as a single `-target=`;
on a resource it selects that resource alone. Targeted operations act on the
current selection, or the highlighted row if nothing is selected. The confirm
dialog counts every resource a module address covers, including those a filter
hides.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-targeted.json" data-poster="0.22" poster="/assets/rug/demo-targeted.jpg" aria-label="Selecting a whole child module in the explorer and running a targeted plan and apply">
    <source src="/assets/rug/demo-targeted.mp4" type="video/mp4">
  </video>
</figure>

*The `·T{n}` chip on a task counts its `-target=` addresses.*

| Key | Operation |
|---|---|
| `p` | Targeted plan (`plan -target=…`) |
| `a` | Targeted apply (`apply -target=…`, with confirmation) |
| `d` | Targeted destroy (`destroy -target=…`, with confirmation) |
| `t` | Taint (module selections expand to member resources; data sources skipped) |
| `D` | Remove from state (`state rm`, accepts module addresses) |

Operations launched from the state explorer appear on the Run screen task
board, joining the existing session or creating one. A targeted task shows a
`·T{n}` count next to its command (e.g. `apply·T2`), where `n` is the number of
`-target=` addresses.

A targeted plan is [cached](cached-plans.md#targeted-plans) like any other.
Targeted apply and destroy launched from the explorer run `-target=…` directly
and never consume the cached plan.

The full list of keys is in the
[key bindings reference](../reference/key-bindings.md#state-explorer).
