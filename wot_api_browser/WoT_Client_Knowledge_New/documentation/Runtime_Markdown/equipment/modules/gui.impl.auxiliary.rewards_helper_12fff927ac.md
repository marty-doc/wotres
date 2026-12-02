# gui.impl.auxiliary.rewards_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.auxiliary.rewards_helper
- **Objects:** 350
- **Updated:** 2026-12-02 11:06:02

## Objects

### gui.impl.auxiliary.rewards_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/auxiliary/rewards_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 132, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BLUEPRINTS_CONGRAT_TYPES", 
    "BlueprintBonusTypes", 
    "BlueprintFinalFragmentModelPresenter", 
    "BlueprintFinalFragmentRendererModel", 
    "BlueprintFragmentRendererModel", 
    "BlueprintFragmentRewardPresenter", 
    "BlueprintTypes", 
    "BlueprintsBonusSubtypes", 
    "BonusNameQuestsBonusComposer", 
    "CompensationModelPresenter", 
    "CompensationTooltipContent", 
    "CongratsViewModel", 
    "CrewBonusTypes", 
    "CrewBookModelPresenter", 
    "CrewBookRendererModel", 
    "CrewSkinsCompensationModelPresenter", 
    "CrewSkinsCompensationTooltipContent", 
    "Currency", 
    "DEF_COMPENSATION_PRESENTERS", 
    "DEF_MODEL_PRESENTERS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LootAnimatedRendererModel", 
    "LootBoxBonusComposer", 
    "LootBoxCompensationTooltipModel", 
    "LootBoxCompensationTooltipTypes", 
    "LootBoxVehicleCompensationTooltipModel", 
    "LootCompensationRendererModel", 
    "LootCongratsTypes", 
    "LootConversionRendererModel", 
    "LootDefRendererModel", 
    "LootRendererTypes", 
    "LootRewardAnimatedModelPresenter", 
    "LootRewardConversionModelPresenter", 
    "LootRewardDefModelPresenter", 
    "LootVehicleCompensationRendererModel", 
    "LootVehicleRendererModel", 
    "LootVehicleRewardPresenter", 
    "Money", 
    "NEW_STYLE_FORMATTED_BONUSES", 
    "PREMIUM_ENTITLEMENTS", 
    "ProgressiveRewardStepModel", 
    "R", 
    "RANKED_MODEL_PRESENTERS", 
    "REQ_CRITERIA", 
    "ROYALE_POSTBATTLE_REWARDS_COUNT", 
    "STORE_CONSTANTS", 
    "STYLES_TAGS", 
    "SeniorityAwards", 
    "TMAN_TOKENS", 
    "TOOLTIPS", 
    "VIDEO_TAGS", 
    "Vehicle", 
    "VehicleCompensationModelPresenter", 
    "VehicleCompensationTooltipContent", 
    "ViewFlags", 
    "ZERO_MONEY", 
    "_BONUSES_ORDER", 
    "_COMPENSATION_TOOLTIP_CONTENT_CLASSES", 
    "_COMPENSATION_TOOLTIP_CONTENT_RES_IDS", 
    "_DEFAULT_ALIGN", 
    "_DEFAULT_DISPLAYED_AWARDS_COUNT", 
    "_DEF_CONGRATS_VALIDATORS", 
    "_DEF_MODEL_PRESENTER", 
    "_MAX_PROBABILITY", 
    "_MIN_PROBABILITY", 
    "_MIN_VEHICLE_LVL_BLUEPRINT_AWARD", 
    "_checkAndFillBlueprints", 
    "_fillCrewBookCongratsModel", 
    "_fillVehicleBlueprintCongratsModel", 
    "_getCompensationMoney", 
    "_getProgressiveSteps", 
    "_getProgressiveStepsVO", 
    "_getStyleCDByVehCD", 
    "_getVehicleFromReward", 
    "_getVehiclesWithStyle", 
    "_hasSpecialTag", 
    "_isSpecialStyle", 
    "_isVideoVehicle", 
    "_keySortOrder", 
    "_logger", 
    "_packBlueprints", 
    "absolute_import", 
    "backport", 
    "checkAndFillCustomizations", 
    "checkAndFillItems", 
    "checkAndFillTokens", 
    "checkAndFillVehicles", 
    "dependency", 
    "fillStepsModel", 
    "first", 
    "formatEliteVehicle", 
    "getCrewSkinIconBig", 
    "getLastCongratsIndex", 
    "getLootboxesAwardsPacker", 
    "getNonQuestBonuses", 
    "getPackRentVehiclesAwardPacker", 
    "getProgressiveRewardBonuses", 
    "getProgressiveRewardVO", 
    "getRecruitInfo", 
    "getRewardRendererModelPresenter", 
    "getRewardTooltipContent", 
    "getRewardsBonuses", 
    "getRoyaleAwardsPacker", 
    "getRoyaleBonuses", 
    "getRoyaleBonusesFromDict", 
    "getSeniorityAwardsBonusPacker", 
    "getSeniorityAwardsBonuses", 
    "getSeniorityAwardsVehicles", 
    "getUniqueBlueprints", 
    "getVehicleStrID", 
    "int2roman", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "localizedFullName", 
    "logging", 
    "makeTooltip", 
    "namedtuple", 
    "prConst", 
    "preparationRewardsCurrency", 
    "range", 
    "splitPremiumDays", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintBonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BlueprintFinalFragmentModelPresenter__itemsCache", 
    "_BlueprintFinalFragmentModelPresenter__vehicle", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._setReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reward, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Security and Validation

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.congratsViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.getCongratsViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.congratsViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.getCongratsViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BlueprintFragmentRewardPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "_vehicle", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** Graphics and Rendering, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._setReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reward, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation

