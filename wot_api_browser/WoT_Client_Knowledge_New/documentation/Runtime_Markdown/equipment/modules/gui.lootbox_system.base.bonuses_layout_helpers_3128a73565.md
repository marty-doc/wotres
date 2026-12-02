# gui.lootbox_system.base.bonuses_layout_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lootbox_system.base.bonuses_layout_helpers
- **Objects:** 81
- **Updated:** 2026-12-02 11:14:31

## Objects

### gui.lootbox_system.base.bonuses_layout_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/bonuses_layout_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BonusesHelper", 
    "BonusesLayoutAttrs", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IntelligenceBlueprintBonus", 
    "NationalBlueprintBonus", 
    "TYPE_CHECKING", 
    "_BaseSubTypeGetter", 
    "_BaseValueGetter", 
    "_BlueprintValueGetter", 
    "_CurrenciesSubTypeGetter", 
    "_CustomizationSubTypeGetter", 
    "_CustomizationValueGetter", 
    "_GoodiesSubTypeGetter", 
    "_HelperTypes", 
    "_IntCDValueGetter", 
    "_ItemsSubTypeGetter", 
    "_LootBoxValueGetter", 
    "_SUBTYPE_GETTERS", 
    "_TankmanSubTypeGetter", 
    "_TankmanValueGetter", 
    "_TokenValueGetter", 
    "_VALUE_GETTERS", 
    "_VehiclesSubTypeGetter", 
    "_VehiclesValueGetter", 
    "_logger", 
    "first", 
    "getCustomizationItem", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesLayoutAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "RARITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.Enum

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BlueprintValueGetter__transformKey", 
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CONSUMABLE", 
    "CREW_BATTLE_BOOSTER", 
    "DEMOUNT_KIT", 
    "DEVICE_BATTLE_BOOSTER", 
    "IMPROVED_DEVICE", 
    "LOCKED_3D_STYLE", 
    "LOCKED_STYLE", 
    "MENTORING_LICENSE", 
    "MODERNIZED_DEVICE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RENT", 
    "STIMULATOR", 
    "STYLE_3D", 
    "TANKWOMAN", 
    "TROPHY_DEVICE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_layout_helpers.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_layout_helpers.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

## Relationships

- gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes._member_type_ (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesLayoutAttrs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper.getParameter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.Enum - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.Enum._member_type_ (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.Enum - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.Enum._convert (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter - **INHERITS** -> gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)