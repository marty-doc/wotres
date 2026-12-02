# vehicles.parts.guns.twin_shoot.custom_integrations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.twin_shoot.custom_integrations
- **Objects:** 60
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.twin_shoot.custom_integrations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/twin_shoot/custom_integrations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GunShootingCustomIntegrations", 
    "IBattleSessionProvider", 
    "ITwinShootingListenerLogic", 
    "TwinShootCustomIntegrations", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TwinShootCustomIntegrations__processAvatarActiveGunsUpdate", 
    "_processAvatarSingleDiscreteShot", 
    "detailedGunState", 
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "onAppearanceReady"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.detailedGunState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations._logger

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.ifObservedVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.custom_integrations.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.parts.guns.twin_shoot.custom_integrations - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.custom_integrations - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.parts.guns.twin_shoot.custom_integrations - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.detailedGunState (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)