# gui.veh_mechanics.battle.updaters.current_shell_damage_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.current_shell_damage_updater
- **Objects:** 46
- **Updated:** 2026-12-02 11:17:41

## Objects

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/current_shell_damage_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CurrentShellDamageUpdater", 
    "IBattleSessionProvider", 
    "ViewUpdater", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CurrentShellDamageUpdater__getCurrentShellDamage", 
    "_CurrentShellDamageUpdater__onCurrentShellDamageChanged", 
    "_CurrentShellDamageUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider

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

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Visual Effects, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater"
}

**Additional Topics:** Damage and Destruction, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

## Relationships

- gui.veh_mechanics.battle.updaters.current_shell_damage_updater - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.start (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)