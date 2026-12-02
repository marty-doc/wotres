# grinch.gui.battle_control.controllers.hit_direction_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.hit_direction_control
- **Objects:** 34
- **Updated:** 2026-12-02 11:00:22

## Objects

### grinch.gui.battle_control.controllers.hit_direction_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/hit_direction_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchHitDamagePull", 
    "GrinchHitDirectionController", 
    "GrinchHitDirectionControllerPlayer", 
    "HitDamagePull", 
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MAX_INDICATORS", 
    "maxIndicators"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull.maxIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DAMAGE_PULL_CLASS"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController._DAMAGE_PULL_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_HitDamagePull__sessionProvider", 
    "_compareHits", 
    "_createPull", 
    "invalidateSettings", 
    "isValidHit", 
    "setIndicator", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.isValidHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.setIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController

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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__clearHideCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Damage and Destruction

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Detection and Visibility, Equipment and Consumables

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._hideAllHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.artyHitIsPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getHit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.removeArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer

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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

## Relationships

- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull.maxIndicators (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._createPull (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.setIndicator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._compareHits (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.isValidHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.invalidateSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._hideAllHits (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.isVisible (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.clearViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setVisible (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionControllerPlayer - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController._DAMAGE_PULL_CLASS (Runtime class dictionary)