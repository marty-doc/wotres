# gui.veh_post_progression.models.progression

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.veh_post_progression.models.progression
- **Objects:** 119
- **Updated:** 2026-12-02 11:17:46

## Objects

### gui.veh_post_progression.models.progression

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/progression.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AvailabilityCheckResult", 
    "Enum", 
    "ExtendedMoney", 
    "FEATURE_BY_GROUP_ID", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "IVehiclePostProgressionController", 
    "LOCK_REASON", 
    "OrderedStepsIterator", 
    "PostProgressionAvailability", 
    "PostProgressionCompletion", 
    "PostProgressionItem", 
    "PostProgressionStepItem", 
    "ROLESLOT_FEATURE", 
    "UnorederdStepsIterator", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "VehicleState", 
    "_LOCK_TO_STATE", 
    "dependency", 
    "namedtuple", 
    "typing", 
    "unique", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.AvailabilityCheckResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.progression.AvailabilityCheckResult"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.veh_post_progression.models.progression.LOCK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.OrderedStepsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OrderedStepsIterator__fifo", 
    "_OrderedStepsIterator__visited", 
    "_getOrderedUnlocks", 
    "next"
  ], 
  "bases": [
    "gui.veh_post_progression.models.iterators.UnorederdStepsIterator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.OrderedStepsIterator._getOrderedUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.OrderedStepsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.OrderedStepsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.OrderedStepsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionAvailability"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionCompletion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PostProgressionItem__buildPostProgressionStep", 
    "_PostProgressionItem__itemsCache", 
    "_PostProgressionItem__postProgressionCtrl", 
    "_PostProgressionItem__state", 
    "_PostProgressionItem__stepsCache", 
    "_PostProgressionItem__tree", 
    "_PostProgressionItem__vehType", 
    "clone", 
    "getActiveModifications", 
    "getCompletion", 
    "getFirstPurchasableStep", 
    "getInstalledMultiIds", 
    "getRawTree", 
    "getState", 
    "getStep", 
    "getVehType", 
    "isActive", 
    "isAvailable", 
    "isDefined", 
    "isDisabled", 
    "isExists", 
    "isFeatureEnabled", 
    "isPrebattleSwitchDisabled", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isSetupSwitchActive", 
    "isVehSkillTree", 
    "itemTypeID", 
    "itemTypeName", 
    "iterOrderedSteps", 
    "iterUnorderedSteps", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem._PostProgressionItem__buildPostProgressionStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getActiveModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getFirstPurchasableStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getInstalledMultiIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getRawTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.getVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isDisabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, veh, gID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.isVehSkillTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.iterOrderedSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.iterUnorderedSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionItem.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_PostProgressionStepItem__action", 
    "_PostProgressionStepItem__descriptor", 
    "_PostProgressionStepItem__getState", 
    "_PostProgressionStepItem__getStateCheckResult", 
    "_PostProgressionStepItem__isRestricted", 
    "_PostProgressionStepItem__price", 
    "_PostProgressionStepItem__state", 
    "action", 
    "getDirections", 
    "getLevel", 
    "getNextStepIDs", 
    "getParentStepID", 
    "getParentStepIDs", 
    "getPosition", 
    "getPrice", 
    "getRestrictions", 
    "getState", 
    "getType", 
    "getUnlockStrategy", 
    "isLocked", 
    "isReceived", 
    "isRestricted", 
    "isUnlocked", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "stepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.action

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getNextStepIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getUnlockStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isRestricted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression.PostProgressionStepItem.stepID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.ROLESLOT_FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

roleSlot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.UnorederdStepsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_postProgression", 
    "_tree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.VEH_SKILL_TREE_ID_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.VehicleState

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.progression.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.models.progression.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.Enum._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.progression.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepID (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.isReceived (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getDirections (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getUnlockStrategy (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.stepID (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getLevel (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getNextStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.isLocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getPosition (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getRestrictions (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.isRestricted (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.action (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getType (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionAvailability - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionAvailability._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.progression.UnorederdStepsIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.OrderedStepsIterator - **INHERITS** -> gui.veh_post_progression.models.iterators.UnorederdStepsIterator (Runtime class __bases__)
- gui.veh_post_progression.models.progression.OrderedStepsIterator - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.OrderedStepsIterator._getOrderedUnlocks (Runtime class dictionary)
- gui.veh_post_progression.models.progression.OrderedStepsIterator - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.OrderedStepsIterator.next (Runtime class dictionary)
- gui.veh_post_progression.models.progression.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.progression - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.veh_post_progression.models.progression.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.progression.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.progression.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.progression.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isExists (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.setState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.clone (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.veh_post_progression.models.progression - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.models.progression - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.models.progression.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.IItemsCache.waitForSync (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.IItemsCache.items (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IItemsCache.update (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IItemsCache.fini (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IItemsCache.init (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.veh_post_progression.models.progression.AvailabilityCheckResult - **INHERITS** -> gui.veh_post_progression.models.progression.AvailabilityCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionCompletion - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.VehicleState.features (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.addFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.removePair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.toActionCDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.removeUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.isEmpty (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.hasFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.setPair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.toRawData (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.addUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.VehicleState.unlocks (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.getPair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression.VehicleState.pairs (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.removeFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState.clean (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)