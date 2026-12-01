# Selecting modules

The TUI has two screens. The **Select** screen is a full-window module picker;
++enter++ (or any action key) moves to the **Run** screen — a status board with
a live output pane for the highlighted module.

Type `/` to narrow the list as you type, ++space++ to mark modules, `*` to grab
everything visible, and `[` / `]` to fold the tree by depth. Scope a run across
a big monorepo in seconds — no cd-ing around.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" poster="/assets/rug/demo-select.jpg" aria-label="Filtering the module list live, multi-selecting, and folding the tree by depth">
    <source src="/assets/rug/demo-select.mp4" type="video/mp4">
  </video>
</figure>

From here an action key starts a run on the selection: `i` init, `u` init
`-upgrade`, `p` plan, `a` apply, `d` destroy, `U` force-unlock. `s` opens the
[state explorer](state-explorer.md) for the highlighted module.

The minimum usable terminal size is 40×10.

The full list of keys is in the
[key bindings reference](../reference/key-bindings.md#select-screen). What rug
lists as a module is described under
[Module discovery](../reference/modules.md).
