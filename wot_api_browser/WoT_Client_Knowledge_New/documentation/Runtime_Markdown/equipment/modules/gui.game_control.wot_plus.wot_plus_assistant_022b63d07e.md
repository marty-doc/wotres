# gui.game_control.wot_plus.wot_plus_assistant

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wot_plus.wot_plus_assistant
- **Objects:** 63
- **Updated:** 2026-12-02 11:05:37

## Objects

### gui.game_control.wot_plus.wot_plus_assistant

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/wot_plus_assistant.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "CrewAssistantCtrl", 
    "LAST_UPDATE_TIMESTAMP", 
    "OptionalDevicesAssistantCtrl", 
    "SupportedWotldaLoadoutType", 
    "WotPlusAssistant", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerAllowedPrebattleType", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CREW_ASSIST_DATA_CHANGED", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_formEmptyResponse", 
    "_onConfigModelUpdated", 
    "_platoonCtrl", 
    "_wotPlusCtrl", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillLoadouts", 
    "getOrderSets", 
    "hasOrderSets", 
    "heatCache", 
    "isEnabled", 
    "refresh", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "validateOrderSets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._formEmptyResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.deleteClientCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.fillLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.getOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.hasOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.remoteClientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.validateOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

**Additional Topics:** Crew and Skills, User Interface, Security and Validation

### gui.game_control.wot_plus.wot_plus_assistant.LAST_UPDATE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

updated_at

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "OPT_DEVICE_ASSIST_DATA_CHANGED", 
    "_OptionalDevicesAssistantCtrl__isDataRetrievingAllowed", 
    "_OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged", 
    "_PREBATTLE_TYPES_TO_LOADOUT_TYPE", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_platoonCtrl", 
    "_sortOptDevicesPresets", 
    "_wotPlusCtrl", 
    "addSupportedBattleType", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillRemotePresets", 
    "getMostPopularLoadout", 
    "getPopularOptDevicesPresets", 
    "heatCache", 
    "prbEntity", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "stop", 
    "vehicleHasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, common, legendary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleType, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.fillRemotePresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

**Additional Topics:** Client-Server Communication

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_LOADOUT_TYPES_TO_REQUEST", 
    "_fetchLoadouts", 
    "addLoadoutType", 
    "clear", 
    "clearWithCacheDelete", 
    "crewAssistant", 
    "destroy", 
    "heatCache", 
    "optDeviceAssistant", 
    "start", 
    "subscriptionValidated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant._fetchLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.addLoadoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clearWithCacheDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.crewAssistant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.optDeviceAssistant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.subscriptionValidated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

**Additional Topics:** User Interface, Security and Validation

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._getLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._requestLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getEasyTankEquipLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getSubscriptionLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getLoadoutsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.hasRequestFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isNotModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isServiceUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.setException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Logging and Diagnostics

### gui.game_control.wot_plus.wot_plus_assistant._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.wot_plus.wot_plus_assistant.registerAllowedPrebattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, loadoutType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.optDeviceAssistant (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clearWithCacheDelete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.addLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clear (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.crewAssistant (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant._fetchLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.subscriptionValidated (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_assistant.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.fillLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.hasOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.isEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._formEmptyResponse (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.refresh (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.getOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.validateOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isNotModified (Runtime class dictionary)