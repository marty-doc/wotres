# gui.shared.missions.packers.bonus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.missions.packers.bonus
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:06

## Objects

### gui.shared.missions.packers.bonus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/missions/packers/bonus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 113, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AsyncBonusUIPacker", 
    "AttachmentsSetTokenBonus", 
    "AttachmentsSetTokenBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BattlePassPointsBonusPacker", 
    "BlueprintBonusModel", 
    "BlueprintBonusUIPacker", 
    "BonusModel", 
    "BonusUIPacker", 
    "COMPLEX_TOKEN", 
    "CREW_BONUS_X3_TOKEN", 
    "CrewBookBonusUIPacker", 
    "CrewSkinBonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DailyMissionsVehiclesBonusUIPacker", 
    "DogTagComponentsUIPacker", 
    "DossierBonusUIPacker", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_TOKEN", 
    "ExcludedMapsBonusPacker", 
    "ExclusiveVehicleBonusPacker", 
    "ExtendedBlueprintBonusUIPacker", 
    "GOLD_MISSION", 
    "GoodiesBonusUIPacker", 
    "GroupsBonusUIPacker", 
    "ICollectionsSystemController", 
    "IEventsCache", 
    "IconBonusModel", 
    "ItemBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonusFormatter", 
    "PM_POINTS_TOKEN", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleBonusUIPacker", 
    "Style", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankmenBonusUIPacker", 
    "TmanTemplateBonusPacker", 
    "TmanTemplateTokensBonus", 
    "TokenBonusFormatter", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokenComplex", 
    "TooltipData", 
    "UndefinedAmountBonusPacker", 
    "VEHICLE_RENT_ICON_POSTFIX", 
    "VehiclesBonusUIPacker", 
    "WEEKLY_REWARDS_ORDER", 
    "WeeklyMissionPremiumDaysPacker", 
    "WoTPlusBonusPacker", 
    "YEAR_POINTS_TOKEN", 
    "_bonusSortKey", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "collectBonusPackers", 
    "constants", 
    "createTooltipData", 
    "dependency", 
    "dogTagComposer", 
    "first", 
    "formatCountLabel", 
    "g_collectionsRelatedItems", 
    "getDailyMissionsBonusPacker", 
    "getDailyMissionsMapping", 
    "getDefaultBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getLocalizedBonusName", 
    "getPersonalMissionsBonusPacker", 
    "getRecruitInfo", 
    "getWeeklyMissionsBonusPacker", 
    "getWeeklyMissionsMapping", 
    "i18n", 
    "isPMPoints", 
    "iteritems", 
    "iterkeys", 
    "localizedFullName", 
    "logging", 
    "lzip", 
    "makeTooltip", 
    "packMissionsBonusModelAndTooltipData", 
    "parseAttachmentsSetToken", 
    "parseComplexToken", 
    "range", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewkeys", 
    "viewvalues", 
    "weeklyBonusSortKey", 
    "zip"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ATTACHMENTS_SET_NAME_RES", 
    "_ATTACHMENTS_SET_TOOLTIP_RES", 
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_NAME_RES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_TOOLTIP_RES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.COMPLEX_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

complex_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, crewSkin, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.CustomizationTooltipContext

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

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.missions.packers.bonus.DOSSIER_ACHIEVEMENT_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_achievement

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.DOSSIER_BADGE_ICON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

badge_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getDogTagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### gui.shared.missions.packers.bonus.EXCHANGE_RATE_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

exchangeRateToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.GOLD_MISSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

goldmission

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packIconBonusModel", 
    "_packMentorLicensesBonus", 
    "_packRecertificationFormsBonus", 
    "_packSingleBoosterBonus", 
    "_packSingleDemountKitBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packMentorLicensesBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, form, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, demountkit, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getIcon", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Store and Purchases

### gui.shared.missions.packers.bonus.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.shared.missions.packers.bonus.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.missions.packers.bonus.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.PM_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style._Style__createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.alternateItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.canBeEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.Style.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getAdditionalOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, season, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getAlteredOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getAlternateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getDependenciesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLvl, targetLvl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.iconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.iconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isEditable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.Style.isInstallableOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.Style.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.Style.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.isProgressionPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.isProgressionRequired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.isProgressionRequiredCanBeEdited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.isProgressive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.maxProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.missions.packers.bonus.Style.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.rentCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.Style.userTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOKEN_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.missions.packers.bonus.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TOOLTIPS_CONSTANTS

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TokenComplex(isDisplayable, styleID, webID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDisplayable", 
    "styleID", 
    "webID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TokenComplex object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TokenComplex object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex.isDisplayable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.TokenComplex.webID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.VEHICLE_RENT_ICON_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_rent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.WoTPlusBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.WoTPlusBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.YEAR_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rb2021

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.missions.packers.bonus.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.missions.packers.bonus.collectBonusPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getDailyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getDailyMissionsMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.getPersonalMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.shared.missions.packers.bonus.getWeeklyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.isPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.iterkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.parseAttachmentsSetToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.bonus.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.bonus.zip"
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- gui.shared.missions.packers.bonus.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.is3D (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.serialNumber (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isEditable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.userTypeID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isRentable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getDescription (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.userType (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isWide (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isRented (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getRentInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.rentCount (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.modelsSet (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isProgression (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.getOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isProgressive (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.alternateItems (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.zip - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.zip.next (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.fini (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.start (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.stop (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.init (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.clear (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.update (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.missions.packers.bonus - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.BlueprintBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BlueprintBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusModel.getType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BlueprintBonusModel.setType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_TOOLTIP_RES (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_NAME_RES (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.GroupsBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusUIPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenComplex._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TokenComplex.webID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenComplex._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TokenComplex.isDisplayable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenComplex._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TokenComplex.styleID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.WoTPlusBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.WoTPlusBonusPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TankmenBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getTooltipId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setValue (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setIndex (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setIsCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setTooltipContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getProbability (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getIndex (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setProbability (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getTooltipContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getValue (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.getIsCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel.setTooltipId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.BonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Currency - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.Currency.convertExternal (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestData (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.IconBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IconBonusModel.getIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IconBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.IconBonusModel.setIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusModel.getItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusModel.getOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusModel.setItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusModel.setOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._format (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getItems (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.ItemsBonusFormatter._getImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatResource (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._format (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TooltipData._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TooltipData.specialArgs (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TooltipData._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TooltipData.isSpecial (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.TooltipData._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TooltipData.specialAlias (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.TooltipData.tooltip (Runtime property descriptor)
- gui.shared.missions.packers.bonus - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.missions.packers.bonus.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.missions.packers.bonus.range - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.range.count (Runtime class dictionary)
- gui.shared.missions.packers.bonus.range - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.range.index (Runtime class dictionary)
- gui.shared.missions.packers.bonus.range - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.range.stop (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.range.start (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range - **DECLARES_PROPERTY** -> gui.shared.missions.packers.bonus.range.step (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ExclusiveVehicleBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ExcludedMapsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus - **EXPOSES_RUNTIME_INSTANCE** -> gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.WoTPlusBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker._pack (Runtime class dictionary)