# grinch.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.impl.lobby
- **Objects:** 5
- **Updated:** 2026-12-02 11:00:29

## Objects

### grinch.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GRINCH_UNIT_RESTRICTION", 
    "R", 
    "_EXT_INVALID_UNIT_MESSAGE_GETTERS", 
    "_getGrinchRestrictions", 
    "absolute_import", 
    "backport", 
    "banner_entry_point", 
    "i18n", 
    "mode_selector", 
    "page", 
    "platoon", 
    "post_battle", 
    "registerGrinchUnitRestrictionMessages"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ROLE_FULL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.UNIT_RESTRICTION", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### grinch.gui.impl.lobby._getGrinchRestrictions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.registerGrinchUnitRestrictionMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- grinch.gui.impl.lobby - **IMPORTS** -> grinch.gui.impl.lobby.post_battle (Runtime module namespace reference)
- grinch.gui.impl.lobby - **IMPORTS** -> grinch.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- grinch.gui.impl.lobby - **IMPORTS** -> grinch.gui.impl.lobby.banner_entry_point (Runtime module namespace reference)
- grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION - **INHERITS** -> gui.prb_control.settings.UNIT_RESTRICTION (Runtime class __bases__)
- grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby - **IMPORTS** -> grinch.gui.impl.lobby.platoon (Runtime module namespace reference)
- grinch.gui.impl.lobby - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- grinch.gui.impl.lobby - **IMPORTS** -> grinch.gui.impl.lobby.page (Runtime module namespace reference)