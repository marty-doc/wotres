# comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl
- **Objects:** 26
- **Updated:** 2026-12-02 10:58:31

## Objects

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Comp7EquipmentController", 
    "Comp7ReplayEquipmentController", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TAG_TO_ITEM", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "PoiEquipmentNamesByPoiType", 
    "PoiStateUpdateSystem", 
    "REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "events", 
    "g_eventBus", 
    "typing", 
    "vehicles", 
    "viewvalues"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7EquipmentController__addPoiByType", 
    "_Comp7EquipmentController__getPoiEquipment", 
    "_Comp7EquipmentController__onPoiAdded", 
    "_Comp7EquipmentController__onRoleEquipmentCounterChanged", 
    "_Comp7EquipmentController__onRoleEquipmentStateChanged", 
    "_Comp7EquipmentController__rediscoverPoi", 
    "_Comp7EquipmentController__rediscoverRoleSkill", 
    "clear", 
    "createItem", 
    "getRoleEquipmentCounter", 
    "getRoleEquipmentPreviousState", 
    "getRoleEquipmentState", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "createItem"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController - **INHERITS** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> CGF (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)