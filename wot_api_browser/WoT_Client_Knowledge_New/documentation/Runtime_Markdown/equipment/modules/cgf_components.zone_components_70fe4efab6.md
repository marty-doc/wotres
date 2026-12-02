# cgf_components.zone_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_components.zone_components
- **Objects:** 234
- **Updated:** 2026-12-02 10:57:56

## Objects

### cgf_components.zone_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/zone_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CompProp", 
    "IBattleSessionProvider", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "MapZoneSystem", 
    "RandomEventZoneUINotification", 
    "RandomEventZoneUINotificationType", 
    "TYPE_CHECKING", 
    "TimedActivatedComponent", 
    "Triggers", 
    "UIComponents", 
    "Vehicle", 
    "WeatherZoneUINotification", 
    "WeatherZoneUINotificationType", 
    "ZoneHint", 
    "ZoneMarker", 
    "_isAvatarReady", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "battleHintsModelsMgr", 
    "dependency", 
    "division", 
    "functools", 
    "g_playerEvents", 
    "getHints", 
    "isPlayerAvatar", 
    "logging", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.CompProp"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.CompProp"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.CompProp"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.zone_components.CompProp"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.CompProp.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.zone_components.CompProp"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.zone_components.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Controls and Input

### cgf_components.zone_components.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### cgf_components.zone_components.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.zone_components.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### cgf_components.zone_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### cgf_components.zone_components.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "MinimapChangerAccess", 
    "MinimapChangerActivated", 
    "MinimapChangerDeactivated", 
    "RandomEventUIAndTimerActivated", 
    "RandomEventUINotificationsAccess", 
    "RandomEventUINotificationsActivated", 
    "RandomEventUINotificationsDeactivated", 
    "RandomEventUINotificationsIterate", 
    "Reactions", 
    "VehicleAccess", 
    "WeatherUINotificationsAccess", 
    "WeatherUINotificationsActivated", 
    "WeatherUINotificationsDeactivated", 
    "WeatherUINotificationsIterate", 
    "ZoneHintsAccess", 
    "ZoneHintsActivated", 
    "ZoneHintsDeactivated", 
    "ZoneHintsIterate", 
    "ZoneMarkerAccess", 
    "ZoneMarkerActivated", 
    "ZoneMarkerAndTimerActivated", 
    "ZoneMarkerDeactivated", 
    "ZoneMarkerIterate", 
    "_MapZoneSystem__guiSessionProvider", 
    "_MapZoneSystem__onAvatarReady", 
    "_MapZoneSystem__onEnterRandomEventZone", 
    "_MapZoneSystem__onEnterWeatherZone", 
    "_MapZoneSystem__onEnterZone", 
    "_MapZoneSystem__onEnterZoneHint", 
    "_MapZoneSystem__onExitRandomEventZone", 
    "_MapZoneSystem__onExitWeatherZone", 
    "_MapZoneSystem__onExitZone", 
    "_MapZoneSystem__onExitZoneHint", 
    "_MapZoneSystem__onVehicleChanged", 
    "_MapZoneSystem__onVehicleLeaveWorld", 
    "_MapZoneSystem__subscribeTrigger", 
    "_MapZoneSystem__subscribeVehicleChanges", 
    "_MapZoneSystem__unsubscribeTrigger", 
    "_MapZoneSystem__unsubscribeVehicleChanges", 
    "commonUpdate", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, enterCallback, zoneAccessType, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterZoneHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, exitCallback, zoneAccessType, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitZoneHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__subscribeTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, zone, zoneAccessType, triggerAccess, enterCallback, exitCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__unsubscribeTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone, triggerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.MapZoneSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.MapZoneSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.MapZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.zone_components.RandomEventZoneUINotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "isActive", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.RandomEventZoneUINotification.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.RandomEventZoneUINotification"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.RandomEventZoneUINotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DANGER_ZONE", 
    "MAP_DEATH_ZONE", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "endTime", 
    "serverEnd", 
    "serverEndTime", 
    "serverStart", 
    "serverStartTime", 
    "startTime"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.serverEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.serverEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.serverStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.serverStartTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.TimedActivatedComponent.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.TimedActivatedComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Timers and Scheduling

### cgf_components.zone_components.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.zone_components.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.zone_components.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.zone_components.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

### cgf_components.zone_components.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.zone_components.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.zone_components.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.zone_components.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.zone_components.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### cgf_components.zone_components.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.zone_components.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### cgf_components.zone_components.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### cgf_components.zone_components.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Progression and Economy

