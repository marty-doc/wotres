# gui.impl.lobby.personal_missions_30.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.personal_missions_30.main_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:54

## Objects

### gui.impl.lobby.personal_missions_30.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_missions_30/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 113, 
  "attribute_names": [
    "AdditionalMissionModel", 
    "AdditionalMissionType", 
    "AnimationState", 
    "AssemblingManager", 
    "AssemblingState", 
    "CachedBlur", 
    "Configs", 
    "DAILY_QUESTS_CONFIG", 
    "DetailModel", 
    "DetailStatus", 
    "GUI_ITEM_TYPE", 
    "IAchievements20EarningController", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IntroKeys", 
    "MAX_DETAIL_ID", 
    "MISSIONS_ROLES_TO_CATEGORIES", 
    "MainScreenState", 
    "MainView", 
    "MainViewModel", 
    "MainViewRewardModel", 
    "MissionCategory", 
    "MissionModel", 
    "MissionProgressTooltip", 
    "MissionStatus", 
    "MissionsCategoryTooltip", 
    "MissionsModel", 
    "MissionsState", 
    "NotificationPriorityLevel", 
    "OperationModel", 
    "OperationState", 
    "OperationStatus", 
    "PERSONAL_MISSIONS_CAMPAIGN_3_SPACE", 
    "PMActivateSeason", 
    "PMGetQuestRewards", 
    "PM_BRANCH", 
    "PM_OPERATION_POINTS_TOKEN", 
    "PM_SWITCHES", 
    "PersonalMission3", 
    "PersonalMission4", 
    "PersonalMissions3Window", 
    "ProgressionState", 
    "QuestModel", 
    "R", 
    "REWARDS_VIEW_TYPES", 
    "RewardsType", 
    "SelectOperationModel", 
    "SoundGroups", 
    "SoundsKeys", 
    "SystemMessages", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "checkPM4FirstEntrance", 
    "createBackportTooltipDecorator", 
    "decorators", 
    "dependency", 
    "fillVehicleInfo", 
    "first", 
    "getBonusPacker", 
    "getBranchSortedPmOperations", 
    "getBranchesSortedPmOperations", 
    "getCheckedPMPointsKey", 
    "getCurrentOperationLastInstalledDetail", 
    "getDetailNameByToken", 
    "getDetailedOperationStatus", 
    "getLobbyStateMachine", 
    "getMainRewardInfo", 
    "getMissionConfigData", 
    "getOperationBannerState", 
    "getOperationStatus", 
    "getPMInstalledVehDetails", 
    "getPersonalMissionData", 
    "getQuestsByOperationsChains", 
    "getRegularQuestsPMPoints", 
    "getStageNumberByDetailId", 
    "getVehicleCDForStyle", 
    "getVehicleDetails", 
    "hasAssemblingVideo", 
    "isDailyQuestsEnable", 
    "isIntroShown", 
    "isVehDetailInstalled", 
    "isWeeklyQuestsEnable", 
    "listvalues", 
    "packMissionsBonusModelAndTooltipData", 
    "partial", 
    "pm_cache", 
    "quests_proc", 
    "setPMInstalledVehDetails", 
    "setPersonalMissionData", 
    "showHangar", 
    "showMissions", 
    "showPMAdvancedRewardsWindow", 
    "showRewardVehicleInHangar", 
    "showStageAssemblingVideo", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "showWithoutAwardListOperationIntroWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.AnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "ASSEMBLING", 
    "CONTINUE_BACK", 
    "CONTINUE_CLAIM_DETAIL", 
    "CONTINUE_DETAIL_INFO", 
    "IDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.AnimationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.AnimationState"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.AssemblingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "_onExited", 
    "getBackNavigationDescription", 
    "goTo"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.AssemblingState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.AssemblingState"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.IntroKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OPERATION_INTRO_VIEW", 
    "PM3_MAIN_INTRO_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.IntroKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.IntroKeys"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MAX_DETAIL_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__achievementsController", 
    "_MainView__changeMissionsCategory", 
    "_MainView__claimReward", 
    "_MainView__customization", 
    "_MainView__eventsCache", 
    "_MainView__fillActualMissionsModel", 
    "_MainView__fillAdditionalMissionsModel", 
    "_MainView__fillBannerModel", 
    "_MainView__fillDetails", 
    "_MainView__fillMainRewards", 
    "_MainView__fillMenuItems", 
    "_MainView__fillMissionModel", 
    "_MainView__fillOperationModel", 
    "_MainView__fillOperationPoints", 
    "_MainView__fillOperationStatusModel", 
    "_MainView__fillRewardTankModel", 
    "_MainView__fillRewards", 
    "_MainView__getCheckedPmPointsData", 
    "_MainView__getDetailStatus", 
    "_MainView__getOperationFromModel", 
    "_MainView__itemsCache", 
    "_MainView__lobbyContext", 
    "_MainView__onAdditionalMissionShow", 
    "_MainView__onBack", 
    "_MainView__onClaimDetail", 
    "_MainView__onCommonSync", 
    "_MainView__onDetailInfo", 
    "_MainView__onGoToAssembling", 
    "_MainView__onItemsSyncCompleted", 
    "_MainView__onMissionShow", 
    "_MainView__onOperationStatusButtonClick", 
    "_MainView__onPmEventsSync", 
    "_MainView__onPmItemsSync", 
    "_MainView__onSelectOperation", 
    "_MainView__onServerSettingsChanged", 
    "_MainView__onSettingsChanged", 
    "_MainView__onVehiclePreview", 
    "_MainView__processOperation", 
    "_MainView__pushDetailMessage", 
    "_MainView__setAllOperationsUpdateStatus", 
    "_MainView__setCheckedPMPointsData", 
    "_MainView__setFreeCamera", 
    "_MainView__settingsCore", 
    "_MainView__showDetailVideo", 
    "_MainView__showOperationVehicleVideo", 
    "_MainView__showRewardVehicle", 
    "_MainView__showStylePreview", 
    "_MainView__showVehicleInHangar", 
    "_MainView__switchCampaign", 
    "_MainView__updateAllMissions", 
    "_MainView__updateAnimationState", 
    "_MainView__updateMissions", 
    "_MainView__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onFocus", 
    "_onLoading", 
    "_onShown", 
    "createToolTip", 
    "createToolTipContent", 
    "getBranchID", 
    "getBranchName", 
    "getMainScreenState", 
    "getOperationID", 
    "getTooltipData", 
    "isCurrentOperationFullCompleted", 
    "setAnimationState", 
    "setAssemblingState", 
    "setCameraFlightInProgress", 
    "setMissionViewCategory", 
    "setMissionsState", 
    "setProgressionState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__changeMissionsCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillActualMissionsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillAdditionalMissionsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillBannerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bannerModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainViewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionModel, mission, missionIndex, maxMissionNumber, bonusPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationModel, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationStatusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillRewardTankModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainViewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsModel, bonuses, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getCheckedPmPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pmPointsTotal, pmPointsMax)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getDetailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minDetailPoints, maxDetailPoints, totalPoints, isInstalled, operation, detailIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getOperationFromModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onAdditionalMissionShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onClaimDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onCommonSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onDetailInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onGoToAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onMissionShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onOperationStatusButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onPmEventsSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onPmItemsSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onSelectOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onVehiclePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__processOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__pushDetailMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setAllOperationsUpdateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setCheckedPMPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setFreeCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showDetailVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showOperationVehicleVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__switchCampaign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateAllMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.getBranchName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.getMainScreenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

### gui.impl.lobby.personal_missions_30.main_view.MainView.getOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.isCurrentOperationFullCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainView.setAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.setAssemblingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.setCameraFlightInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.setMissionViewCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.setMissionsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainView.setProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ANIMATION_STATE", 
    "DETAIL_ID", 
    "OPERATION_ID", 
    "_initialize", 
    "banner", 
    "getActiveOperationId", 
    "getAnimationState", 
    "getBannerType", 
    "getCameraFlightInProgress", 
    "getCampaignName", 
    "getMainScreenState", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getMissionsModelType", 
    "getOperations", 
    "getOperationsType", 
    "getStatusType", 
    "getVehicleType", 
    "missionsModel", 
    "onAdditionalMission", 
    "onBack", 
    "onClaimDetail", 
    "onDetailInfo", 
    "onMission", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onOperationStatusButtonClick", 
    "onSwitchOperation", 
    "onVehiclePreview", 
    "setActiveOperationId", 
    "setAnimationState", 
    "setCameraFlightInProgress", 
    "setCampaignName", 
    "setFreeCamera", 
    "setMainScreenState", 
    "setMenuItems", 
    "setOperations", 
    "showDetailVideo", 
    "showOperationVehicleVideo", 
    "showStylePreview", 
    "showVehicleInHangar", 
    "status", 
    "updateAnimationState", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.banner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getActiveOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getBannerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getCameraFlightInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMainScreenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMissionsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getOperationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.missionsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setActiveOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setCameraFlightInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setMainScreenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MainViewModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getAllQuestsRequired", 
    "getCurrentMissionNumber", 
    "getCurrentProgressValue", 
    "getMaxMissions", 
    "getMaxProgressValue", 
    "getMissionCategory", 
    "getMissionStatus", 
    "getOperationId", 
    "getQuests", 
    "getQuestsType", 
    "getRewards", 
    "getRewardsType", 
    "setAllQuestsRequired", 
    "setCurrentMissionNumber", 
    "setCurrentProgressValue", 
    "setMaxMissions", 
    "setMaxProgressValue", 
    "setMissionCategory", 
    "setMissionStatus", 
    "setOperationId", 
    "setQuests", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getAllQuestsRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getCurrentMissionNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMaxMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMaxProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMissionCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMissionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setAllQuestsRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setCurrentMissionNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMaxMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMaxProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMissionCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMissionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MissionsCategoryTooltip__eventsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getMaxRequiredVehicle", 
    "getMinRequiredVehicle", 
    "getMissionsCategorizations", 
    "getMissionsCategorizationsType", 
    "getOperationId", 
    "getOperationName", 
    "setMaxRequiredVehicle", 
    "setMinRequiredVehicle", 
    "setMissionsCategorizations", 
    "setOperationId", 
    "setOperationName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMaxRequiredVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMinRequiredVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMissionsCategorizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMissionsCategorizationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMaxRequiredVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMinRequiredVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMissionsCategorizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.MissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalMissions", 
    "getAdditionalMissionsType", 
    "getDeltaFrom", 
    "getDetails", 
    "getDetailsType", 
    "getMaxValue", 
    "getMissions", 
    "getMissionsType", 
    "getOperationId", 
    "getOperationState", 
    "getRewards", 
    "getRewardsType", 
    "getValue", 
    "getVehicleInHangar", 
    "setAdditionalMissions", 
    "setDeltaFrom", 
    "setDetails", 
    "setMaxValue", 
    "setMissions", 
    "setOperationId", 
    "setOperationState", 
    "setRewards", 
    "setValue", 
    "setVehicleInHangar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getAdditionalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getAdditionalMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDeltaFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.getVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setAdditionalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setDeltaFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationModel.setVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.personal_missions_30.main_view.OperationStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "CAMPAIGN_FINISHED", 
    "COMPLETED", 
    "NEXT_OPERATION_AVAILABLE", 
    "NOT_ALL_COMPLETED", 
    "NOT_ALL_COMPLETED_WITH_HONOR", 
    "PAUSED", 
    "PRECEDING_OPERATION_NOT_COMPLETED", 
    "REQUIRES_VEHICLE", 
    "VEHICLE_IS_IN_BATTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.OperationStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.OperationStatus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.PM_OPERATION_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s:%s:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.PersonalMission3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.PersonalMission4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CHECKED_PM4_POINTS", 
    "INTRO_OP_11", 
    "OPERATION_SHOWN", 
    "PART_NO", 
    "PM_BANNER_ANIMATION_KEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.PersonalMissions3Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TRANSPARENT_BACKGROUND_ALPHA"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getActive", 
    "getCompleted", 
    "getOperationIcon", 
    "getOperationId", 
    "getOperationName", 
    "getState", 
    "setActive", 
    "setCompleted", 
    "setOperationIcon", 
    "setOperationId", 
    "setOperationName", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.main_view.WindowImpl"
}

