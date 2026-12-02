# gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider
- **Objects:** 135
- **Updated:** 2026-12-02 11:11:57

## Objects

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BaseDataProvider", 
    "ConsumableTagsInfo", 
    "ConsumablesDataProvider", 
    "ConsumablesPresetInfo", 
    "ConsumablesPresetSlotInfo", 
    "ConsumablesPresetType", 
    "EasyTankEquip", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICE_ZERO", 
    "List", 
    "NamedTuple", 
    "OrderedDict", 
    "PresetInfo", 
    "REQ_CRITERIA", 
    "SlotInfo", 
    "TYPE_CHECKING", 
    "_logger", 
    "dependency", 
    "first", 
    "getEasyTankEquipSetting", 
    "logging", 
    "setEasyTankEquipSetting"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getCurrentPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getBalanceRemains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCardLogStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.presets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.switchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ConsumableTagsInfo(includedTags, excludedTags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "excludedTags", 
    "includedTags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ConsumableTagsInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ConsumableTagsInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.excludedTags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.includedTags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "DEFAULT_CONFIG", 
    "PRESETS_ORDER", 
    "REPLACE_CONSUMABLES_MAP", 
    "_ConsumablesDataProvider__addBuiltInConsumables", 
    "_ConsumablesDataProvider__cutPresetItems", 
    "_ConsumablesDataProvider__getConsumable", 
    "_ConsumablesDataProvider__getConsumablesPresetInfo", 
    "_ConsumablesDataProvider__getConsumablesPresetItems", 
    "_ConsumablesDataProvider__getConsumablesPresetsConfig", 
    "_ConsumablesDataProvider__getPresetsInfo", 
    "_ConsumablesDataProvider__getSlotInfo", 
    "_ConsumablesDataProvider__isConsumablesPresetInstalled", 
    "_ConsumablesDataProvider__itemsCache", 
    "_ConsumablesDataProvider__removeDuplicatePresets", 
    "_ConsumablesDataProvider__replaceConsumables", 
    "_ConsumablesDataProvider__setConsumablesPresets", 
    "_ConsumablesDataProvider__sortPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetInfo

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetSlotInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ADVANCED", 
    "IMPROVED", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.EasyTankEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.GUI_ITEM_TYPE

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.PresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.SlotInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider._logger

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.getEasyTankEquipSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.setEasyTankEquipSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.PresetInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetSlotInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List._gorg (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.EasyTankEquip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.SlotInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._make (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.excludedTags (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._replace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.includedTags (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetInfo - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)