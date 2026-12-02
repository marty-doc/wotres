# cgf_components.target_designator_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.target_designator_manager
- **Objects:** 59
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.target_designator_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/target_designator_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DIRECT_DETECTION_TYPE", 
    "IBattleSessionProvider", 
    "IS_EDITOR", 
    "LocationMarkerSubType", 
    "SoundGroups", 
    "TargetDesignatorSoundSystem", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.DIRECT_DETECTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider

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

### cgf_components.target_designator_manager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.target_designator_manager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### cgf_components.target_designator_manager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### cgf_components.target_designator_manager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### cgf_components.target_designator_manager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### cgf_components.target_designator_manager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.target_designator_manager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.target_designator_manager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.LocationMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.target_designator_manager.LocationMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.LocationMarkerSubType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Reactions", 
    "_SOUND3D_SPOTTED_VEHICLE_HIT", 
    "_SOUND3D_UNSPOTTED_VEHICLE_HIT", 
    "_SOUND_SPOTTED_VEHICLE_HIT_PC", 
    "_SOUND_UNSPOTTED_VEHICLE_HIT_PC", 
    "_STATE_VEHICLE_HIT_PC_GROUP", 
    "_STATE_VEHICLE_HIT_PC_GROUP_OFF", 
    "_STATE_VEHICLE_HIT_PC_GROUP_ON", 
    "_TargetDesignatorSoundSystem__isEnemyVehicle", 
    "_TargetDesignatorSoundSystem__onSpottingIndicatorAction", 
    "_TargetDesignatorSoundSystem__onStaticMarkerAdded", 
    "_TargetDesignatorSoundSystem__onVehicleFeedbackReceived", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdate", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdating", 
    "_TargetDesignatorSoundSystem__play3DSound", 
    "_TargetDesignatorSoundSystem__playGlobalSound", 
    "_TargetDesignatorSoundSystem__sessionProvider", 
    "_TargetDesignatorSoundSystem__setGlobalState", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detectionType, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Detection and Visibility, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, position, locationMarkerSubtype, *___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stateGroup, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- cgf_components.target_designator_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.target_designator_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- cgf_components.target_designator_manager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.target_designator_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.target_designator_manager.LocationMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- cgf_components.target_designator_manager.LocationMarkerSubType - **DECLARES_METHOD** -> cgf_components.target_designator_manager.LocationMarkerSubType._member_type_ (Runtime class dictionary)
- cgf_components.target_designator_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.target_designator_manager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)