### gui.impl.lobby.personal_missions_30.main_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.checkPM4FirstEntrance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model

### gui.impl.lobby.personal_missions_30.main_view.getOperationBannerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.getOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.getPMInstalledVehDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.getVehicleDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.main_view.isVehDetailInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lastInstalledDetail, detail)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.isWeeklyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.main_view.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.pm_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_PQCache__tileIDchainIDToInitialPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__questUniqueIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__potapovQuestIDToQuestType", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToFinalPotapovQuestID", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.setPMInstalledVehDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.main_view.showRewardVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.main_view.showWithoutAwardListOperationIntroWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMinRequiredVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMissionsCategorizationsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMinRequiredVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMissionsCategorizations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMaxRequiredVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.setMaxRequiredVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsModel.getMissionsCategorizations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onPmEventsSync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showDetailVideo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onDetailInfo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__pushDetailMessage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.getBranchID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setCameraFlightInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateAnimationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setMissionViewCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setAnimationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillBannerModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillDetails (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._onShown (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__processOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setAssemblingState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._onFocus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setCheckedPMPointsData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationPoints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMenuItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__claimReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.isCurrentOperationFullCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onClaimDetail (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onCommonSync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showRewardVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillRewardTankModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationStatusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getCheckedPmPointsData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateAllMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showStylePreview (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getOperationFromModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onOperationStatusButtonClick (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setFreeCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.getOperationID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__switchCampaign (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__getDetailStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__setAllOperationsUpdateStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.getMainScreenState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onBack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onPmItemsSync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillActualMissionsModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMainRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setProgressionState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.setMissionsState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onSelectOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onAdditionalMissionShow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onItemsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showOperationVehicleVideo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillMissionModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onMissionShow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onVehiclePreview (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__changeMissionsCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView.getBranchName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__showVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillAdditionalMissionsModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__fillOperationModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainView._MainView__onGoToAssembling (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IntroKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.IntroKeys - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IntroKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PersonalMission4 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.PersonalMissions3Window - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.PersonalMission3 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController.pause (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IAchievements20EarningController.resume (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AnimationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.AnimationState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AnimationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setAdditionalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setOperationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getOperationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setMaxValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setDetails (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setDeltaFrom (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDetailsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDetails (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getDeltaFrom (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMissionsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.setVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getAdditionalMissionsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getMaxValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getAdditionalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getActive (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setActive (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.setOperationIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.SelectOperationModel.getOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **EXPOSES_RUNTIME_INSTANCE** -> personal_missions.PMCache (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMissionStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMaxProgressValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMissionStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMaxProgressValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getCurrentProgressValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getCurrentMissionNumber (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMaxMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMaxMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setMissionCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setCurrentMissionNumber (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getAllQuestsRequired (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setAllQuestsRequired (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getMissionCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.setCurrentProgressValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MissionsCategoryTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.status (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getCampaignName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getOperationsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMainScreenState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getBannerType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setActiveOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getActiveOperationId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setCampaignName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getCameraFlightInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.banner (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getStatusType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.missionsModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setCameraFlightInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMissionsModelType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setOperations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getOperations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setMainScreenState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.setAnimationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getAnimationState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.OperationStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.OperationStatus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionStatus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.RewardsType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.RewardsType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.RewardsType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionProgressTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionProgressTooltip - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionProgressTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionProgressTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.MissionProgressTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.MissionCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.switchCameraToFreeFarPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.deactivateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.startTopCameraAnimation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__activateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__getVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__getStageAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.onFocus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.switchCameraToMainPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__activateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__deactivateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__deactivateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.switchCameraToFreePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.deactivate (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.isRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__deactivateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.isSwitchingToTopCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.changeVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.setHangarProgressionStateOff (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.switchCameraToTopPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.isVehicleGOForOperationReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.assembleObtainedStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__setAndActivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.getHangarOperationsManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.activateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__activateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.getCameraEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__getStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.switchCameraToStagePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.deactivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__onAnimationFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.setRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__onVideoFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.assembleStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__notifyCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.getCameraManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__activateStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager._AssemblingManager__activateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.setHangarProgressionStateOn (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AssemblingManager.isSwitchingToFreeFarCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.OperationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.OperationState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.OperationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.getMaxPoints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.getCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.getType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.setCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.getIsProgressHidden (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.setIsProgressHidden (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.setType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.AdditionalMissionModel.setMaxPoints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.SoundsKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainScreenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainScreenState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainScreenState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.Configs - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.ProgressionState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.setSummary (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.getQuestType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.getQuestCondition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.setQuestType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.setQuestCondition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.getId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.getSummary (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel.setId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.QuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MissionsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.main_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards._successHandler (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards._request (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards._getMessagePrefix (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMGetQuestRewards._errorHandler (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.setRewardsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.setItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.getTasksNumber (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.setCompletedTasks (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.setTasksNumber (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.getCompletedTasks (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.MainViewRewardModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.DetailStatus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.getEarnedPoint (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.setMaxPoint (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.getId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.getHasAssemblingVideo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.setEarnedPoint (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.setId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.setHasAssemblingVideo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.DetailModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.DetailModel.getMaxPoint (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason - **INHERITS** -> gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason._successHandler (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason._request (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason._getMessagePrefix (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.main_view.PMActivateSeason._errorHandler (Runtime class dictionary)