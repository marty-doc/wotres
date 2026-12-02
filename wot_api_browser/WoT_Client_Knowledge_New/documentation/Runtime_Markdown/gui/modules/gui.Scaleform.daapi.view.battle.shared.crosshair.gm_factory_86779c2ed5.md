# gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory
- **Objects:** 143
- **Updated:** 2026-12-02 11:00:45

## Objects

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BattleReplay", 
    "DefaultGunMarkerComponent", 
    "GUN_MARKER_TYPE", 
    "GunMarkerComponent", 
    "GunMarkersComponents", 
    "GunMarkersSetInfo", 
    "SPGGunMarkerComponent", 
    "Type", 
    "VehicleArenaInfoVO", 
    "VehicleMechanicKeys", 
    "VideoGunMarkerComponent", 
    "_CONSTANTS", 
    "_ControlMarkersFactory", 
    "_DevControlMarkersFactory", 
    "_EquipmentMarkersFactory", 
    "_FACTORIES_COLLECTION", 
    "_GUN_MARKER_LINKAGES", 
    "_GunMarkersFactories", 
    "_GunMarkersFactory", 
    "_OptionalMarkersFactory", 
    "_VIEW_ID", 
    "absolute_import", 
    "createComponents", 
    "overrideComponents", 
    "useDefaultGunMarkers"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent._createView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GUN_MARKER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_clearDataProvider", 
    "_createView", 
    "_setupDataProvider", 
    "addView", 
    "destroy", 
    "getMarkerType", 
    "getName", 
    "getScale", 
    "getViewID", 
    "getViewSettings", 
    "isActive", 
    "removeView", 
    "setActive", 
    "setDataProvider", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._clearDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._createView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._setupDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addView", 
    "clear", 
    "getComponentByName", 
    "getComponentByType", 
    "getComponentsNumber", 
    "getViewSettings", 
    "popComponent", 
    "removeView", 
    "setScale", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentsNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.popComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GunMarkersSetInfo__gunMarkersFlags", 
    "_GunMarkersSetInfo__isFlagActivated", 
    "clientMarkerDataProvider", 
    "clientSPGMarkerDataProvider", 
    "dualAccMarkerDataProvider", 
    "isArtyHitActivated", 
    "isClientMarkerActivated", 
    "isEnabledInVideoMode", 
    "isServerMarkerActivated", 
    "serverMarkerDataProvider", 
    "serverSPGMarkerDataProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isArtyHitActivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isClientMarkerActivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isEnabledInVideoMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isServerMarkerActivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createView", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent._createView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "_VehicleArenaInfoVO__compare", 
    "_VehicleArenaInfoVO__getInvitationStatus", 
    "_VehicleArenaInfoVO__getPlayerStatus", 
    "_VehicleArenaInfoVO__getVehicleStatus", 
    "_VehicleArenaInfoVO__prefixBadge", 
    "_VehicleArenaInfoVO__suffixBadge", 
    "_applyBotDisplayStatus", 
    "_applyBotName", 
    "badges", 
    "botDisplayStatus", 
    "classTagGetter", 
    "dogTag", 
    "dogTagModel", 
    "events", 
    "gameModeSpecific", 
    "getBadgeExtraInfo", 
    "getDisplayedClassTag", 
    "getDisplayedName", 
    "getIGRLabel", 
    "getImprovedRammingAnimationDamage", 
    "getPlayerStatusInTeam", 
    "getSquadID", 
    "getTypeInfo", 
    "hasDualAccuracy", 
    "invitationDeliveryStatus", 
    "isActionsDisabled", 
    "isAlive", 
    "isAutoShootGunVehicle", 
    "isChatCommandsDisabled", 
    "isDualGunVehicle", 
    "isEnemy", 
    "isObserver", 
    "isPlayer", 
    "isPlayerVehicle", 
    "isReady", 
    "isSPG", 
    "isSquadCreator", 
    "isSquadMan", 
    "isTeamKiller", 
    "isTwinGunVehicle", 
    "overriddenBadge", 
    "player", 
    "playerStatus", 
    "prebattleID", 
    "prestigeGradeMarkID", 
    "prestigeLevel", 
    "ranked", 
    "selectedBadge", 
    "selectedSuffixBadge", 
    "squadIndex", 
    "team", 
    "teamPanelMode", 
    "update", 
    "updateEvents", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updatePrestige", 
    "updateRanked", 
    "updateVehicleDogTag", 
    "updateVehicleStatus", 
    "vehicleID", 
    "vehicleStatus", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (forbidInBattleInvitations=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isAlive=, isAvatarReady=, stopRespawn=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotDisplayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getBadgeExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getIGRLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getImprovedRammingAnimationDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getPlayerStatusInTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getSquadID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getTypeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.hasDualAccuracy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isActionsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAutoShootGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isChatCommandsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isDualGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTwinGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedSuffixBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePrestige

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateRanked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getViewSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent.getViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "ACCURACY_GUN_MARKER_DEBUG_LINKAGE", 
    "ACCURACY_GUN_MARKER_LINKAGE", 
    "ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "AIM_DAMAGE_STAGE_0", 
    "AIM_DAMAGE_STAGE_1", 
    "AIM_DAMAGE_STAGE_2", 
    "ARCADE_DUAL_ACC_GUN_MARKER_NAME", 
    "ARCADE_GUN_MARKER_NAME", 
    "ARTY_HIT_MARKER_LINKAGE", 
    "ARTY_HIT_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "CHARGE_GUN_ARCADE_MARKER_NAME", 
    "CHARGE_GUN_MARKER_DEBUG_LINKAGE", 
    "CHARGE_GUN_MARKER_LINKAGE", 
    "CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ARCADE_GUN_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_DUAL_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_DUAL_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_SNIPER_GUN_MARKER_NAME", 
    "DEBUG_SPG_GUN_MARKER_NAME", 
    "DEBUG_TWIN_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_TWIN_GUN_SNIPER_MARKER_NAME", 
    "DISPERSION_CIRCLE_RELOADING_TYPES", 
    "DUAL_GUN_ARCADE_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_NAME", 
    "DUAL_GUN_SNIPER_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_NAME", 
    "GUN_MARKER_DEBUG_LINKAGE", 
    "GUN_MARKER_LINKAGE", 
    "GUN_MARKER_SPG_DEBUG_LINKAGE", 
    "GUN_MARKER_SPG_LINKAGE", 
    "GUN_TAG_RELOADING_TYPES", 
    "GUN_TAG_SHOT_RESULT_TYPES", 
    "LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "LOW_CHARGE_SHOT_GUN_MARKER_LINKAGE", 
    "LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "PENETRATION_FX_LINKAGE", 
    "SNIPER_DUAL_ACC_GUN_MARKER_NAME", 
    "SNIPER_GUN_MARKER_NAME", 
    "SPG_GUN_MARKER_NAME", 
    "TWIN_GUN_ARCADE_MARKER_NAME", 
    "TWIN_GUN_MARKER_DEBUG_LINKAGE", 
    "TWIN_GUN_MARKER_LINKAGE", 
    "TWIN_GUN_SNIPER_MARKER_NAME", 
    "VIDEO_GUN_MARKER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_createAccuracyGunMarkers", 
    "_createArcadeMarker", 
    "_createAuxiliaryRocketLauncherGunMarkers", 
    "_createChargeGunMarkers", 
    "_createDefaultMarkers", 
    "_createDualAccMarkers", 
    "_createDualGunMarkers", 
    "_createLowChargeShotGunMarkers", 
    "_createSPGMarker", 
    "_createSPGMarkers", 
    "_createSniperMarker", 
    "_createTwinGunMarkers", 
    "_getMarkerType", 
    "_hasDualAccuracyMarkers", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAccuracyGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createArcadeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createChargeGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDefaultMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualAccMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createLowChargeShotGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSniperMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createTwinGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._getMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._hasDualAccuracyMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_createAccuracyGunDebugMarkers", 
    "_createAccuracyGunMarkers", 
    "_createAuxiliaryRocketLauncherDebugMarkers", 
    "_createAuxiliaryRocketLauncherGunMarkers", 
    "_createChargeGuDebugnMarkers", 
    "_createChargeGunMarkers", 
    "_createDebugMarkers", 
    "_createDefaultMarkers", 
    "_createDualGunDebugMarkers", 
    "_createDualGunMarkers", 
    "_createLowChargeShotGunDebugMarkers", 
    "_createLowChargeShotGunMarkers", 
    "_createSPGDebugMarkers", 
    "_createSPGMarkers", 
    "_createTwinGunDebugMarkers", 
    "_createTwinGunMarkers", 
    "_hasDualAccuracyMarkers", 
    "_useDebugMarkers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGuDebugnMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDefaultMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._hasDualAccuracyMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._useDebugMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createArtyHitMarker", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory._createArtyHitMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_create", 
    "create", 
    "override"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories._create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_components", 
    "_createMarker", 
    "_findMarker", 
    "_getMarkerDataProvider", 
    "_getSPGDataProvider", 
    "_markersInfo", 
    "_vehicleInfo", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._findMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getMarkerDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getSPGDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createVideoMarker", 
    "create"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory._createVideoMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.createComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.overrideComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (components, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.useDefaultGunMarkers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy

## Relationships

- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createLowChargeShotGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDefaultMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createDualAccMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSniperMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._hasDualAccuracyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createSPGMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createArcadeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createChargeGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAccuracyGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createTwinGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.getComponentsNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersComponents.popComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.SPGGunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.DefaultGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleDogTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadMan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getIGRLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getBadgeExtraInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedBadge (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.selectedSuffixBadge (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isChatCommandsDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getTypeInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isDualGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.hasDualAccuracy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateInvitationStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isActionsDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getSquadID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updatePrestige (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotDisplayStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSquadCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTeamKiller (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isSPG (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isTwinGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isEnemy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO._applyBotName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getDisplayedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.getPlayerStatusInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.updateRanked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VehicleArenaInfoVO.isAutoShootGunVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._ControlMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDefaultMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._hasDualAccuracyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createSPGDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._useDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createDualGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAccuracyGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createChargeGuDebugnMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createTwinGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createLowChargeShotGunDebugMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._DevControlMarkersFactory._createAuxiliaryRocketLauncherGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory._createArtyHitMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._EquipmentMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory._createVideoMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._OptionalMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories._create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.override (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactories.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.Type._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GUN_MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.VideoGunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isClientMarkerActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isEnabledInVideoMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isArtyHitActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkersSetInfo.isServerMarkerActivated (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._clearDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory.GunMarkerComponent._setupDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._findMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getSPGDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory._GunMarkersFactory._getMarkerDataProvider (Runtime class dictionary)