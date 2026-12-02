# open_bundle.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.shared.event_dispatcher
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:21

## Objects

### open_bundle.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "R", 
    "absolute_import", 
    "showIntro", 
    "showOpenBundleConfirmDialog", 
    "showOpenBundleMainView", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.shared.event_dispatcher.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.shared.event_dispatcher.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.shared.event_dispatcher.showOpenBundleConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### open_bundle.gui.shared.event_dispatcher.showOpenBundleMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### open_bundle.gui.shared.event_dispatcher.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.shared.event_dispatcher.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases
