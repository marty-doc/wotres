# gui.Scaleform.daapi.view.lobby.clans.clan_profile_event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.clan_profile_event
- **Objects:** 3
- **Updated:** 2026-12-02 11:01:04

## Objects

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/clan_profile_event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ClanProfileEvent", 
    "SharedEvent", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.ClanProfileEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE_CLAN_PROFILE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.ClanProfileEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.clan_profile_event.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)