# gui.impl.lobby.tank_setup.optional_devices_assistant.hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.optional_devices_assistant.hangar
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:34

## Objects

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "BaseSubModelView", 
    "EVENT_BUS_SCOPE", 
    "GenericOptionalDevice", 
    "IComp7Controller", 
    "IItemsCache", 
    "IWotPlusController", 
    "ODAItem", 
    "OdaUItype", 
    "OptDeviceAssistPresetUI", 
    "OptDeviceAssistType", 
    "OptionalDevicesAssistant", 
    "OptionalDevicesAssistantCtrl", 
    "OptionalDevicesAssistantItemType", 
    "OptionalDevicesAssistantModeTypeEnum", 
    "OptionalDevicesAssistantStateEnum", 
    "OptionalDevicesAssistantView", 
    "PresetType", 
    "QUEUE_TYPE", 
    "Vehicle", 
    "_GENERIC_INT_TYPE_TO_UI_ENUM", 
    "args2params", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventBus", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getPopularity", 
    "setItems", 
    "setPopularity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getPopularity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setPopularity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getIsDataOutdated", 
    "getModeType", 
    "getOptionalDevicesAssistantItems", 
    "getOptionalDevicesAssistantItemsType", 
    "getOptionalDevicesResultType", 
    "getPresetTypeType", 
    "getSourceVehicleCompDescr", 
    "presetType", 
    "setIsDataOutdated", 
    "setModeType", 
    "setOptionalDevicesAssistantItems", 
    "setOptionalDevicesResultType", 
    "setSourceVehicleCompDescr"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getIsDataOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesResultType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getPresetTypeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getSourceVehicleCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.presetType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setIsDataOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesAssistantItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesResultType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setSourceVehicleCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl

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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, common, legendary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleType, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.fillRemotePresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

**Additional Topics:** Client-Server Communication

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7", 
    "RANDOM", 
    "UNKNOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, resultType, resultVehicle, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showHiddenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "COMMON", 
    "LEGENDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Clans and Team Play, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Statistics and Analytics, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Statistics and Analytics, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Ballistics and Shells, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicles, Vehicle Customization, User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Clans and Team Play, User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Animation, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Ballistics and Shells, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.g_currentVehicle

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

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setSourceVehicleCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getPresetTypeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setModeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getIsDataOutdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getSourceVehicleCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setIsDataOutdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.presetType (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesAssistantItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getModeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setPopularity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getPopularity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistant - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.subModes (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.rating (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.bans (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.progression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isModePrbActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.leaderboard (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isOffline (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getViewData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isFrozen (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.banDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.activityPoints (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.battleModifiers (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRanksConfig (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBanned (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantItemType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantItemType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantItemType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)