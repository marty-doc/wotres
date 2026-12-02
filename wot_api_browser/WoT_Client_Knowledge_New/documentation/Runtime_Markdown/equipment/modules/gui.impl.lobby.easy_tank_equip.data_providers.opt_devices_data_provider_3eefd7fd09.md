# gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider
- **Objects:** 187
- **Updated:** 2026-12-02 11:11:58

## Objects

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseDataProvider", 
    "BaseOptDeviceLoadoutModel", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IEasyTankEquipController", 
    "IItemsCache", 
    "ITEM_PRICE_ZERO", 
    "IWotPlusController", 
    "OptDevicesDataProvider", 
    "OptDevicesDemountInfo", 
    "OptDevicesPresetSlotInfo", 
    "OptDevicesPresetType", 
    "OptDevicesPriorities", 
    "OptionalDevicesPresetInfo", 
    "OrderedDict", 
    "PresetDisableReason", 
    "PresetInfo", 
    "ProposalDisableReason", 
    "REQ_CRITERIA", 
    "SlotInfo", 
    "TYPE_CHECKING", 
    "_logger", 
    "dependency", 
    "first", 
    "getDemountKitForOptDevice", 
    "isDemountKitApplicableTo", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_getCurrentPresetInfo", 
    "_getPresetDataForApplying", 
    "applyNewPresetOnVehicle", 
    "finalize", 
    "getBalanceRemains", 
    "getCardLogStatus", 
    "getCurrentPresetItemsIds", 
    "getPresetDataForApplying", 
    "getPresetPrice", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "isCurrentPresetDisabled", 
    "isCurrentPresetDisabledForApplying", 
    "isProposalDisabled", 
    "isProposalSelected", 
    "presets", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "selectProposal", 
    "selectStatusChanged", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "switchPreset", 
    "updateBalance", 
    "updatePresets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getCurrentPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getBalanceRemains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCardLogStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.presets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.switchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel.getDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_OptDevicesDataProvider__easyTankEquipController", 
    "_OptDevicesDataProvider__getAdvancedOptDevices", 
    "_OptDevicesDataProvider__getDemountNotPossiblePresetInfo", 
    "_OptDevicesDataProvider__getInstalledPresetInfo", 
    "_OptDevicesDataProvider__getOptDeviceIndex", 
    "_OptDevicesDataProvider__getOptDevices", 
    "_OptDevicesDataProvider__getOptDevicesForDemount", 
    "_OptDevicesDataProvider__getOptDevicesPresetInfo", 
    "_OptDevicesDataProvider__getOptDevicesPresetItems", 
    "_OptDevicesDataProvider__getPresetsInfo", 
    "_OptDevicesDataProvider__getSlotInfo", 
    "_OptDevicesDataProvider__getStandardOptDevices", 
    "_OptDevicesDataProvider__installOptDevices", 
    "_OptDevicesDataProvider__isAdvancedPresetNeeded", 
    "_OptDevicesDataProvider__isOptDevicesPresetInstalled", 
    "_OptDevicesDataProvider__isStandardPresetNeeded", 
    "_OptDevicesDataProvider__itemsCache", 
    "_OptDevicesDataProvider__setOptDevicesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesTags, standardOptDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetType, presetItems, demountItemsPrice, demountKits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, devices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OptDevicesDemountInfo__itemsCache", 
    "_OptDevicesDemountInfo__wotPlusController", 
    "getDemountPrice", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.getDemountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetSlotInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ADVANCED", 
    "STANDARD", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "DELUXE_LEVEL_1", 
    "DELUXE_LEVEL_2", 
    "MODERNIZED_LEVEL_1", 
    "MODERNIZED_LEVEL_2", 
    "MODERNIZED_LEVEL_3", 
    "REGULAR", 
    "TROPHY_NOT_UPGRADED", 
    "TROPHY_UPGRADED", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptionalDevicesPresetInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEMOUNT_NOT_POSSIBLE", 
    "NONE", 
    "NOT_ENOUGH_BUNKS", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BUILT_IN_STYLE", 
    "NONE", 
    "NOT_FORMED", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.SlotInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider._logger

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.getDemountKitForOptDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.isDemountKitApplicableTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.config (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptionalDevicesPresetInfo - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.getDemountPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.SlotInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetSlotInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)