# LSAccountEquipmentController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/LSAccountEquipmentController
- **Objects:** 70
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSAccountEquipmentController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSAccountEquipmentController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IConnectionManager", 
    "IItemsCache", 
    "IS_DEVELOPMENT", 
    "LSAccountEquipmentController", 
    "LSInventorySessionCache", 
    "_ExpendableEquipment", 
    "_ExtConsumables", 
    "_ExtExpendableEquipment", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "devSetAutoMaintenanceEnabled", 
    "devSetLayout", 
    "functools", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getDiffID", 
    "getLSConsumables", 
    "last_stand_constants", 
    "logging", 
    "ls_account_commands", 
    "synchronizeDicts", 
    "vehicles", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Networking and Protocols, Graphics and Rendering

### LSAccountEquipmentController.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

**Additional Topics:** Entities and Components, Networking and Protocols

### LSAccountEquipmentController.IItemsCache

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

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components, Vehicles

### LSAccountEquipmentController.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components

### LSAccountEquipmentController.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY_LAYOUT", 
    "_LSAccountEquipmentController__devGetEqCompDescr", 
    "_createExtendedConsumables", 
    "devSetAutoMaintenanceEnabled", 
    "devSetLayout", 
    "getExtConsumables", 
    "getVehicleInventory", 
    "getVehicleLayout", 
    "getVehicleSettings", 
    "inventory", 
    "isVehicleAutoEquipEnabled", 
    "itemsCache", 
    "setAutoMaintenanceEnabled", 
    "updateSelectedEquipment"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController._LSAccountEquipmentController__devGetEqCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController._createExtendedConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

### LSAccountEquipmentController.LSAccountEquipmentController.devSetAutoMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController.devSetLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController.getExtConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components, Vehicles

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components, Vehicles

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Vehicles, XML and Game Configuration

### LSAccountEquipmentController.LSAccountEquipmentController.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController.isVehicleAutoEquipEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components, Vehicles

### LSAccountEquipmentController.LSAccountEquipmentController.setAutoMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSAccountEquipmentController.updateSelectedEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DATA_KEY", 
    "_LSInventorySessionCache__delCachedEquipment", 
    "_LSInventorySessionCache__deleteInstance", 
    "_onClientSynchronize", 
    "extendedInventoryCache", 
    "getCachedEquipment", 
    "init", 
    "inventory", 
    "vehInventoryInvalidator", 
    "vehObjsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__delCachedEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, objID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__deleteInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache._onClientSynchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Client-Server Communication

### LSAccountEquipmentController.LSInventorySessionCache.getCachedEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, obj, initializer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache.inventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.LSInventorySessionCache.vehInventoryInvalidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._ExpendableEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExpendableEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._ExpendableEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController._ExpendableEquipment"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._ExpendableEquipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController._ExpendableEquipment"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._ExtConsumables

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "installed", 
    "isAutoEquip", 
    "layout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSAccountEquipmentController._ExtExpendableEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createItem"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
  ]
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._ExtExpendableEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountEquipmentController._ExtExpendableEquipment"
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController._logger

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

**Additional Topics:** Entities and Components, Logging and Diagnostics

### LSAccountEquipmentController.devSetAutoMaintenanceEnabled

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.devSetLayout

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### LSAccountEquipmentController.g_playerEvents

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

**Additional Topics:** Entities and Components, Events and Handlers

### LSAccountEquipmentController.getDiffID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemdID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### LSAccountEquipmentController.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### LSAccountEquipmentController.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components

### LSAccountEquipmentController.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- LSAccountEquipmentController - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- LSAccountEquipmentController.LSInventorySessionCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache._onClientSynchronize (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache.vehInventoryInvalidator (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__deleteInstance (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache.init (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__delCachedEquipment (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache.inventory (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache - **DECLARES_METHOD** -> LSAccountEquipmentController.LSInventorySessionCache.getCachedEquipment (Runtime class dictionary)
- LSAccountEquipmentController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- LSAccountEquipmentController._ExtExpendableEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._ExpendableEquipment (Runtime class __bases__)
- LSAccountEquipmentController._ExtExpendableEquipment - **DECLARES_METHOD** -> LSAccountEquipmentController._ExtExpendableEquipment._createItem (Runtime class dictionary)
- LSAccountEquipmentController - **IMPORTS** -> functools (Runtime module namespace reference)
- LSAccountEquipmentController._ExtConsumables - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- LSAccountEquipmentController.IItemsCache - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IItemsCache.waitForSync (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IItemsCache.items (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache - **DECLARES_METHOD** -> LSAccountEquipmentController.IItemsCache.update (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache - **DECLARES_METHOD** -> LSAccountEquipmentController.IItemsCache.fini (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache - **DECLARES_METHOD** -> LSAccountEquipmentController.IItemsCache.init (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache - **DECLARES_METHOD** -> LSAccountEquipmentController.IItemsCache.onDisconnected (Runtime class dictionary)
- LSAccountEquipmentController._ExpendableEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- LSAccountEquipmentController._ExpendableEquipment - **DECLARES_METHOD** -> LSAccountEquipmentController._ExpendableEquipment._createItem (Runtime class dictionary)
- LSAccountEquipmentController._ExpendableEquipment - **DECLARES_METHOD** -> LSAccountEquipmentController._ExpendableEquipment._getItemData (Runtime class dictionary)
- LSAccountEquipmentController - **IMPORTS** -> last_stand_common.last_stand_constants (Runtime module namespace reference)
- LSAccountEquipmentController.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.initiateConnection (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.isConnected (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.serverUserName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.setLastLogin (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.connectionMethod (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.isDisconnected (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.areaID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.loginName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.disconnect (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.url (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.lastLoginName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.availableHosts (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.databaseID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountEquipmentController.IConnectionManager.peripheryID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager - **DECLARES_METHOD** -> LSAccountEquipmentController.IConnectionManager.isStandalone (Runtime class dictionary)
- LSAccountEquipmentController - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- LSAccountEquipmentController - **IMPORTS** -> weakref (Runtime module namespace reference)
- LSAccountEquipmentController - **IMPORTS** -> last_stand_common.ls_account_commands (Runtime module namespace reference)
- LSAccountEquipmentController - **IMPORTS** -> logging (Runtime module namespace reference)
- LSAccountEquipmentController.LSAccountEquipmentController - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.setAutoMaintenanceEnabled (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.devSetLayout (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.getExtConsumables (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.getVehicleLayout (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController._createExtendedConsumables (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController._LSAccountEquipmentController__devGetEqCompDescr (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.getVehicleSettings (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.getVehicleInventory (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.devSetAutoMaintenanceEnabled (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_PROPERTY** -> LSAccountEquipmentController.LSAccountEquipmentController.inventory (Runtime property descriptor)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.updateSelectedEquipment (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController - **DECLARES_METHOD** -> LSAccountEquipmentController.LSAccountEquipmentController.isVehicleAutoEquipEnabled (Runtime class dictionary)
- LSAccountEquipmentController.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- LSAccountEquipmentController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSAccountEquipmentController - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSAccountEquipmentController - **IMPORTS** -> BigWorld (Runtime module namespace reference)