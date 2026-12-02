# last_stand.gui.scaleform.daapi.view.battle.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.messages
- **Objects:** 16
- **Updated:** 2026-12-02 11:21:20

## Objects

### last_stand.gui.scaleform.daapi.view.battle.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LSPlayerMessages", 
    "LSVehicleErrorMessages", 
    "LSVehicleMessages", 
    "absolute_import", 
    "player_messages", 
    "vehicle_errors", 
    "vehicle_messages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argName, vehId, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterID, eqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_addGameListeners", 
    "_onPostMortemSwitched", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SKIP_EVENT_KEYS", 
    "_addGameListeners", 
    "_getPlayerInfo", 
    "_onPostMortemSwitched", 
    "_removeGameListeners", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.battle.messages.player_messages (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages (Runtime module namespace reference)