### cgf_components.zone_components.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.zone_components.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.zone_components.WeatherZoneUINotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Social Features and Communication

### cgf_components.zone_components.WeatherZoneUINotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BLIZZARD_ZONE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "RAIN_ZONE", 
    "SANDSTORM_ZONE", 
    "SMOKE_ZONE", 
    "TORNADO_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Social Features and Communication

### cgf_components.zone_components.ZoneHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "hintUniqName", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.ZoneMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle", 
    "isActive", 
    "isVisibleOn3DScene", 
    "isVisibleOnMinimap", 
    "markerProgress", 
    "reduceDuration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Maps and Environment

### cgf_components.zone_components.ZoneMarker.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.ZoneMarker"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Maps and Environment

### cgf_components.zone_components.ZoneMarker.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.zone_components.ZoneMarker"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Maps and Environment

### cgf_components.zone_components.ZoneMarker.markerProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.zone_components.ZoneMarker"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Maps and Environment

### cgf_components.zone_components._isAvatarReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Maps and Environment

### cgf_components.zone_components.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.zone_components.getHints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.zone_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

## Relationships

- cgf_components.zone_components - **IMPORTS** -> Triggers (Runtime module namespace reference)
- cgf_components.zone_components.ZoneHint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components - **IMPORTS** -> functools (Runtime module namespace reference)
- cgf_components.zone_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.zone_components.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.zone_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.zone_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.zone_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.zone_components.ZoneMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components.ZoneMarker - **DECLARES_PROPERTY** -> cgf_components.zone_components.ZoneMarker.markerProgress (Runtime property descriptor)
- cgf_components.zone_components.ZoneMarker - **DECLARES_PROPERTY** -> cgf_components.zone_components.ZoneMarker.duration (Runtime property descriptor)
- cgf_components.zone_components.ZoneMarker - **DECLARES_METHOD** -> cgf_components.zone_components.ZoneMarker.isActive (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.zone_components.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.zone_components.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.show (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_health (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.reload (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.label (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.addModel (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.delModel (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isScout (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.events (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_PROPERTY** -> cgf_components.zone_components.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.zone_components.Vehicle - **DECLARES_METHOD** -> cgf_components.zone_components.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.zone_components - **IMPORTS** -> hints.battle.manager (Runtime module namespace reference)
- cgf_components.zone_components - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- cgf_components.zone_components.RandomEventZoneUINotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components.RandomEventZoneUINotification - **DECLARES_METHOD** -> cgf_components.zone_components.RandomEventZoneUINotification.isActive (Runtime class dictionary)
- cgf_components.zone_components - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.zone_components.CompProp - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components.CompProp - **DECLARES_PROPERTY** -> cgf_components.zone_components.CompProp.index (Runtime property descriptor)
- cgf_components.zone_components.CompProp - **DECLARES_PROPERTY** -> cgf_components.zone_components.CompProp.name (Runtime property descriptor)
- cgf_components.zone_components.CompProp - **DECLARES_METHOD** -> cgf_components.zone_components.CompProp.applyIndex (Runtime class dictionary)
- cgf_components.zone_components.CompProp - **DECLARES_PROPERTY** -> cgf_components.zone_components.CompProp.ownerName (Runtime property descriptor)
- cgf_components.zone_components.CompProp - **DECLARES_PROPERTY** -> cgf_components.zone_components.CompProp.metadata (Runtime property descriptor)
- cgf_components.zone_components.WeatherZoneUINotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components.TimedActivatedComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.serverEnd (Runtime property descriptor)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.serverEndTime (Runtime property descriptor)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.startTime (Runtime property descriptor)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.serverStart (Runtime property descriptor)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.endTime (Runtime property descriptor)
- cgf_components.zone_components.TimedActivatedComponent - **DECLARES_PROPERTY** -> cgf_components.zone_components.TimedActivatedComponent.serverStartTime (Runtime property descriptor)
- cgf_components.zone_components.MapZoneSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem.commonUpdate (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem.periodUpdate (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__unsubscribeTrigger (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitRandomEventZone (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitZone (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterZone (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitZoneHint (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterWeatherZone (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onEnterZoneHint (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onVehicleChanged (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__subscribeTrigger (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.zone_components.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.zone_components.MapZoneSystem._MapZoneSystem__onExitWeatherZone (Runtime class dictionary)
- cgf_components.zone_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.zone_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.zone_components.WeatherZoneUINotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components - **IMPORTS** -> UIComponents (Runtime module namespace reference)
- cgf_components.zone_components - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- cgf_components.zone_components.RandomEventZoneUINotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.zone_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)