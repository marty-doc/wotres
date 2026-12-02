# gui.impl.lobby.clan_supply

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:02

## Objects

### gui.impl.lobby.clan_supply

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "bonus_packers", 
    "clan_supply_helpers", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "info_view", 
    "main_view", 
    "pages", 
    "sound_helper", 
    "states"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.clan_supply_helpers (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.info_view (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.bonus_packers (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.states (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.main_view (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.pages (Runtime module namespace reference)
- gui.impl.lobby.clan_supply - **IMPORTS** -> gui.impl.lobby.clan_supply.sound_helper (Runtime module namespace reference)