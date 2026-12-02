# gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors
- **Objects:** 7
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LOG_DEBUG", 
    "VehicleErrorMessages", 
    "absolute_import", 
    "fading_messages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages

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

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)