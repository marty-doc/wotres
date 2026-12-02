# post_progression_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/post_progression_common
- **Objects:** 86
- **Updated:** 2026-12-02 11:22:29

## Objects

### post_progression_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/post_progression_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ALLOWED_ACTIONS_CATEGORIES", 
    "ALLOWED_CURRENCIES_FOR_BUY_MODIFICATION_STEP", 
    "ALLOWED_CURRENCIES_FOR_CUSTOM_ROLE_SLOT_CHANGE", 
    "ALLOWED_CURRENCIES_FOR_TREE_STEP", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Callable", 
    "DEFAULT_LAYOUT_CAPACITY", 
    "Dict", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "FEATURES_NAMES", 
    "FEATURE_BY_GROUP_ID", 
    "GROUP_ID_BY_FEATURE", 
    "GROUP_ID_BY_LAYOUT", 
    "ID_THRESHOLD", 
    "List", 
    "MAX_LAYOUTS_NUMBER_ON_VEHICLE", 
    "Optional", 
    "PAIR_TYPES", 
    "POST_PROGRESSION_ALL_PRICES", 
    "POST_PROGRESSION_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_DISABLED_SWITCHES_IDX", 
    "POST_PROGRESSION_FEATURES_IDX", 
    "POST_PROGRESSION_PAIRS_IDX", 
    "POST_PROGRESSION_UNLOCKS_IDX", 
    "POST_PROGRESSION_UNLOCK_AND_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_MODIFICATIONS_PRICES", 
    "ROLESLOT_FEATURE", 
    "SERVER_SETTINGS_KEY", 
    "SETUPS_FEATURES", 
    "SWITCH_LAYOUT_CAPACITY", 
    "Set", 
    "TANK_SETUP_GROUPS", 
    "TYPE_CHECKING", 
    "TankSetupGroupsId", 
    "TankSetupLayouts", 
    "TankSetups", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "VehicleState", 
    "VehiclesPostProgression", 
    "absolute_import", 
    "chain", 
    "combinePackedCDs", 
    "copy", 
    "extractSelectedSetup", 
    "getLayoutCapacity", 
    "getSelectedVehicleAmmo", 
    "getSetupInAmmoFormatForEquipment", 
    "makeActionCompDescr", 
    "makeDefaultSetupsInVehicle", 
    "makeDefaultSetupsIndexes", 
    "packPostProgression", 
    "packVehSetupsIndexes", 
    "parseActionCompDescr", 
    "unpackActionCDs", 
    "unpackActiveModifications", 
    "unpackVehSetupsIndexes", 
    "viewitems"
  ]
}

**Additional Topics:** Progression and Economy

### post_progression_common.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### post_progression_common.CUSTOM_ROLE_SLOT_CHANGE_PRICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotChangeCost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### post_progression_common.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Python API and Object Model

### post_progression_common.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.Callable"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Python API and Object Model

### post_progression_common.DEFAULT_LAYOUT_CAPACITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Progression and Economy

### post_progression_common.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.Dict"
}

**Additional Topics:** Progression and Economy

### post_progression_common.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### post_progression_common.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### post_progression_common.ID_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16384

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.List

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

**Additional Topics:** Progression and Economy

### post_progression_common.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.List"
}

**Additional Topics:** Progression and Economy

### post_progression_common.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.PAIR_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FIRST", 
    "NOT_SET", 
    "SECOND"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### post_progression_common.POST_PROGRESSION_DISABLED_SWITCHES_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.POST_PROGRESSION_FEATURES_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.POST_PROGRESSION_PAIRS_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.POST_PROGRESSION_UNLOCKS_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.ROLESLOT_FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

roleSlot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### post_progression_common.SERVER_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle_post_progression_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### post_progression_common.SWITCH_LAYOUT_CAPACITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### post_progression_common.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Progression and Economy

### post_progression_common.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.Set"
}

**Additional Topics:** Progression and Economy

### post_progression_common.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Progression and Economy

