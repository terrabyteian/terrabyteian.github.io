# Selecting modules

The TUI has two screens. The **Select** screen is a full-window module picker;
++enter++ (or any action key) moves to the **Run** screen — a status board with
a live output pane for the highlighted module.

Type `/` to narrow the list as you type, ++space++ to mark modules, `*` to grab
everything visible, and `[` / `]` to fold the tree by depth. The last part of
each path stays bold and visible even when the path is too long to fit.

The shaded row follows the cursor. A dot beside a module means you’ve marked
it, even after the cursor moves away. The counter at the bottom right shows
your position in the visible list.

Filtering and folding preserve marks. If the footer reads
`4 selected · 2 hidden`, all four modules will enter the session. To start
over with just the filtered list, press `c` to clear marks and reset depth,
then `*` to mark every match. With no marks, ++enter++ opens the highlighted
module.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-select.json" data-poster="0.3" poster="/assets/rug/demo-select.jpg" aria-label="Filtering the module list live, multi-selecting, and folding the tree by depth">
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
