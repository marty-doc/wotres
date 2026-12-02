# gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider
- **Objects:** 141
- **Updated:** 2026-12-02 11:11:57

## Objects

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseDataProvider", 
    "CrewDataProvider", 
    "CrewPresetInfo", 
    "CrewPresetType", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "PresetDisableReason", 
    "PresetInfo", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "TYPE_CHECKING", 
    "VEHICLE_TAGS", 
    "checkForTags", 
    "dependency", 
    "nations", 
    "sortCrew"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getCurrentPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getBalanceRemains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCardLogStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.presets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.switchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "EXPERIENCED_PRESET_NUMBER", 
    "NEW_CREW_PRESET_NUMBER", 
    "NEW_TANKMAN_INV_ID", 
    "PRESET_INDEXES", 
    "_CrewDataProvider__getExperiencedTankmen", 
    "_CrewDataProvider__getFilterByTankmanRoleCriteria", 
    "_CrewDataProvider__getFreeBerthsCount", 
    "_CrewDataProvider__getInitialFilterCriteria", 
    "_CrewDataProvider__getInventoryTankmen", 
    "_CrewDataProvider__getPresetInfo", 
    "_CrewDataProvider__getSortedTankmen", 
    "_CrewDataProvider__getSortedTankmenByRoles", 
    "_CrewDataProvider__getSortedTankmenForTTC", 
    "_CrewDataProvider__getTankmanCandidateForRole", 
    "_CrewDataProvider__hasNotSuitableTankmen", 
    "_CrewDataProvider__isEnoughBunksForPreset", 
    "_CrewDataProvider__isExperiencedPresetNeeded", 
    "_CrewDataProvider__isExperiencedTankmenPresetInstalled", 
    "_CrewDataProvider__itemsCache", 
    "_CrewDataProvider__itemsFactory", 
    "_CrewDataProvider__setTankmenForApplying", 
    "_CrewDataProvider__setTankmenPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getExperiencedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFreeBerthsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, installed, presetType, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetInfo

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EXPERIENCED", 
    "NEW_CREW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface, Turrets and Guns

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetInfo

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.sortCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItems, crewRoles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetInfo - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getExperiencedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFreeBerthsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInventoryTankmen (Runtime class dictionary)