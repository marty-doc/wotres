# gui.impl.lobby.achievements.profile_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.achievements.profile_utils
- **Objects:** 286
- **Updated:** 2026-12-02 11:10:27

## Objects

### gui.impl.lobby.achievements.profile_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/profile_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "AchievementCardModel", 
    "AchievementType", 
    "AdvancedAchievementHintChecker", 
    "AdvancedAchievementIconPosition", 
    "AdvancedAchievementIconSizeMap", 
    "AdvancedAchievementModel", 
    "AdvancedAchievementType", 
    "AdvancedAchievementsCustomizationsBonusPacker", 
    "AdvancedAchievementsDogTagsBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BigWorld", 
    "BonusUIPacker", 
    "BreadcrumbModel", 
    "CUSTOMIZATION_ACHIEVEMENTS_DEPENDENCIES", 
    "CatalogAnimatedDogTagTooltip", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "CustomizationBonusUIPacker", 
    "DateTimeFormatsEnum", 
    "DetailsModel", 
    "DogTagComponentsUIPacker", 
    "DogTagType", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "MAX_PERCENT_VALUE", 
    "ProgressType", 
    "R", 
    "RegularAchievement", 
    "RewardViewDogTagsBonusPacker", 
    "RewardViewRewardsModel", 
    "RewardsModel", 
    "SoftException", 
    "SteppedAchievement", 
    "SubcategoryAdvancedAchievementModel", 
    "TooltipData", 
    "VEHICLE_ACHIEVEMENTS_DEPENDENCIES", 
    "VirtualStepAchievement", 
    "_ACHIEVEMENT_TYPE_MAP", 
    "_receiveRating", 
    "adisp_process", 
    "backport", 
    "componentConfig", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "fillAchievementCardModel", 
    "fillAdvancedAchievementModel", 
    "fillBreadcrumbModel", 
    "fillDetailsModel", 
    "fillSubcategoryAdvancedAchievementModel", 
    "first", 
    "formatPercent", 
    "getAchievementByID", 
    "getAdvancedAchievementsBonusPacker", 
    "getAdvancedAchievementsBonusPackersMap", 
    "getAllAchievements", 
    "getCoupledDogTagProgress", 
    "getDefaultBonusPackersMap", 
    "getFormattedValue", 
    "getIntegralFormat", 
    "getLayoutLength", 
    "getMasteryStatistic", 
    "getNationLessName", 
    "getNormalizedValue", 
    "getProfileCommonInfo", 
    "getRating", 
    "getRegionalDateTime", 
    "getRewardViewBonusPacker", 
    "getStagesOfWTR", 
    "getTrophiesData", 
    "getVehicleByName", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "packBonusModelAndTooltipData", 
    "text_styles", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ACHIEVEMENT_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIsProgressive", 
    "getIsResearchable", 
    "getIsSingleStage", 
    "getNewItemsCount", 
    "getSpecificItemIconName", 
    "getSpecificItemId", 
    "getSpecificItemLevel", 
    "getSpecificItemName", 
    "setIsProgressive", 
    "setIsResearchable", 
    "setIsSingleStage", 
    "setNewItemsCount", 
    "setSpecificItemIconName", 
    "setSpecificItemId", 
    "setSpecificItemLevel", 
    "setSpecificItemName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.details_model.DetailsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsProgressive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsResearchable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsSingleStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsProgressive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsResearchable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsSingleStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AdvancedAchievementHintChecker__settingsCore", 
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliasId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONALMISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getAchievementScore", 
    "getBackground", 
    "getCategory", 
    "getCurrentValue", 
    "getIconPosition", 
    "getIconSizeMap", 
    "getId", 
    "getIsTrophy", 
    "getKey", 
    "getMaxValue", 
    "getReceivedDate", 
    "getReceivedShortDate", 
    "getStage", 
    "getTheme", 
    "getType", 
    "setAchievementScore", 
    "setBackground", 
    "setCategory", 
    "setCurrentValue", 
    "setIconPosition", 
    "setIconSizeMap", 
    "setId", 
    "setIsTrophy", 
    "setKey", 
    "setMaxValue", 
    "setReceivedDate", 
    "setReceivedShortDate", 
    "setStage", 
    "setTheme", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getAchievementScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconSizeMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIsTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedShortDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getTheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setAchievementScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconSizeMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIsTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedShortDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setTheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CATEGORY", 
    "CUMULATIVE", 
    "SINGLE", 
    "STAGED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusIterator", 
    "_getBonusModel", 
    "_getContentId", 
    "_getCoupledDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packCoupledDogTag", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getCoupledDogTagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packCoupledDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, component, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, component, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAchievementId", 
    "getKey", 
    "setAchievementId", 
    "setKey"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getAchievementId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setAchievementId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CatalogAnimatedDogTagTooltip__achievementsController", 
    "_CatalogAnimatedDogTagTooltip__backgroundId", 
    "_CatalogAnimatedDogTagTooltip__composer", 
    "_CatalogAnimatedDogTagTooltip__dogTagsHelper", 
    "_CatalogAnimatedDogTagTooltip__engravingId", 
    "_CatalogAnimatedDogTagTooltip__getRequiredAchievement", 
    "_CatalogAnimatedDogTagTooltip__uiLogger", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "getLogInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.getLogInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ComponentPurpose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ComponentPurpose"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ComponentViewType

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

