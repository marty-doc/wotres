# gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab
- **Objects:** 226
- **Updated:** 2026-12-02 11:13:56

## Objects

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AttachmentsPreviewFeature", 
    "ChallengeDifficulties", 
    "ChallengeMainRewardTypes", 
    "ChallengeMissions", 
    "ChallengeMissionsTab", 
    "ChallengesMissions", 
    "ChallengesPack", 
    "ChallengesRestartTooltip", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IChallengesController", 
    "ICustomizationService", 
    "IItemsCache", 
    "Money", 
    "R", 
    "UpdateChildrenMixin", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "findFirst", 
    "first", 
    "getPurchaseGoldForCredits", 
    "getSettings", 
    "getSuitableVehicles", 
    "getVehicleCDForStyle", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "setSettings", 
    "setVisitedChallenge", 
    "showAttachmentsSetPreview", 
    "showBuyGoldForBundle", 
    "showExchangeCurrencyWindowModal", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "typing", 
    "updateChallengeModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTION_ACTIVATE", 
    "ACTION_RESTART", 
    "ACTION_SURRENDER", 
    "_initialize", 
    "getActiveChallengeID", 
    "getChallengesPacks", 
    "getChallengesPacksType", 
    "getEnabled", 
    "getIsSuitableVehicles", 
    "getSelectedChallengeExpireTime", 
    "getSelectedChallengeID", 
    "onAction", 
    "onSelectChallenge", 
    "openPreview", 
    "setActiveChallengeID", 
    "setChallengesPacks", 
    "setEnabled", 
    "setIsSuitableVehicles", 
    "setSelectedChallengeExpireTime", 
    "setSelectedChallengeID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_ChallengeMissionsTab__challenges", 
    "_ChallengeMissionsTab__chooseSelectedChallenge", 
    "_ChallengeMissionsTab__customizationService", 
    "_ChallengeMissionsTab__getAvailability", 
    "_ChallengeMissionsTab__getAvailableChallengesIDs", 
    "_ChallengeMissionsTab__itemsCache", 
    "_ChallengeMissionsTab__onAction", 
    "_ChallengeMissionsTab__onMoneyUpdated", 
    "_ChallengeMissionsTab__onSelectedChallengeChanged", 
    "_ChallengeMissionsTab__onSettingsChanged", 
    "_ChallengeMissionsTab__onVehiclesSyncCompleted", 
    "_ChallengeMissionsTab__openPreview", 
    "_ChallengeMissionsTab__setVisitedChallenge", 
    "_ChallengeMissionsTab__updateChallengePack", 
    "_ChallengeMissionsTab__updateChallenges", 
    "_ChallengeMissionsTab__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "selectedChallenge", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getChallenges", 
    "getChallengesType", 
    "getComplexity", 
    "setChallenges", 
    "setComplexity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Graphics and Rendering

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.R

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getPurchaseGoldForCredits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setVisitedChallenge

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showAttachmentsSetPreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showBuyGoldForBundle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showExchangeCurrencyWindowModal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.updateChallengeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType (Runtime class dictionary)