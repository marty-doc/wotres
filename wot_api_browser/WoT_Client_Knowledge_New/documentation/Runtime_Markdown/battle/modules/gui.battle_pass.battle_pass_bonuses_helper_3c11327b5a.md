# gui.battle_pass.battle_pass_bonuses_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_bonuses_helper
- **Objects:** 151
- **Updated:** 2026-12-02 11:04:22

## Objects

### gui.battle_pass.battle_pass_bonuses_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_bonuses_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER", 
    "BonusesHelper", 
    "BonusesLayoutConsts", 
    "Currency", 
    "DossierBonus", 
    "GUI_ITEM_TYPE", 
    "IOffersDataProvider", 
    "IntelligenceBlueprintBonus", 
    "NationalBlueprintBonus", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "_BaseSubTypeGetter", 
    "_BaseTextGetter", 
    "_BaseValueGetter", 
    "_BlueprintValueGetter", 
    "_CrewBookTextGetter", 
    "_CrewSkinTextGetter", 
    "_CurrenciesSubTypeGetter", 
    "_CurrenciesTextGetter", 
    "_CustomizationSubTypeGetter", 
    "_CustomizationValueGetter", 
    "_DossierTextGetter", 
    "_EquipCoinTextGetter", 
    "_HelperConsts", 
    "_HtmlTextGetter", 
    "_IntCDValueGetter", 
    "_ItemsSubTypeGetter", 
    "_LootboxTextGetter", 
    "_RandomQuestTokenTextGetter", 
    "_RewardSelectSubTypeGetter", 
    "_SUB_TYPE_GETTERS_MAP", 
    "_SelectTokenTextGetter", 
    "_StyleProgressTokenTextGetter", 
    "_StyleProgressTokenValueGetter", 
    "_TEXT_GETTERS_MAP", 
    "_TankmanTokenTextGetter", 
    "_TankmanValueGetter", 
    "_TokenValueGetter", 
    "_VALUE_GETTERS_MAP", 
    "_VehiclesValueGetter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getOfferTokenByGift", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "i18n", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "text_styles", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:blueprint_gift:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter", 
    "getTextStrings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getTextStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper.BonusesLayoutConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG_ICON_KEY", 
    "BOOL_VALUES", 
    "ID_KEY", 
    "INT_VALUES", 
    "LEVEL_KEY", 
    "MAIN_KEYS", 
    "OVERRIDE_KEY", 
    "PRIORITY_KEY", 
    "RARITY", 
    "VISIBILITY_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getAchievementImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getEpicBonusImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievementsFromDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statsBlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._localizedNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_pass.battle_pass_bonuses_helper.R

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

### gui.battle_pass.battle_pass_bonuses_helper.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getItems", 
    "getText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter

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
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (crewBook)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._HelperConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACHIVE_KEY", 
    "ACHIVE_TYPE", 
    "BADGE_KEY", 
    "BADGE_TYPE", 
    "CONSUMABLE_TYPE", 
    "CREW_BATTLE_BOOSTER_TYPE", 
    "CREW_BOOK_KEY", 
    "CREW_SKIN_KEY", 
    "DEVICE_BATTLE_BOOSTER_TYPE", 
    "HTML_BONUS_PATH", 
    "LOCKED_STYLE", 
    "MODERNIZED_DEVICE_TYPE", 
    "OPTIONAL_DEVICE_TYPE", 
    "STYLE_3D_TYPE", 
    "TROPHY_DEVICE_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "_getPath", 
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SelectTokenTextGetter__getRealValue", 
    "_SelectTokenTextGetter__offersProvider", 
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter._SelectTokenTextGetter__getRealValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.battle_pass_bonuses_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_helper.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getBadges (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getRecords (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievements (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesLayoutConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._HelperConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getPath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getParameter (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter._SelectTokenTextGetter__getRealValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter.getText (Runtime class dictionary)