### gui.impl.auxiliary.rewards_helper.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PackRentVehiclesAwardComposer"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationTooltipContent"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ADVANCED_SHINE_BLUE", 
    "ADVANCED_SHINE_ORANGE", 
    "SHINE_BLUE_ALIAS", 
    "SHINE_ORANGE_ALIAS", 
    "_initialize", 
    "getAdvancedShineName", 
    "getCongratsSourceId", 
    "getCongratsType", 
    "getShineSwfAlias", 
    "getShowCongrats", 
    "getVehicleImage", 
    "getVehicleIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setAdvancedShineName", 
    "setCongratsSourceId", 
    "setCongratsType", 
    "setShineSwfAlias", 
    "setShowCongrats", 
    "setVehicleImage", 
    "setVehicleIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getAdvancedShineName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsSourceId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShineSwfAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShowCongrats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setAdvancedShineName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsSourceId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShineSwfAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShowCongrats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.CrewBonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CREW_BOOK_BONUSES", 
    "CREW_SKIN_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CrewBookModelPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reward, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.congratsViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.getCongratsViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MC_ANIMATION", 
    "SWF_ANIMATION", 
    "_initialize", 
    "getAnimation", 
    "getAnimationSound", 
    "getAnimationType", 
    "setAnimation", 
    "setAnimationSound", 
    "setAnimationType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Sound and Audio, Battle Modes and Scenarios

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Sound and Audio, Battle Modes and Scenarios

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

