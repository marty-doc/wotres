# account_helpers.offers.offer_bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.offers.offer_bonuses
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.offers.offer_bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/offers/offer_bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "BATTLE_BONUS_X5_TOKEN", 
    "BlueprintTypes", 
    "BoosterOfferBonus", 
    "CREW_BONUS_X3_TOKEN", 
    "CountableIntegralBonus", 
    "CountableIntegralOfferBonus", 
    "CreditsBonus", 
    "CreditsOfferBonus", 
    "CrewBooksBonus", 
    "CrewBooksOfferBonus", 
    "CrewSkinsBonus", 
    "CrewSkinsBonusFactory", 
    "CrewSkinsOfferBonus", 
    "CrewSkinsOfferBonusFactory", 
    "CrystalBonus", 
    "CrystalOfferBonus", 
    "Currency", 
    "CustomizationsBonus", 
    "CustomizationsOfferBonus", 
    "DemountKitOfferBonus", 
    "EXTRA_PARAMS_JOINER", 
    "FreeXpBonus", 
    "FreeXpOfferBonus", 
    "GUI_ITEM_TYPE", 
    "GoldBonus", 
    "GoldOfferBonus", 
    "GoodiesBonus", 
    "GoodiesOfferBonus", 
    "ICustomizationService", 
    "IntelligenceBlueprintBonus", 
    "IntelligenceBlueprintOfferBonus", 
    "ItemsBonus", 
    "ItemsBonusFactory", 
    "ItemsOfferBonus", 
    "ItemsOfferBonusFactory", 
    "NationalBlueprintBonus", 
    "NationalBlueprintOfferBonus", 
    "OFFER_BONUSES", 
    "OfferBonusAdapter", 
    "OfferBonusMixin", 
    "OfferEconomyBonusMixin", 
    "OfferItemsBonusMixin", 
    "PREMIUM_ENTITLEMENTS", 
    "PlusPremiumDaysBonus", 
    "PlusPremiumDaysOfferBonus", 
    "R", 
    "RES_SHOP", 
    "SLOT_HIGHLIGHT_TYPES", 
    "STORE_CONSTANTS", 
    "TankmenBonus", 
    "TankmenOfferBonus", 
    "TankwomanBonus", 
    "TankwomanOfferBonus", 
    "TokensBonus", 
    "TokensOfferBonus", 
    "VEHICLE_CUSTOMIZATION", 
    "VehicleBlueprintBonus", 
    "VehicleBlueprintOfferBonus", 
    "VehiclesBonus", 
    "VehiclesOfferBonus", 
    "X3CrewTokensBonus", 
    "X3CrewTokensOfferBonus", 
    "X5BattleTokensBonus", 
    "X5BattleTokensOfferBonus", 
    "_ET", 
    "_canCustomizationBeAdded", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "blueprintsOfferBonusFactory", 
    "dependency", 
    "getFragmentType", 
    "getItemExtraParams", 
    "getStorageItemDescr", 
    "getTypeUserName", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "goodiesOfferBonusFactory", 
    "int2roman", 
    "itemgetter", 
    "localizedFullName", 
    "stripHTMLTags", 
    "tagText", 
    "tokensOfferFactory", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CREW_BONUS_X3_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_bonus_x3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.CountableIntegralBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CreditsOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DESCRIPTION_NAME"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.CreditsBonus"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewBooksBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CrewSkinsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "compensation", 
    "format", 
    "formattedList", 
    "getItems"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus._CrewSkinsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compensatedNumber, customCompensation, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CREW_SKINS_BONUS_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory.CREW_SKINS_BONUS_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getWrappedEpicBonusList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CrystalOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "ICON_NAME"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.CrystalBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "displayedItem", 
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferHighlight", 
    "getOfferIcon", 
    "getOfferName", 
    "isMaxCountExceeded"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.displayedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.isMaxCountExceeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "displayedItem", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.GoodiesOfferBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.displayedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.EXTRA_PARAMS_JOINER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

