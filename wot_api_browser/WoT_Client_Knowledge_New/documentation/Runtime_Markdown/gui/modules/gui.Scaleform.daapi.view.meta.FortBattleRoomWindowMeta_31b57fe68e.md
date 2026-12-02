# gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:02:53

## Objects

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FortBattleRoomWindowMeta", 
    "RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setInfoS", 
    "as_setWaitingS", 
    "as_setWindowTitleS", 
    "onBrowseClanBattles", 
    "onCreatedBattleRoom", 
    "onJoinClanBattle", 
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, message, buttonLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWindowTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onBrowseClanBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onCreatedBattleRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID, peripheryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onJoinClanBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rallyId, slotIndex, peripheryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.RallyMainWindowWithSearch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onCreatedBattleRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onBrowseClanBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onJoinClanBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.RallyMainWindowWithSearch - **INHERITS** -> gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta (Runtime class __bases__)