**Additional Topics:** Graphics and Rendering, Animation, Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getVisibleFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.BonusNameQuestsBonusComposer"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer.getVisibleFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getLabelAfter", 
    "getLabelBefore", 
    "getTooltipType", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setLabelAfter", 
    "setLabelBefore", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "CREW_SKINS", 
    "VEHICLE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getIconFrom", 
    "getLabelAfter", 
    "getLabelAlignAfter", 
    "getLabelBefore", 
    "getLabelBeforeStr", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setIconFrom", 
    "setLabelAfter", 
    "setLabelAlignAfter", 
    "setLabelBefore", 
    "setLabelBeforeStr"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAlignAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBeforeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAlignAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBeforeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCongratsTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CONGRAT_TYPE_BLUEPRINT", 
    "CONGRAT_TYPE_BLUEPRINT_PART", 
    "CONGRAT_TYPE_STYLE", 
    "CONGRAT_TYPE_TANKMAN", 
    "CONGRAT_TYPE_VEHICLE", 
    "INIT_CONGRAT_TYPE_AC_EMAIL_CONFIRMATION", 
    "INIT_CONGRAT_TYPE_BATTLE_PASS", 
    "INIT_CONGRAT_TYPE_CREW_BOOKS", 
    "INIT_CONGRAT_TYPE_EPIC_REWARDS", 
    "INIT_CONGRAT_TYPE_PROGRESSIVE_REWARDS", 
    "INIT_CONGRAT_TYPE_USUAL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootCongratsTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCongratsTypes"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIconFrom", 
    "setIconFrom"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.getIconFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.setIconFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getHasCompensation", 
    "getHighlightType", 
    "getIcon", 
    "getIsEnabled", 
    "getIsEpic", 
    "getIsSmall", 
    "getLabelAlign", 
    "getLabelStr", 
    "getOverlayType", 
    "getRendererType", 
    "getRewardName", 
    "getSpecialAlias", 
    "getTooltipId", 
    "setHasCompensation", 
    "setHighlightType", 
    "setIcon", 
    "setIsEnabled", 
    "setIsEpic", 
    "setIsSmall", 
    "setLabelAlign", 
    "setLabelStr", 
    "setOverlayType", 
    "setRendererType", 
    "setRewardName", 
    "setSpecialAlias", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHasCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRewardName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHasCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRewardName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRendererTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ANIMATED", 
    "BLUEPRINT_FINAL_FRAGMENT", 
    "COMPENSATION", 
    "CONVERSION", 
    "CREWSKINS_COMPENSATION", 
    "CREW_BOOK", 
    "DEF", 
    "VEHICLE", 
    "VEHICLE_COMPENSATION", 
    "VEHICLE_COMPENSATION_WITHOUT_ANIMATION", 
    "VEHICLE_VIDEO", 
    "VIDEO", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Graphics and Rendering, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRendererTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRendererTypes"
}

**Additional Topics:** Graphics and Rendering, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LootRewardConversionModelPresenter__iconFrom", 
    "_createModel", 
    "_formatModel", 
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "_reward", 
    "_setReward", 
    "getModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._setReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter.getModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_compensation_renderer_model.LootCompensationRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.congratsViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.getCongratsViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

**Additional Topics:** User Interface, Graphics and Rendering, Battle Modes and Scenarios, Progression and Economy

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LootVehicleRewardPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "_vehicle"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

**Additional Topics:** Graphics and Rendering, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._setReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.PREMIUM_ENTITLEMENTS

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

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "PR_STATE_NOT_RECEIVED", 
    "PR_STATE_OPENED", 
    "PR_STATE_PROB_MAX", 
    "PR_STATE_PROB_MED", 
    "PR_STATE_PROB_MIN", 
    "PR_STATE_RECEIVED", 
    "PR_TYPE_BIG", 
    "PR_TYPE_BIG_HIDDEN", 
    "PR_TYPE_SMALL", 
    "PR_TYPE_SMALL_HIDDEN", 
    "_initialize", 
    "getHasPreviousStep", 
    "getRewardType", 
    "getStepState", 
    "setHasPreviousStep", 
    "setRewardType", 
    "setStepState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.ROYALE_POSTBATTLE_REWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SeniorityAwards(bonuses, currencies)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "currencies"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SeniorityAwards object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SeniorityAwards object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.SeniorityAwards.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TMAN_TOKENS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tmanToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._formatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, ttId, showCongrats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._getRendererType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ViewFlags"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._DEFAULT_ALIGN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