### post_progression_common.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.TankSetupLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.TankSetups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VEH_SKILL_TREE_ID_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Progression and Economy

### post_progression_common.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Battle Logic, Progression and Economy, Vehicles

### post_progression_common.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ROOT_KEY", 
    "_VehiclesPostProgression__data", 
    "_VehiclesPostProgression__dataW", 
    "_storage", 
    "_storageW", 
    "clean", 
    "getDefaultStorage", 
    "getVehicleFeaturesList", 
    "getVehicleState", 
    "removeVehicleState", 
    "setVehicleState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression._storage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression._storageW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.clean

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.getDefaultStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.getVehicleFeaturesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.getVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.removeVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.VehiclesPostProgression.setVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD, vehicleState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.chain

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

**Additional Topics:** Progression and Economy

### post_progression_common.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.chain"
}

**Additional Topics:** Progression and Economy

### post_progression_common.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "post_progression_common.chain"
}

**Additional Topics:** Progression and Economy

### post_progression_common.combinePackedCDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.extractSelectedSetup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setups, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.getLayoutCapacity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invData, layout, vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.getSelectedVehicleAmmo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.getSetupInAmmoFormatForEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.makeActionCompDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.makeDefaultSetupsInVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### post_progression_common.makeDefaultSetupsIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.packPostProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unlocks, pairs, tree)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.packVehSetupsIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehSetupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.parseActionCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.unpackActionCDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionCDs, vppCache, treeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.unpackActiveModifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionCDs, vppCache, treeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.unpackVehSetupsIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehSetupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### post_progression_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- post_progression_common.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_PROPERTY** -> post_progression_common.VehicleState.features (Runtime property descriptor)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.addFeature (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.getDefaultState (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.isResearchedTree (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.removePair (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.addDisabledSwitch (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.isSwitchDisabled (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.toActionCDs (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.removeUnlock (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.isEmpty (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.hasFeature (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.setPair (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.isUnlocked (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.toRawData (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.addUnlock (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_PROPERTY** -> post_progression_common.VehicleState.unlocks (Runtime property descriptor)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.getPair (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_PROPERTY** -> post_progression_common.VehicleState.disabledSwitches (Runtime property descriptor)
- post_progression_common.VehicleState - **DECLARES_PROPERTY** -> post_progression_common.VehicleState.pairs (Runtime property descriptor)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.removeFeature (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState.clean (Runtime class dictionary)
- post_progression_common.VehicleState - **DECLARES_METHOD** -> post_progression_common.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- post_progression_common.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.chain - **DECLARES_METHOD** -> post_progression_common.chain.from_iterable (Runtime class dictionary)
- post_progression_common.chain - **DECLARES_METHOD** -> post_progression_common.chain.next (Runtime class dictionary)
- post_progression_common.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- post_progression_common.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- post_progression_common.Dict - **DECLARES_METHOD** -> post_progression_common.Dict._gorg (Runtime class dictionary)
- post_progression_common.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- post_progression_common.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.Callable - **DECLARES_METHOD** -> post_progression_common.Callable._gorg (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.setVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.removeVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.getVehicleFeaturesList (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **DECLARES_PROPERTY** -> post_progression_common.VehiclesPostProgression._storageW (Runtime property descriptor)
- post_progression_common.VehiclesPostProgression - **DECLARES_PROPERTY** -> post_progression_common.VehiclesPostProgression._storage (Runtime property descriptor)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.clean (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.getVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression - **DECLARES_METHOD** -> post_progression_common.VehiclesPostProgression.getDefaultStorage (Runtime class dictionary)
- post_progression_common.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- post_progression_common.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- post_progression_common.List - **DECLARES_METHOD** -> post_progression_common.List._gorg (Runtime class dictionary)
- post_progression_common.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.TankSetupLayouts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- post_progression_common.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- post_progression_common.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- post_progression_common.Set - **DECLARES_METHOD** -> post_progression_common.Set._gorg (Runtime class dictionary)
- post_progression_common.TankSetups - **INHERITS** -> __builtin__.object (Runtime class __bases__)