# last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl
- **Objects:** 48
- **Updated:** 2026-12-02 11:20:28

## Objects

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HitData", 
    "HitDirectionController", 
    "HitType", 
    "LSHitDirectionController", 
    "LSHitDirectionControllerPlayer", 
    "LS_ROLE_PREFIX", 
    "absolute_import", 
    "getVehicleRole"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData._HitData__buildFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCriticalFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCritsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getHitFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getPlayerVehicleMaxHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isAttackerAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleAbilityConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isCritical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isFriendlyFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isHighExplosive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isNonPlayerAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController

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

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Damage and Destruction

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Detection and Visibility, Equipment and Consumables

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._hideAllHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.artyHitIsPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getHit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.removeArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType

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

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addHit"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LS_ROLE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

## Relationships

- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getHitFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleName (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.extend (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCriticalFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCritsCount (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getDamage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isCritical (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData._HitData__buildFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isFriendlyFire (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleConsumables (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isAttackerAlly (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBlocked (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isDamage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isHighExplosive (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer - **INHERITS** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addHit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getHit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType._member_type_ (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController.addHit (Runtime class dictionary)