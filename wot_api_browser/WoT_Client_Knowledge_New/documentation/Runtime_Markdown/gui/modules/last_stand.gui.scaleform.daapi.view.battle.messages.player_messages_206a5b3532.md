# last_stand.gui.scaleform.daapi.view.battle.messages.player_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.messages.player_messages
- **Objects:** 6
- **Updated:** 2026-12-02 11:21:20

## Objects

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LSPlayerMessages", 
    "absolute_import", 
    "player_messages", 
    "vehicles"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LSPlayerMessages__replaceVehicleName", 
    "_SKIP_MESSAGES", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argName, vehId, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._getPostfixFromEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterID, eqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages - **IMPORTS** -> items.vehicles (Runtime module namespace reference)