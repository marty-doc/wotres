# gui.impl.lobby.common.bonuses_layout_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.common.bonuses_layout_helpers
- **Objects:** 82
- **Updated:** 2026-12-02 11:11:07

## Objects

### gui.impl.lobby.common.bonuses_layout_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/bonuses_layout_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BaseSubTypeGetter", 
    "BaseValueGetter", 
    "BlueprintValueGetter", 
    "BonusesLayoutAttrs", 
    "BonusesLayoutHelper", 
    "CurrenciesSubTypeGetter", 
    "CustomizationSubTypeGetter", 
    "CustomizationValueGetter", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "GoodiesSubTypeGetter", 
    "IntCDValueGetter", 
    "IntelligenceBlueprintBonus", 
    "ItemsSubTypeGetter", 
    "LootBoxValueGetter", 
    "NationalBlueprintBonus", 
    "TYPE_CHECKING", 
    "TankmanSubTypeGetter", 
    "TankmanValueGetter", 
    "TokenValueGetter", 
    "VehiclesSubTypeGetter", 
    "VehiclesValueGetter", 
    "_HelperTypes", 
    "_logger", 
    "absolute_import", 
    "first", 
    "getDefaultSubTypeGetter", 
    "getDefaultValueGetter", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter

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
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter._BlueprintValueGetter__transformKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusesLayoutHelper__getSubType", 
    "_BonusesLayoutHelper__getValue", 
    "_BonusesLayoutHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, subTypeGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, valueGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.common.bonuses_layout_helpers.Enum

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.Enum"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.Enum"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus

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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.common.bonuses_layout_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CONSUMABLE", 
    "CREW_BATTLE_BOOSTER", 
    "DEMOUNT_KIT", 
    "DEVICE_BATTLE_BOOSTER", 
    "IMPROVED_DEVICE", 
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

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes"
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers._logger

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

### gui.impl.lobby.common.bonuses_layout_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.getDefaultSubTypeGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.getDefaultValueGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.bonuses_layout_helpers.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.common.bonuses_layout_helpers.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper.getParameter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.Enum - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.Enum - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutAttrs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter - **INHERITS** -> gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter - **DECLARES_METHOD** -> gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter.getValue (Runtime class dictionary)