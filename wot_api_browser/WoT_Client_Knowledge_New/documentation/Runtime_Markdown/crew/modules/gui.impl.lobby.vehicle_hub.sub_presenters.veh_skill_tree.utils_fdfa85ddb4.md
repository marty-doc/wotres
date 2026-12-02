# gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils
- **Objects:** 133
- **Updated:** 2026-12-02 11:14:08

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "PrestigeBonusContext", 
    "PrestigeCustomizationBonusUIPacker", 
    "PrestigeCustomizationTooltipBonusUIPacker", 
    "R", 
    "RewardsSlotModel", 
    "RewardsSlotTooltipModel", 
    "Status", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "Type", 
    "VehicleState", 
    "absolute_import", 
    "backport", 
    "constructNodeUiId", 
    "deconstructNodeUiId", 
    "dependency", 
    "fillNodeModel", 
    "fillStringsArray", 
    "getCheapestAvailablePerk", 
    "getDefaultBonusPackersMap", 
    "getEliteExpirience", 
    "getFullProgressionState", 
    "getItemTypeID", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getPrestigeBonus", 
    "getVehSkillTreeRewardTooltipViewBonusPacker", 
    "getVehSkillTreeRewardViewBonusPacker", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrestigeBonusContext(vehCD, level, state)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "state", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrestigeBonusContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrestigeBonusContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.vehCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PrestigeCustomizationBonusUIPacker__itemsCache", 
    "_getBonusModel", 
    "_getToolTip", 
    "_getToolTipData", 
    "_packSingleBonus", 
    "getTextInfoByItemTypeID"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker.getTextInfoByItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getHasPreview", 
    "getLevel", 
    "getRarity", 
    "getState", 
    "getSubtitle", 
    "getTitle", 
    "setHasPreview", 
    "setLevel", 
    "setRarity", 
    "setState", 
    "setSubtitle", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getHasPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setHasPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getRarity", 
    "getSubtitle", 
    "getTitle", 
    "setDescription", 
    "setRarity", 
    "setSubtitle", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "RESEARCHED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMON", 
    "FINAL", 
    "GHOST", 
    "MAJOR", 
    "SPECIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.constructNodeUiId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueId, nodeId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.deconstructNodeUiId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueId, nodeUiId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.fillNodeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nodeVM, step, nodeStatus, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getCheapestAvailablePerk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getEliteExpirience

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getFullProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getPrestigeBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (milestones, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getVehSkillTreeRewardTooltipViewBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getVehSkillTreeRewardViewBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.features (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getDefaultState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removePair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toActionCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.hasFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.setPair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toRawData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.unlocks (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getPair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.pairs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.clean (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker.getTextInfoByItemTypeID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.level (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.state (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.vehCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setHasPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getHasPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setTitle (Runtime class dictionary)