# comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers
- **Objects:** 76
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "BADGES_BLOCK", 
    "BonusTypes", 
    "C11nProgressTokenBonus", 
    "ComponentViewType", 
    "Currency", 
    "CustomizationsBonusHelper", 
    "DossierBonus", 
    "GUI_ITEM_TYPE", 
    "PREMIUM_ENTITLEMENTS", 
    "SELECTABLE_BONUS_NAME", 
    "_BONUS_HELPERS_MAP", 
    "_BaseBonusHelper", 
    "_CreditsBonusHelper", 
    "_CrewBooksBonusHelper", 
    "_CrystalBonusHelper", 
    "_DogTagBonusHelper", 
    "_DossierBonusHelper", 
    "_EquipCoinBonusHelper", 
    "_GoodiesBonusHelper", 
    "_ItemsBonusHelper", 
    "_OfferBonusHelper", 
    "_PremiumBonusHelper", 
    "_Style3DProgressBonusHelper", 
    "_StyleProgressBonusHelper", 
    "_TankmenBonusHelper", 
    "_TokenBonusHelper", 
    "_TokensBonusHelper", 
    "_VehiclesBonusHelper", 
    "_splitDossierBonus", 
    "absolute_import", 
    "componentConfigAdapter", 
    "copy", 
    "enum", 
    "first", 
    "getBonusType", 
    "splitDossierBonuses", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "BADGE", 
    "BADGE_SUFFIX", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CREDITS", 
    "CREW", 
    "CREWBOOK", 
    "CRYSTAL", 
    "DELUXE_DEVICE", 
    "DOGTAG_BACKGROUND", 
    "DOGTAG_ENGRAVING", 
    "EQUIPMENT", 
    "EQUIP_COIN", 
    "NONE", 
    "OFFER", 
    "OPTIONAL_DEVICE", 
    "PREMIUM", 
    "RENT_VEHICLE", 
    "STYLE", 
    "STYLE_3D", 
    "STYLE_3D_PROGRESS", 
    "STYLE_PROGRESS", 
    "TOKEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getProgressLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getBonusC11Item", 
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusC11Item

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DossierBonus__getAchievementImages", 
    "_DossierBonus__getCommonAwardsVOs", 
    "_DossierBonus__getEpicBonusImages", 
    "_DossierBonus__getItems", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getAchievements", 
    "getAchievementsFromDossier", 
    "getBadges", 
    "getRecords"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getAchievementImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getEpicBonusImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievementsFromDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statsBlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._splitDossierBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.getBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.splitDossierBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers - **IMPORTS** -> enum (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers - **IMPORTS** -> copy (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyExternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyInternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.convertExternal (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType.getTabIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusC11Item (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getBadges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper - **INHERITS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper.getBonusType (Runtime class dictionary)