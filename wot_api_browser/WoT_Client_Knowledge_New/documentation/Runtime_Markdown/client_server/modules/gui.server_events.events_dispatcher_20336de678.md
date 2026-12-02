# gui.server_events.events_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.events_dispatcher
- **Objects:** 269
- **Updated:** 2026-12-02 11:16:15

## Objects

### gui.server_events.events_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/events_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 101, 
  "attribute_names": [
    "BattlePassConsts", 
    "EVENT_BUS_SCOPE", 
    "EventNotificationCommand", 
    "GiveAwayRewardWindow", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IMarathonEventsController", 
    "INotificationWindowController", 
    "NotificationEvent", 
    "OPERATIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PersonalMissionsEvent", 
    "QUESTS_ALIASES", 
    "SFViewLoadParams", 
    "SystemMessages", 
    "TabId", 
    "TwitchRewardWindow", 
    "UserMissionsEvent", 
    "VIEW_ALIAS", 
    "WindowNotificationCommand", 
    "_EVENTS_REWARD_WINDOW", 
    "_PIGGY_BANK_EVENT_NAME", 
    "_showMissions", 
    "anniversary_helper", 
    "awards", 
    "canOpenPMPage", 
    "constants", 
    "dependency", 
    "events", 
    "events_helpers", 
    "first", 
    "g_eventBus", 
    "g_prbLoader", 
    "getBranchByOperationId", 
    "getLootboxesFromBonuses", 
    "getMissionInfoData", 
    "hideMissionDetails", 
    "hidePersonalMissionDetails", 
    "hideWebBrowserOverlay", 
    "ifPrbNavigationEnabled", 
    "isC11nQuest", 
    "parseEventID", 
    "recruit_helper", 
    "shared_events", 
    "showAchievementsAward", 
    "showActions", 
    "showBanWindow", 
    "showBattleMatters", 
    "showBattleMattersMainReward", 
    "showBattleMattersMainView", 
    "showBattleQuest", 
    "showBrowserOverlayView", 
    "showChallenges", 
    "showCurrencyReserveAwardWindow", 
    "showCustomizationQuest", 
    "showDailyQuests", 
    "showHiddenQuest", 
    "showMetaBonusOverlayView", 
    "showMission", 
    "showMissionAward", 
    "showMissionDetails", 
    "showMissions", 
    "showMissionsCategories", 
    "showMissionsElen", 
    "showMissionsForCurrentVehicle", 
    "showMissionsGrouped", 
    "showMissionsLiveOpsWebEvents", 
    "showMissionsMapboxProgression", 
    "showMissionsMarathon", 
    "showMotiveAward", 
    "showOperationUnlockedAward", 
    "showPQSeasonAwardsWindow", 
    "showPenaltyWindow", 
    "showPersonalMission", 
    "showPersonalMissionAward", 
    "showPersonalMissionAwards", 
    "showPersonalMissionBrowserView", 
    "showPersonalMissionChain", 
    "showPersonalMissionDetails", 
    "showPersonalMissionFirstEntryAwardView", 
    "showPersonalMissionMainWindow", 
    "showPersonalMissionOperationsPage", 
    "showPersonalMissionStartPage", 
    "showPersonalMissionsChain", 
    "showPersonalMissionsOperationAwardsScreen", 
    "showPersonalMissionsOperationsMap", 
    "showProgressiveItemsBrowserView", 
    "showProgressiveItemsView", 
    "showRecruitWindow", 
    "showSubscriptionScreen", 
    "showTankwomanAward", 
    "showWarningWindow", 
    "updatePersonalMissionAward"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.BattlePassConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.EventNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.GiveAwayRewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.server_events.events_dispatcher.GiveAwayRewardWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.GiveAwayRewardWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.server_events.events_dispatcher.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.server_events.events_dispatcher.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.events_dispatcher.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_dispatcher.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.IMarathonEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.NotificationEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_dispatcher.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.PersonalMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NEXT_QUEST_SELECTED", 
    "ON_AWARD_SCEEN_CLOSE", 
    "ON_AWARD_SCEEN_OPEN", 
    "ON_DETAILS_VIEW_CLOSE", 
    "ON_DETAILS_VIEW_OPEN", 
    "UPDATE_AWARD_SCREEN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_dispatcher.SFViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.TabId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.TabId"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.TwitchRewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.server_events.events_dispatcher.UserMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.server_events.events_dispatcher._PIGGY_BANK_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piggyBank

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher._showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.canOpenPMPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branchID=, operationID=, missionID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.getLootboxesFromBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.getMissionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.hideMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.hidePersonalMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.hideWebBrowserOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.ifPrbNavigationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.isC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.parseEventID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showAchievementsAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievements)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.events_dispatcher.showActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showBanWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showBattleMatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showBattleMattersMainReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showBattleMattersMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showBattleQuest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showChallenges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showCurrencyReserveAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.server_events.events_dispatcher.showCustomizationQuest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showHiddenQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest, eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMetaBonusOverlayView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showMission

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID, groupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsElen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventQuestsID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsForCurrentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsGrouped

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsLiveOpsWebEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsMapboxProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMissionsMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showMotiveAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showOperationUnlockedAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_dispatcher.showPQSeasonAwardsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questsType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showPenaltyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showPersonalMission

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionBrowserView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showPersonalMissionChain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionFirstEntryAwardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showPersonalMissionMainWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showPersonalMissionOperationsPage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_dispatcher.showPersonalMissionStartPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionsChain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionsOperationAwardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.server_events.events_dispatcher.showPersonalMissionsOperationsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_dispatcher.showProgressiveItemsBrowserView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showProgressiveItemsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemIntCD=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showRecruitWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showSubscriptionScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_dispatcher.showTankwomanAward

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_dispatcher.showWarningWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.server_events.events_dispatcher.updatePersonalMissionAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.events_dispatcher - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.server_events.events_dispatcher.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.NotificationEvent - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.server_events.events_dispatcher.PersonalMissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.server_events.events_dispatcher.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.start (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.init (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.update (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.events_dispatcher.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events.events_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.server_events.events_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.server_events.events_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- gui.server_events.events_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.server_events.events_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.server_events.events_dispatcher.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.buyItems (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.fini (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.createCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getStyles (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.init (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getPaints (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getItems (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.server_events.events_dispatcher.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ICustomizationService.sellItem (Runtime class dictionary)
- gui.server_events.events_dispatcher.GiveAwayRewardWindow - **INHERITS** -> gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.server_events.events_dispatcher.GiveAwayRewardWindow - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.GiveAwayRewardWindow._initialize (Runtime class dictionary)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.server_events.anniversary_helper (Runtime module namespace reference)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.server_events.awards (Runtime module namespace reference)
- gui.server_events.events_dispatcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.events_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.events_dispatcher.TwitchRewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.server_events.events_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IGuiLoader.init (Runtime class dictionary)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.server_events.events_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- gui.server_events.events_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.server_events.events_dispatcher - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.server_events.events_dispatcher.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.server_events.events_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.server_events.events_dispatcher.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.server_events.events_dispatcher.TabId - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.TabId._initialize (Runtime class dictionary)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.server_events.events_dispatcher.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.server_events.events_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.server_events.events_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.server_events.events_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.events_dispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.server_events.events_dispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.server_events.events_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.server_events.events_dispatcher.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.server_events.events_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- gui.server_events.events_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- gui.server_events.events_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.server_events.events_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- gui.server_events.events_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.server_events.events_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.server_events.events_dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_dispatcher - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)