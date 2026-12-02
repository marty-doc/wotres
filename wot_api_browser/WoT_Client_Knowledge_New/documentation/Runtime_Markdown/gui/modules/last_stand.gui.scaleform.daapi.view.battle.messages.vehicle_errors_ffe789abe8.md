# last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors
- **Objects:** 10
- **Updated:** 2026-12-02 11:21:20

## Objects

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_errors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LSVehicleErrorMessages", 
    "VehicleErrorMessages", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._addGameListeners (Runtime class dictionary)