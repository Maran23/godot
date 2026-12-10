# Findings

All in `editor/script/script_editor_plugin.cpp`, reproduced on 4.8.beta2 without plugins.
All fixes are built on 52535d7ab2 and checked headless with the repros.

## Save in the close dialog loses the edit when the file changed on disk

- **Repro:** Edit `c.gd`, change it outside of Godot as well, close its tab, then Save.
- **Result:** The tab closes and the edit is lost. With Close All, the dialog about the external change
  opens on top of the next close dialog ("Attempting to make child window exclusive").
- **Cause:** `save_current_script()` returns without saving when the user needs to be asked, but `_close_tab()`
  closes anyway.
- **Fix:** Keep the tab and stop the close queue when the script is still unsaved. The tab needs to be closed again
  after answering. Close All needs the fix below as well.

## Close All applies the answer to the wrong script

- **Repro:** Edit `a.gd`, `b.gd`, `c.gd`. Close All, Save `c.gd`, then Discard `b.gd` and the next one.
- **Result:** `b.gd` is saved and `c.gd` is discarded.
- **Cause:** The dialog hides before it emits `confirmed`. Hiding continues the queue, which already selects the next
  tab, and the answer applies to the current tab.
- **Fix:** `CONNECT_DEFERRED` for the `visibility_changed` connection in `_queue_close_tabs()`.

## Reloading a script from disk moves the focus to a hidden editor

- **Repro:** Open `a.gd` and `c.gd`, select `a.gd`, leave it unsaved. Change `c.gd` outside of Godot, then save `a.gd`.
  Or, without unsaved changes, return to the Godot window instead of saving. Type something.
- **Result:** The hidden `c.gd` editor has the focus, the typed text is lost.
- **Cause:** `_reload_scripts()` calls `set_edit_state(state)`, where `p_grab_focus` defaults to `true`
  (since 246ce46513).
- **Fix:** `set_edit_state(state, false)`.

## Script list keeps closed scripts when Close All is canceled

- **Repro:** Open `a.gd`, `b.gd`, `c.gd`, only edit `a.gd` (the first one). Close All, then Cancel.
- **Result:** One tab is open, but the script list shows two entries until e.g. a file is opened.
- **Cause:** `_close_tab()` only updates the list when the close queue is empty. The unsaved script is still queued
  while the tab before it in the queue closes, and Cancel does not update the list.
- **Fix:** Update the list in `_queue_close_tabs()` before asking.
