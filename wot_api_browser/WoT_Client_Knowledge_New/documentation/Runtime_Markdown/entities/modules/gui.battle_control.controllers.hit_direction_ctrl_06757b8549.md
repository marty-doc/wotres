# gui.battle_control.controllers.hit_direction_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.hit_direction_ctrl
- **Objects:** 36
- **Updated:** 2026-12-02 11:04:06

## Objects

### gui.battle_control.controllers.hit_direction_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/hit_direction_ctrl/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "HitType", 
    "IHitIndicator", 
    "absolute_import", 
    "base", 
    "collectHitDirectionController", 
    "components", 
    "createHitDirectionController", 
    "ctrl", 
    "hit_data", 
    "pulls"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_HitDirectionController__arenaDP", 
    "_HitDirectionController__callbackIDs", 
    "_HitDirectionController__clearHideCallbacks", 
    "_HitDirectionController__controllingVehicleID", 
    "_HitDirectionController__damageIndicatorAllies", 
    "_HitDirectionController__damageIndicatorCrits", 
    "_HitDirectionController__damageIndicatorExtType", 
    "_HitDirectionController__handleGUIVisibility", 
    "_HitDirectionController__isFriendlyFireMode", 
    "_HitDirectionController__isVisible", 
    "_HitDirectionController__onPostmortemKillerVision", 
    "_HitDirectionController__onSettingsChanged", 
    "_HitDirectionController__onVehicleControlling", 
    "_HitDirectionController__uiHitComponents", 
    "_hideAllHits", 
    "addArtyHitPrediction", 
    "addHit", 
    "artyHitIsPostponed", 
    "clearViewComponents", 
    "getControllerID", 
    "getHit", 
    "isVisible", 
    "lobbyContext", 
    "removeArtyHitPrediction", 
    "sessionProvider", 
    "setViewComponents", 
    "setVisible", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Damage and Destruction

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Detection and Visibility, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._hideAllHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.artyHitIsPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getHit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.removeArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.HitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "setVisible", 
    "showHitDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.collectHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, defaultHitDirectionType, defaultHitDirectionPlayerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.createHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.showHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.destroy (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getHitType (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.hideHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl.base (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl.components (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.HitType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.HitType - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)