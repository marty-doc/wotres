# gui.battle_control.controllers.hit_direction_ctrl.pulls

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.hit_direction_ctrl.pulls
- **Objects:** 125
- **Updated:** 2026-12-02 11:04:07

## Objects

### gui.battle_control.controllers.hit_direction_ctrl.pulls

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION_EPSILON_YAW", 
    "ArtyHitPredictionPull", 
    "BaseHitPull", 
    "BigWorld", 
    "DAMAGE_INDICATOR", 
    "GUI_SETTINGS", 
    "HIT_FLAGS", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitDamagePull", 
    "HitDirection", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "PREDICTION_INDICATOR_MAX_ON_SCREEN", 
    "SoundGroups", 
    "_AGGREGATED_HIT_BITS", 
    "absolute_import", 
    "almostZero", 
    "avatar_getter", 
    "dependency", 
    "math", 
    "partial", 
    "range", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ARTY_HIT_PREDICTION_EPSILON_YAW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1e-05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArtyHitPredictionPull__angleDelta", 
    "_ArtyHitPredictionPull__hasHitNear", 
    "_ArtyHitPredictionPull__hitSounds", 
    "_ArtyHitPredictionPull__pollIsFull", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "clear", 
    "hitNeedPostponed"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._hitShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.hitNeedPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_BaseHitPull__callbackIDs", 
    "_BaseHitPull__postponedHits", 
    "_BaseHitPull__tryShowPostponedHit", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "_pull", 
    "_tickToHideHit", 
    "addHit", 
    "clear", 
    "clearHideCallback", 
    "clearHideCallbacks", 
    "findHit", 
    "findPostponedHit", 
    "getHit", 
    "getNextHit", 
    "hideAllHits", 
    "hideHit", 
    "hitNeedPostponed", 
    "invalidateSettings", 
    "isValidHit", 
    "postponedHit", 
    "redraw", 
    "removePostponedHit", 
    "setIndicator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._BaseHitPull__tryShowPostponedHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._hitShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._tickToHideHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findPostponedHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getNextHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideAllHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hitNeedPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.isValidHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.postponedHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.redraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.removePostponedHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.setIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.DAMAGE_INDICATOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HP_DAMAGE", 
    "IS_ALLAY", 
    "IS_BATTLE_CONSUMABLES", 
    "IS_BLOCKED", 
    "IS_CRITICAL", 
    "IS_HIGH_EXPLOSIVE", 
    "IS_NON_PLAYER_ATTACK_REASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull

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

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.isValidHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.setIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HitDirection__hitData", 
    "_HitDirection__idx", 
    "_HitDirection__indicator", 
    "_HitDirection__isShown", 
    "_HitDirection__startTime", 
    "clear", 
    "getHitData", 
    "getIndex", 
    "getIndicator", 
    "getStartTime", 
    "getTimeLeft", 
    "hide", 
    "isShown", 
    "redraw", 
    "setIndicator", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getHitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.isShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.redraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.setIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.pulls.PREDICTION_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.pulls._AGGREGATED_HIT_BITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.almostZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.pulls.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getNextHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._BaseHitPull__tryShowPostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.removePostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findPostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.postponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallback (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._tickToHideHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.redraw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getHitData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.hide (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.isShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.show (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.redraw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getStartTime (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.DAMAGE_INDICATOR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_FLAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **IMPORTS** -> math (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range.count (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range.index (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range.start (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range.step (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls - **IMPORTS** -> BigWorld (Runtime module namespace reference)