# open_bundle.helpers.bonuses.bonuses_layout_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.helpers.bonuses.bonuses_layout_helper
- **Objects:** 81
- **Updated:** 2026-12-02 11:22:22

## Objects

### open_bundle.helpers.bonuses.bonuses_layout_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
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
    "absolute_import", 
    "first", 
    "getCustomizationItem", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesLayoutAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.Enum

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.Enum"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.Enum"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.GUI_ITEM_TYPE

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._localizedNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter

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
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes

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

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter"
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter"
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter"
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter"
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter"
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### open_bundle.helpers.bonuses.bonuses_layout_helper.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Vehicles

### open_bundle.helpers.bonuses.bonuses_layout_helper.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Vehicles

## Relationships

- open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes._member_type_ (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesLayoutAttrs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper.getParameter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.Enum - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._member_type_ (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.Enum - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._convert (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter - **INHERITS** -> open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter - **DECLARES_METHOD** -> open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)