, 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.FreeXpBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getIconLabel", 
    "getList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.FreeXpBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.FreeXpBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.FreeXpBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoldOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "formatValue"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.GoldBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoldOfferBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus._getGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getGiftCount", 
    "getOfferHighlight"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.GoodiesBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getOfferHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### account_helpers.offers.offer_bonuses.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### account_helpers.offers.offer_bonuses.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Progression and Economy

### account_helpers.offers.offer_bonuses.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Progression and Economy

### account_helpers.offers.offer_bonuses.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Graphics and Rendering, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Graphics and Rendering, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus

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

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "displayedBonusData", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.IntelligenceBlueprintBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonusFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CREW_BOOKS_BONUS_CLASS", 
    "ITEMS_BONUS_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonusFactory.CREW_BOOKS_BONUS_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonusFactory"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsBonusFactory.ITEMS_BONUS_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonusFactory"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItems", 
    "getOfferDescription"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin", 
    "gui.server_events.bonuses.ItemsBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonus._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CREW_BOOKS_BONUS_CLASS", 
    "ITEMS_BONUS_CLASS"
  ], 
  "bases": [
    "gui.server_events.bonuses.ItemsBonusFactory"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory.CREW_BOOKS_BONUS_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory.ITEMS_BONUS_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "displayedBonusData", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.NationalBlueprintBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CAN_BE_SHOWN", 
    "canBeShown", 
    "displayedBonusData", 
    "displayedItem", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferDescription", 
    "getOfferHighlight", 
    "getOfferIcon", 
    "getOfferName", 
    "getOfferNationalFlag", 
    "isMaxCountExceeded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferNationalFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferBonusMixin.isMaxCountExceeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getItems", 
    "displayedBonusData", 
    "displayedItem", 
    "getGiftCount"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PREMIUM_ENTITLEMENTS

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

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses._PremiumDaysBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "getOfferIcon"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.PlusPremiumDaysBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4028, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_600X450_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_600X450_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_600X450_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_600X450_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_ALL_ENUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_ALL_ENUM", 
    "MAPS_SHOP_CURRENCY_180X135_BON", 
    "MAPS_SHOP_CURRENCY_180X135_CREDITS", 
    "MAPS_SHOP_CURRENCY_180X135_FREEXP", 
    "MAPS_SHOP_CURRENCY_180X135_GOLD", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_CAMO", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_STYLE", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_ALL_ENUM", 
    "MAPS_SHOP_KPI_BONS_BENEFITS", 
    "MAPS_SHOP_KPI_CROW_BENEFITS", 
    "MAPS_SHOP_KPI_FREEXP_RESERVE", 
    "MAPS_SHOP_KPI_INFINITY_BENEFITS", 
    "MAPS_SHOP_KPI_MONEY_BENEFITS", 
    "MAPS_SHOP_KPI_STAR_ICON_BENEFITS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_180X135_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_180X135_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_360X270_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_360X270_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_600X450_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_600X450_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_ALL_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_CHINA", 
    "MAPS_SHOP_NATIONS_FLAG_CZECH", 
    "MAPS_SHOP_NATIONS_FLAG_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_FRANCE", 
    "MAPS_SHOP_NATIONS_FLAG_GERMANY", 
    "MAPS_SHOP_NATIONS_FLAG_ITALY", 
    "MAPS_SHOP_NATIONS_FLAG_JAPAN", 
    "MAPS_SHOP_NATIONS_FLAG_POLAND", 
    "MAPS_SHOP_NATIONS_FLAG_SWEDEN", 
    "MAPS_SHOP_NATIONS_FLAG_UK", 
    "MAPS_SHOP_NATIONS_FLAG_USA", 
    "MAPS_SHOP_NATIONS_FLAG_USSR", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_1", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_14", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_180", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_2", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_3", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_30", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_360", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_7", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_90", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_WOT", 
    "MAPS_SHOP_REWARDS_48X48_ADDITIONALBRIEFING", 
    "MAPS_SHOP_REWARDS_48X48_COMBATPAYMENTS", 
    "MAPS_SHOP_REWARDS_48X48_CREW", 
    "MAPS_SHOP_REWARDS_48X48_EFFECT_ICON", 
    "MAPS_SHOP_REWARDS_48X48_EQUIPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_EXP", 
    "MAPS_SHOP_REWARDS_48X48_FREEEXP", 
    "MAPS_SHOP_REWARDS_48X48_FRONTLINE_COUPON", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_14DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_180DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_1DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_2DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_30DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_360DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_3DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_7DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_90DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANK", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANKRENT", 
    "MAPS_SHOP_REWARDS_48X48_MILITARYEXERCISES", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BONDS", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_EVENT_COIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_GOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP.getArtefactIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP.getBoosterIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP.getModuleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP.getNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.RES_SHOP.getShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases, Ballistics and Shells

### account_helpers.offers.offer_bonuses.RES_SHOP.getStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases, Vehicle Customization

### account_helpers.offers.offer_bonuses.RES_SHOP.hasShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases, Ballistics and Shells

### account_helpers.offers.offer_bonuses.RES_SHOP.hasStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases, Vehicle Customization

### account_helpers.offers.offer_bonuses.RES_SHOP.hasVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TankmenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_TankmanInfoRecord", 
    "_makeTmanInfoByDescr", 
    "formatValue", 
    "getCount", 
    "getIcon", 
    "getTankmenData", 
    "getTankmenDataForCrew", 
    "getTankmenGroups", 
    "getTooltipIcon"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus._TankmanInfoRecord

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmanInfoRecord(nationID, role, vehicleTypeID, firstNameID, fnGroupID, lastNameID, lnGroupID, iconID, iGroupID, isPremium, freeXP, skills, isFemale, freeSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles, Crew and Skills

### account_helpers.offers.offer_bonuses.TankmenBonus._makeTmanInfoByDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, td)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenDataForCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD, roleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.TankmenBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankwomanBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "formatValue"
  ], 
  "bases": [
    "gui.server_events.bonuses.TankmenBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankwomanBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TankwomanBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TankwomanOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TankmenOfferBonus", 
    "gui.server_events.bonuses.TankwomanBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11427, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_241_JM_SPORTINVENTORY", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_242_JM_LIGHTING", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ_DESCRIPTION", 
    "ATTACHMENT_FESTIVE_FIREPOWER", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_128_REVELRY_WREATH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_129_REVELRY_GNOME", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_130_REVELRY_SLEIGH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_131_REVELRY_STOCKINGS", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_132_REVELRY_GINGERBREADMEN", 
    "ATTACHMENT_FIELD_OPERATIONS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_72_OTG_PROJECTOR", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_73_OTG_MACHINEGUN", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_74_OTG_AMMUNITIONBOXES", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_75_OTG_BARRELS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_76_OTG_CANISTERS", 
    "ATTACHMENT_FIELD_SALVAGE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_234_LS_ANTENNA", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_235_LS_ARMORPLATE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_236_LS_REINFORCEDFLASHLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_237_LS_SMALLTURRET", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_238_LS_TROPHYWHEELS", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_289_HW_SPIDERSPOTLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_291_HW_SPAREBATTERIES", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_292_HW_POWERCOLLECTOR", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_293_HW_SPIDERMINES", 
    "ATTACHMENT_FIGHT_LIKE_HELL", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON_DESCRIPTION", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_305_BP21_GUN", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_306_BP21_ROCKETLAUNCHER", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_307_BP21_STUFF", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_308_BP21_ARMOR", 
    "ATTACHMENT_FIRE_HORSE_GEAR", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_118_BIKER_HEADLIGHT", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_119_BIKER_MACHINEGUN", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_120_BIKER_ENGINE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE_DESCRIPTION", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_122_BIKER_BAGS", 
    "ATTACHMENT_FOOTBALL_FEVER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL_DESCRIPTION", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_220_FB26_REFEREE", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_221_FB26_FOOTBALLER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_222_FB26_FAN", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_223_FB26_TEAM", 
    "ATTACHMENT_FROZEN_FRONTIER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_274_POLAR_LIGHTS", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER_DESCRIPTION", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_276_POLAR_SLEDGE", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_277_POLAR_DRILL", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_278_POLAR_EQUIPMENT", 
    "ATTACHMENT_GENERAL", 
    "ATTACHMENT_GUNSLOT", 
    "ATTACHMENT_GUNSLOT_A179_GUNSLEEVE_ROCK", 
    "ATTACHMENT_GUNSLOT_A182_GUNSLEEVE_BULLY", 
    "ATTACHMENT_GUNSLOT_A183_GUNSLEEVE_ARROWHEAD", 
    "ATTACHMENT_GUNSLOT_A191_GUNSLEEVE_REDHOT", 
    "ATTACHMENT_GUNSLOT_A195_GUNSLEEVE_QUICKDRAW", 
    "ATTACHMENT_GUNSLOT_CH67_GUNSLEEVE_THUNDER", 
    "ATTACHMENT_GUNSLOT_CH70_GUNSLEEVE_FIREGOD", 
    "ATTACHMENT_GUNSLOT_CH71_GUNSLEEVE_INESCAPABLE", 
    "ATTACHMENT_GUNSLOT_CZ46_GUNSLEEVE_DARING", 
    "ATTACHMENT_GUNSLOT_F135_GUNSLEEVE_WOODPECKER", 
    "ATTACHMENT_GUNSLOT_F136_GUNSLEEVE_BEAST", 
    "ATTACHMENT_GUNSLOT_F143_GUNSLEEVE_ARDENTSOUL", 
    "ATTACHMENT_GUNSLOT_G185_GUNSLEEVE_HAUNTING", 
    "ATTACHMENT_GUNSLOT_G187_GUNSLEEVE_FORTRESS", 
    "ATTACHMENT_GUNSLOT_G188_GUNSLEEVE_GHOST", 
    "ATTACHMENT_GUNSLOT_G189_GUNSLEEVE_KILLSHOT", 
    "ATTACHMENT_GUNSLOT_G197_GUNSLEEVE_DOPPELGANGER", 
    "ATTACHMENT_GUNSLOT_GB147_GUNSLEEVE_CONCUSSION", 
    "ATTACHMENT_GUNSLOT_GB152_GUNSLEEVE_CENTIPEDE", 
    "ATTACHMENT_GUNSLOT_GB158_GUNSLEEVE_SLIPSTREAM", 
    "ATTACHMENT_GUNSLOT_IT43_GUNSLEEVE_AMBUSH", 
    "ATTACHMENT_GUNSLOT_J52_GUNSLEEVE_TEMPERED", 
    "ATTACHMENT_GUNSLOT_J53_GUNSLEEVE_SKYFIRE", 
    "ATTACHMENT_GUNSLOT_PL37_GUNSLEEVE_KNIGHT", 
    "ATTACHMENT_GUNSLOT_R228_GUNSLEEVE_MAUL", 
    "ATTACHMENT_GUNSLOT_R230_GUNSLEEVE_UNSTOPPABLE", 
    "ATTACHMENT_GUNSLOT_S36_GUNSLEEVE_NIGHTMARE", 
    "ATTACHMENT_GUNSLOT_S41_GUNSLEEVE_FORESTNYMPH", 
    "ATTACHMENT_GUNSLOT_SHORTDESCRIPTIONSPECIAL", 
    "ATTACHMENT_HEAVY_ORDNANCE", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129_DESCRIPTION", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_114_HISTORICAL_MK18", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_115_HISTORICAL_AIRCRAFTCANNON", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_116_HISTORICAL_ROCKETLAUNCHER", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_117_HISTORICAL_CREWSTUFF", 
    "ATTACHMENT_IRON_FURY", 
    "ATTACHMENT_IRON_FURY_CUS_01_BRUTAL_FLAMETHROWER", 
    "ATTACHMENT_IRON_FURY_CUS_02_BRUTAL_AMMUNITION_BOXES", 
    "ATTACHMENT_IRON_FURY_CUS_03_BRUTAL_NIGHT_VISION_DEVICE", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN_DESCRIPTION", 
    "ATTACHMENT_IRON_FURY_CUS_25_BRUTAL_RECOILLESS_RIFLE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_209_OB_LANTERN", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_210_OB_GONG", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_211_OB_PONYAGA", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_212_OB_REDHAREARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR_DESCRIPTION", 
    "ATTACHMENT_LIONHEART_RECON", 
    "ATTACHMENT_LIONHEART_RECON_CUS_05_SCOUT_RADAR_DISPLAY", 
    "ATTACHMENT_LIONHEART_RECON_CUS_06_SCOUT_RADAR", 
    "ATTACHMENT_LIONHEART_RECON_CUS_07_SCOUT_MOTOBIKE", 
    "ATTACHMENT_LIONHEART_RECON_CUS_08_SCOUT_MANUAL_ROCKET", 
    "ATTACHMENT_LIONHEART_RECON_CUS_09_SCOUT_ROCKET_SYSTEM", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_180_BP19_TAXISIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_181_BP19_TOMMYGUN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN_DESCRIPTION", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_183_BP19_MISSIONKIT", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_184_BP19_RACINGKIT", 
    "ATTACHMENT_NIGHT_RAID", 
    "ATTACHMENT_NIGHT_RAID_CUS_51_ARMIESG_FLAMETHROWER", 
    "ATTACHMENT_NIGHT_RAID_CUS_53_ARMIESG_PROJECTOR", 
    "ATTACHMENT_NIGHT_RAID_CUS_54_ARMIESG_OPTICALGUN", 
    "ATTACHMENT_NIGHT_RAID_CUS_55_ARMIESG_GUNSKIT", 
    "ATTACHMENT_NIGHT_RAID_CUS_77_ARMIESG_MG08", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV_DESCRIPTION", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_300_RETRO_CONSOLE", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_301_RETRO_LAN", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_302_RETRO_SHELF", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_303_RETRO_PARTY", 
    "ATTACHMENT_OCEANIC_SENTINEL", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_10_MARINE_HARPOON", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK_DESCRIPTION", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_17_MARINE_MINE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_18_MARINE_PERISCOPE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_19_MARINE_ANCHOR", 
    "ATTACHMENT_POWER_SURGE", 
    "ATTACHMENT_POWER_SURGE_CUS_264_WT_RANGEFINDER", 
    "ATTACHMENT_POWER_SURGE_CUS_265_WT_GUN", 
    "ATTACHMENT_POWER_SURGE_CUS_266_WT_BATTERY", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP_DESCRIPTION", 
    "ATTACHMENT_POWER_SURGE_CUS_268_WT_GENERATOR", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_190_ARMIESA_SIGNALLAMP", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_191_ARMIESA_BROWNINGM1917", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_192_ARMIESA_JERRYCANS", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_193_ARMIESA_AIRBORNESET", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_59_ARMIESA_FIELDGEAR", 
    "ATTACHMENT_RELICS_OF_MEISHAN", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM_DESCRIPTION", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_285_FCN_HELMET", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_286_FCN_EQUIPMENTLI", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_287_FCN_EQUIPMENTYAO", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_288_FCN_EQUIPMENTGUO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Localization and Text, Store and Purchases

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, elementType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getShortBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_VehicleBlueprintBonus__getVehicleName", 
    "_format", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getFragmentCD", 
    "_getWrappedBonusList", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getCount", 
    "getIconResource", 
    "getImage", 
    "getImageCategory", 
    "getLabel", 
    "getTooltip", 
    "getWrappedLootBoxesBonusList"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFragmentCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "displayedBonusData", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "c11n", 
    "displayedBonusData", 
    "displayedItem", 
    "displayedVehicleInfo", 
    "getInventoryCount", 
    "getOfferName", 
    "getOfferNationalFlag", 
    "isMaxCountExceeded", 
    "isWithCrew"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.VehiclesBonus"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedVehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Vehicles, Store and Purchases

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferNationalFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isMaxCountExceeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isWithCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
    "gui.server_events.bonuses.X3CrewTokensBonus"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
    "gui.server_events.bonuses.X5BattleTokensBonus"
  ]
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.offers.offer_bonuses._ET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.blueprintsOfferBonusFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.getItemExtraParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.getStorageItemDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.offers.offer_bonuses.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.stripHTMLTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.offer_bonuses.tagText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.offer_bonuses.tokensOfferFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

## Relationships

- account_helpers.offers.offer_bonuses.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconBySize (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getUserName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrystalBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrystalBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrystalBonus.getWrappedEpicBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrystalBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrystalBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrystalBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus - **INHERITS** -> gui.server_events.bonuses.PlusPremiumDaysBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.GoodiesOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.DemountKitOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CreditsBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensBonus.getTokens (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus - **INHERITS** -> gui.server_events.bonuses.ItemsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsOfferBonus._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getModuleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getShellIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.hasShellIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.RES_SHOP.getStyleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrystalOfferBonus - **INHERITS** -> gui.server_events.bonuses.CrystalBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.canBeShown (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferBonusMixin.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **INHERITS** -> gui.server_events.bonuses.CountableIntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.TokensOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus - **INHERITS** -> gui.server_events.bonuses.X3CrewTokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **INHERITS** -> gui.server_events.bonuses.VehiclesBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isWithCrew (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedVehicleInfo (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus - **INHERITS** -> gui.server_events.bonuses._PremiumDaysBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CountableIntegralBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldOfferBonus - **INHERITS** -> gui.server_events.bonuses.GoldBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoldOfferBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory.CREW_SKINS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus - **INHERITS** -> gui.server_events.bonuses.GoodiesBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconBySize (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getUserName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **INHERITS** -> gui.server_events.bonuses.NationalBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **INHERITS** -> gui.server_events.bonuses.IntelligenceBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.TokensOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus - **INHERITS** -> gui.server_events.bonuses.X5BattleTokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.offers.offer_bonuses.CreditsOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CreditsOfferBonus - **INHERITS** -> gui.server_events.bonuses.CreditsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanBonus - **INHERITS** -> gui.server_events.bonuses.TankmenBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankwomanBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.offer_bonuses.TankwomanOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.TankmenOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanOfferBonus - **INHERITS** -> gui.server_events.bonuses.TankwomanBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getBoosters (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getDemountKits (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus.getDiscounts (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoodiesBonus._getGoodies (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.buyItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.setDOFenabled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.fini (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.createCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.destroyCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCamouflages (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.resetHighlighting (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.closeCustomization (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getStyles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.init (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.showCustomization (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getPaints (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.selectRegions (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.stopHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.ICustomizationService.isOver3dScene (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getHightlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getAnchorParams (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.startHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getSelectionMode (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.setDOFparams (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getItemByID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.isRegionSelected (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.highlightRegions (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.getItemByCD (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ICustomizationService.sellItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus._TankmanInfoRecord (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonusFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonusFactory.CREW_BOOKS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonusFactory.ITEMS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentCycle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentWins (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentSeason (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getVehicles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentDays (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentBattles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getRentInfo (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory - **INHERITS** -> gui.server_events.bonuses.ItemsBonusFactory (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory.CREW_BOOKS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory.ITEMS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.FreeXpBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.FreeXpBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.FreeXpBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsBonus._CrewSkinsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFragmentCD (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus - **INHERITS** -> gui.server_events.bonuses.TankmenBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **INHERITS** -> gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonusFactory - **INHERITS** -> gui.server_events.bonuses.CrewSkinsBonusFactory (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonusFactory - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonusFactory.CREW_SKINS_BONUS_CLASS (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusAdapter - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpOfferBonus - **INHERITS** -> gui.server_events.bonuses.FreeXpBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin._getCurrencyResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.Currency - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.Currency.convertExternal (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferItemsBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **INHERITS** -> gui.server_events.bonuses.CrewBooksBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewBooksOfferBonus._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensOfferBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoldBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoldBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoldBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.GoldBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.GoodiesOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.BoosterOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **INHERITS** -> gui.server_events.bonuses.CrewSkinsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_PROPERTY** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus - **DECLARES_METHOD** -> account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferName (Runtime class dictionary)