center

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._DEFAULT_DISPLAYED_AWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._MAX_PROBABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._MIN_PROBABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._checkAndFillBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (blueprintsList, alwaysVisibleBonuses, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._fillCrewBookCongratsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, congratsType, showCongrats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._fillVehicleBlueprintCongratsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, model, itemsCache, congratsType, showCongrats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper._getCompensationMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._getProgressiveSteps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._getProgressiveStepsVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._getStyleCDByVehCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._getVehicleFromReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reward)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper._getVehiclesWithStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper._hasSpecialTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._isSpecialStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._isVideoVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper._keySortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.impl.auxiliary.rewards_helper._packBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.checkAndFillCustomizations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, alwaysVisibleBonuses, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.auxiliary.rewards_helper.checkAndFillItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsList, alwaysVisibleBonuses, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.checkAndFillTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, alwaysVisibleBonuses, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.checkAndFillVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, alwaysVisibleBonuses, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.fillStepsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentStep, probability, maxSteps, hasCompleted, stepsModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getCrewSkinIconBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getLastCongratsIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, rewardType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getPackRentVehiclesAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.getProgressiveRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRewardRendererModelPresenter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRewardTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRewardsBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRoyaleBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getRoyaleBonusesFromDict

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsVehicles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.getUniqueBlueprints

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.getVehicleStrID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.auxiliary.rewards_helper.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.prConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "REWARD_TYPES", 
    "REWARD_TYPE_BIG", 
    "REWARD_TYPE_BIG_HIDDEN", 
    "REWARD_TYPE_SMALL", 
    "REWARD_TYPE_SMALL_HIDDEN", 
    "STATES", 
    "STATE_NOT_RECEIVED", 
    "STATE_OPENED", 
    "STATE_PROB_MAX", 
    "STATE_PROB_MED", 
    "STATE_PROB_MIN", 
    "STATE_RECEIVED", 
    "WIDGET_LAYOUT", 
    "WIDGET_LAYOUT_H", 
    "WIDGET_LAYOUT_V"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.auxiliary.rewards_helper.splitPremiumDays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (days)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

## Relationships

- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.CompensationModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationSound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationSound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.CompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.ViewFlags - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.auxiliary.rewards_helper.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.SeniorityAwards.currencies (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.SeniorityAwards._make (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.SeniorityAwards._replace (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.SeniorityAwards.bonuses (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.SeniorityAwards._asdict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent - **INHERITS** -> gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.getIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.setIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootConversionRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.prConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PackRentVehiclesAwardComposer (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter.getModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBeforeStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBeforeStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAlignAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAlignAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.BonusNameQuestsBonusComposer (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer.getVisibleFormattedBonuses (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRendererTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRendererTypes - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRendererTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.CrewBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHasCompensation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHasCompensation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getOverlayType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getTooltipId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRewardName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelAlign (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setOverlayType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHighlightType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRewardName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getSpecialAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEpic (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsSmall (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHighlightType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIcon (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsSmall (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setSpecialAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setTooltipId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelAlign (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIcon (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEpic (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleImage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShineSwfAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getAdvancedShineName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsSourceId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShowCongrats (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsSourceId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShowCongrats (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShineSwfAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleImage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setAdvancedShineName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.LootCongratsTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootCongratsTypes - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootCongratsTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.CompensationModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_view.loot_compensation_renderer_model.LootCompensationRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setRewardType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getRewardType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getHasPreviousStep (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setHasPreviousStep (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setStepState (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getStepState (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.gold (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getShortage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.replace (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money._setValue (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.apply (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.eventCoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.equipCoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.iterallitems (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getNegative (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.hasMoney (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.get (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.bpcoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.replaceAll (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.iteritems (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.copy (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.crystal (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getPositive (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toAbs (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getCurrency (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.isDefined (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.makeMoney (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.isCompound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money._Money__convert (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.isSet (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.currencies (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.exchange (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.makeFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money._copy (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toNonNegative (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toDictsList (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toSignDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.Money.credits (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.items (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.toDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Money.getSignValue (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.range.count (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.range.index (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.range.stop (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.range.start (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.range.step (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.range._newrange__getitem_slice (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent - **INHERITS** -> gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent - **DECLARES_PROPERTY** -> gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter - **INHERITS** -> gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter - **DECLARES_METHOD** -> gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)