# gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils
- **Objects:** 10
- **Updated:** 2026-12-02 11:11:26

## Objects

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "R", 
    "RECRUIT_BG_DYN", 
    "backport", 
    "getIcon", 
    "getIconBackground", 
    "getIconName", 
    "getSortedItems", 
    "getTitle", 
    "getTitleFromTokenData", 
    "recruit_helper", 
    "replaceHyphenToUnderscore"
  ]
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.RECRUIT_BG_DYN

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

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName=, isFemale=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconBackground

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resurceID=, dynIconName=, dynPath=ResAccessor(resId=36460, path=R.images.gui.maps.icons.tankmen.windows.recruits.r)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getSortedItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unsortedItems, itemsOrderedList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitleFromTokenData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)