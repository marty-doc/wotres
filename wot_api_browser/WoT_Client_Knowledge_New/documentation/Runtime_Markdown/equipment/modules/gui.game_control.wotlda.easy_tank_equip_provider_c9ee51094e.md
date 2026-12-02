# gui.game_control.wotlda.easy_tank_equip_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wotlda.easy_tank_equip_provider
- **Objects:** 35
- **Updated:** 2026-12-02 11:05:39

## Objects

### gui.game_control.wotlda.easy_tank_equip_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseOptDeviceLoadoutModel", 
    "EasyTankEquipCache", 
    "LAST_UPDATE_TIMESTAMP", 
    "Optional", 
    "SupportedWotldaLoadoutType", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_EasyTankEquipProvider", 
    "_logger", 
    "absolute_import", 
    "baseOptDeviceLoadoutSchema", 
    "logging", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDeviceTierArchetype", 
    "equipmentArchetype1", 
    "equipmentArchetype2", 
    "equipmentArchetype3", 
    "getDevices", 
    "linkedVehicleID", 
    "usagePercentage"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel.getDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.LAST_UPDATE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

updated_at

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_REQUEST_RETRIES", 
    "_getLoadouts", 
    "_requestLoadouts", 
    "_webController", 
    "destroy", 
    "getEasyTankEquipLoadouts", 
    "getSubscriptionLoadouts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._getLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._requestLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Missions and Objectives

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getEasyTankEquipLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getSubscriptionLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getLoadoutsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.hasRequestFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isNotModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isServiceUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.setException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Logging and Diagnostics, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getLoadoutByVehicleID", 
    "start", 
    "stop", 
    "updateCacheData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider"
}

**Additional Topics:** Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.updateCacheData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.baseOptDeviceLoadoutSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.game_control.wotlda.easy_tank_equip_provider.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.game_control.wotlda.easy_tank_equip_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.destroy (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.start (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.updateCacheData (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.clear (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.stop (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider - **EXPOSES_RUNTIME_INSTANCE** -> gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema (Instance found in module global namespace)