### gui.impl.lobby.achievements.profile_utils.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ComponentViewType"
}

### gui.impl.lobby.achievements.profile_utils.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ComponentViewType"
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getProgressType", 
    "getRewards", 
    "getRewardsType", 
    "getSpecificItemLevel", 
    "setProgressType", 
    "setRewards", 
    "setSpecificItemLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getSpecificItemLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setSpecificItemLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getDogTagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.DogTagType._member_type_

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
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.profile_utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.profile_utils.MAX_PERCENT_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ProgressType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PERCENTAGE", 
    "STEPPED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.ProgressType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ProgressType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.profile_utils.RegularAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getConditionID", 
    "getProgress"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getConditionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getDogTagProgress", 
    "_getDossier", 
    "_packCoupledDogTag", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDogTagProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packCoupledDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, component, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, component, dogTagRecord)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "getCurrentProgress", 
    "setAnimation", 
    "setCurrentProgress"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel"
}

**Additional Topics:** Progression and Economy, Animation, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel"
}

**Additional Topics:** Progression and Economy, Animation, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBackgroundId", 
    "getDogTagType", 
    "getEngravingId", 
    "getId", 
    "getPurpose", 
    "setBackgroundId", 
    "setDogTagType", 
    "setEngravingId", 
    "setId", 
    "setPurpose"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getBackgroundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getEngravingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setBackgroundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setEngravingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getFakeAchievementForStage"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBubbles", 
    "getPrevAchievementScore", 
    "getPrevValue", 
    "setBubbles", 
    "setPrevAchievementScore", 
    "setPrevValue"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getBubbles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevAchievementScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setBubbles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevAchievementScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TYPE", 
    "_VirtualStepAchievement__realProgress", 
    "_VirtualStepAchievement__stepData", 
    "getFakeAchievementForStage", 
    "getNextOrLastStageID", 
    "getOwnScore", 
    "getProgress", 
    "getRewards"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getNextOrLastStageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getOwnScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils._receiveRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.componentConfig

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.profile_utils.createAdvancedAchievementsCatalogInitAchievementIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.achievements.profile_utils.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uiParent)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.achievements.profile_utils.fillAchievementCardModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.fillAdvancedAchievementModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.fillBreadcrumbModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.fillDetailsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.fillSubcategoryAdvancedAchievementModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.formatPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getAchievementByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getAdvancedAchievementsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getAdvancedAchievementsBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getAllAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getCoupledDogTagProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accDossierDescr, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getFormattedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getLayoutLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getMasteryStatistic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getNormalizedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getProfileCommonInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getRewardViewBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.achievements.profile_utils.getStagesOfWTR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getTrophiesData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.getVehicleByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.profile_utils.isEditingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.isLayoutEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.isSummaryEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.isWTREnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.profile_utils.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **INHERITS** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDossier (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDogTagProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packCoupledDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ComponentPurpose - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker.check (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DogTagType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.getEngravingId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.setEngravingId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.setDogTagType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.getPurpose (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.getBackgroundId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.setPurpose (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.setBackgroundId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardsModel.getDogTagType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement - **INHERITS** -> advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RegularAchievement.getProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RegularAchievement.getConditionID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RegularAchievement.getChildsIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedShortDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getTheme (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setTheme (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCurrentValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconPosition (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconSizeMap (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIsTrophy (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIsTrophy (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconSizeMap (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedShortDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCurrentValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconPosition (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.getLogInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoaded (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement - **INHERITS** -> advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getChildsIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getFakeAchievementForStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.details_model.DetailsModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsProgressive (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsProgressive (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemIconName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsSingleStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsSingleStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemIconName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsResearchable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsResearchable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DogTagComponentsUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getCoupledDogTagTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packCoupledDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **INHERITS** -> advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getNextOrLastStageID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getOwnScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getFakeAchievementForStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setBubbles (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getBubbles (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getAnimation (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setAnimation (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BreadcrumbModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getAchievementId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setAchievementId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ProgressType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ProgressType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ProgressType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.profile_utils.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.achievements.profile_utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AchievementType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.AchievementType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.getProgressType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.getSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.setProgressType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.setSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewardsType (Runtime class dictionary)