# gui.Scaleform.daapi.view.lobby.clans.profile

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.profile
- **Objects:** 5
- **Updated:** 2026-12-02 11:01:06

## Objects

### gui.Scaleform.daapi.view.lobby.clans.profile

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ClanProfileBaseView", 
    "ClanProfileGlobalMapInfoView", 
    "ClanProfileGlobalMapPromoView", 
    "ClanProfileGlobalMapView", 
    "ClanProfileMainWindow", 
    "ClanProfilePersonnelView", 
    "ClanProfileStrongholdsView", 
    "ClanProfileSummaryView", 
    "ClanProfileTableStatisticsView", 
    "MAX_MEMBERS_IN_CLAN", 
    "R", 
    "absolute_import", 
    "backport", 
    "clan_statistics_vos", 
    "getArenaGeometryName", 
    "getI18ArenaById"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.MAX_MEMBERS_IN_CLAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.R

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

### gui.Scaleform.daapi.view.lobby.clans.profile.getArenaGeometryName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.getI18ArenaById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileStrongholdsView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapInfoView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.clan_statistics_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapPromoView (Runtime module namespace reference)