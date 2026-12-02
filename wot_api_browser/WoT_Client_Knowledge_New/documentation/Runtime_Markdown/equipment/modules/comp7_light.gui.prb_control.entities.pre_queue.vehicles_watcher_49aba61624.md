# comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher
- **Objects:** 86
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7_LIGHT", 
    "Comp7LightVehiclesWatcher", 
    "Configs", 
    "IComp7LightController", 
    "IItemsCache", 
    "ILobbyContext", 
    "LimitedLevelVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "server_settings", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7LightVehiclesWatcher__comp7LightController", 
    "_Comp7LightVehiclesWatcher__itemsCache", 
    "_Comp7LightVehiclesWatcher__lobbyContext", 
    "_Comp7LightVehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Store and Purchases

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.from_iterable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.next (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher.start (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs._member_type_ (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7LightController.getRoleEquipment (Runtime class dictionary)