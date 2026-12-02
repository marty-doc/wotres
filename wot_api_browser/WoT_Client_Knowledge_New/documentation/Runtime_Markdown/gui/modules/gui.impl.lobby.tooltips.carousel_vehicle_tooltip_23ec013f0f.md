# gui.impl.lobby.tooltips.carousel_vehicle_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tooltips.carousel_vehicle_tooltip
- **Objects:** 238
- **Updated:** 2026-12-02 11:13:40

## Objects

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "CarouselVehicleTooltipModel", 
    "CarouselVehicleTooltipView", 
    "DynamicEconomicsPresenter", 
    "IBattlePassController", 
    "IItemsCache", 
    "IRestBonusController", 
    "IWotPlusController", 
    "MARK_ON_GUN_RECORD", 
    "PRE_QUEUE_RESTRICTION", 
    "R", 
    "ViewComponent", 
    "_logger", 
    "backport", 
    "createSimpleTooltip", 
    "dependency", 
    "fillIntsArray", 
    "fillVehicleMechanicsArray", 
    "getCurrentGrade", 
    "getCurrentProgress", 
    "getSupportedCurrentArenaBonusType", 
    "getTypeUserName", 
    "getUnsuitable2queueTooltip", 
    "getVehiclePrestige", 
    "isFreeXpReserveLimitReached", 
    "isMarkOfMasteryAchieved", 
    "logging", 
    "mapGradeIDToUI", 
    "math", 
    "prbEntityProperty", 
    "setCrewSlots", 
    "time_utils", 
    "toRomanRangeString", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "earnings", 
    "getBpEntityValid", 
    "getEarningsType", 
    "getMechanics", 
    "getMechanicsType", 
    "getServiceRecordsType", 
    "getStateLevel", 
    "getStatisticsType", 
    "getStatus", 
    "serviceRecords", 
    "setBpEntityValid", 
    "setMechanics", 
    "setStateLevel", 
    "setStatus", 
    "statistics"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.earnings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getEarningsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanicsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getServiceRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatisticsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.serviceRecords

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.statistics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CarouselVehicleTooltipView__getCurrentArenaBonusType", 
    "_CarouselVehicleTooltipView__prbEntity", 
    "_CarouselVehicleTooltipView__setEarnings", 
    "_CarouselVehicleTooltipView__setServiceRecords", 
    "_CarouselVehicleTooltipView__setStatistics", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battlePass", 
    "_getBpProgression", 
    "_getChildComponents", 
    "_getDailyXPFactor", 
    "_getIsBpEntityValid", 
    "_getVehicleStatus", 
    "_itemsCache", 
    "_onLoading", 
    "_restBonusCtrl", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, earningsModel, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serviceRecordsModel, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statisticsModel, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getBpProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.createSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.fillVehicleMechanicsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicsArray, vehicleItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getCurrentGrade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLvl, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getCurrentProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getSupportedCurrentArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getTypeUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehType, isElite)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getUnsuitable2queueTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parent, event, validationResult, resPath, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.isFreeXpReserveLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.isMarkOfMasteryAchieved

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (markOfMasterVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.mapGradeIDToUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gradeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.setCrewSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.serviceRecords (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getServiceRecordsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStateLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.statistics (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatisticsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.earnings (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getEarningsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getIsBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getVehicleStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getBpProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getDailyXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip - **IMPORTS** -> math (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)