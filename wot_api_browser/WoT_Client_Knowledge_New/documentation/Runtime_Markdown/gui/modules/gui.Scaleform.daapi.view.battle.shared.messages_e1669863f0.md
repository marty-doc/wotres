# gui.Scaleform.daapi.view.battle.shared.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.messages
- **Objects:** 26
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PlayerMessages", 
    "VehicleErrorMessages", 
    "VehicleMessages", 
    "absolute_import", 
    "fading_messages", 
    "player_messages", 
    "vehicle_errors", 
    "vehicle_messages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PlayerMessages__onCombatEquipmentUpdated", 
    "_PlayerMessages__onShowDestructibleEntityMessageByCode", 
    "_PlayerMessages__onShowPlayerMessageByKey", 
    "_addGameListeners", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "_onShowPlayerMessageByCode", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, entityID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._getPostfixFromEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterID, eqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onShowPlayerMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleErrorMessages__onCrosshairLayoutChanged", 
    "_VehicleErrorMessages__onShowVehicleErrorByKey", 
    "_addGameListeners", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleMessages__formatEntity", 
    "_VehicleMessages__handleMemoryCriticalMessage", 
    "_VehicleMessages__handleScreenShotMade", 
    "_VehicleMessages__onShowVehicleMessageByCode", 
    "_VehicleMessages__onShowVehicleMessageByKey", 
    "_addGameListeners", 
    "_dispose", 
    "_getPlayerInfo", 
    "_populate", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__formatEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onShowPlayerMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages (Runtime module namespace reference)