# gui.impl.lobby.easy_tank_equip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip
- **Objects:** 4
- **Updated:** 2026-12-02 11:11:54

## Objects

### gui.impl.lobby.easy_tank_equip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "cards", 
    "data_providers", 
    "easy_tank_equip_buy_price_builder", 
    "easy_tank_equip_deal_panel", 
    "easy_tank_equip_presenter", 
    "easy_tank_equip_vehicle", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

## Relationships

- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.data_providers (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.cards (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip - **IMPORTS** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel (Runtime module namespace reference)