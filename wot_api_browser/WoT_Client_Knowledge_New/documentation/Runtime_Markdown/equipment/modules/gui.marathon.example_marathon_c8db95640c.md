# gui.marathon.example_marathon

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon.example_marathon
- **Objects:** 97
- **Updated:** 2026-12-02 11:14:36

## Objects

### gui.marathon.example_marathon

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/example_marathon.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ExampleMarathon", 
    "ExampleMarathonEvent", 
    "MarathonEvent", 
    "MarathonEventContainer", 
    "QUESTS", 
    "R", 
    "marathonCreator"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.example_marathon.ExampleMarathon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_override"
  ], 
  "bases": [
    "gui.marathon.marathon_event_container.MarathonEventContainer"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.example_marathon.ExampleMarathon._override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.ExampleMarathon"
}

**Additional Topics:** User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "createMarathonWebHandlers", 
    "entryTooltip", 
    "finishedPostfix", 
    "grindPostfix", 
    "isNeedHandlingEscape", 
    "label", 
    "packagePrefix", 
    "packageTemplate", 
    "proPostfix", 
    "tabTooltip", 
    "tokenPrefix"
  ], 
  "bases": [
    "gui.marathon.marathon_event.MarathonEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.createMarathonWebHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.entryTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.finishedPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.grindPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.isNeedHandlingEscape

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.packagePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Resources and Configuration

### gui.marathon.example_marathon.ExampleMarathonEvent.packageTemplate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Resources and Configuration

### gui.marathon.example_marathon.ExampleMarathonEvent.proPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.tabTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.ExampleMarathonEvent.tokenPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__marathonFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__setScreenWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEvent._getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent._getRemainingRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent._getUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent._packRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.backBtnLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.checkForWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.marathon.example_marathon.MarathonEvent.getClosestStatusUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.example_marathon.MarathonEvent.getFinishSaleTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.example_marathon.MarathonEvent.getMarathonDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getMarathonFlagState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgressionDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.getMarathonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getMarathonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEvent.getMarathonStyleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.example_marathon.MarathonEvent.getPreviewBuyBtnData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.example_marathon.MarathonEvent.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEvent.getRewardsForQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getStyleQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEvent.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.getVehicleCrewReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.getVehiclePreviewTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### gui.marathon.example_marathon.MarathonEvent.hasIgbLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.icons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.isPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.isRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.prefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.remainingPackedRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.remainingRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.rewardPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.showFlagTooltipBottom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.showRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.showRewardVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEvent.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.tabTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.tooltips

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEvent.updateQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEvent.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.example_marathon.MarathonEvent.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "_override", 
    "getGroupStartFinishTime", 
    "getGroupTimeInterval", 
    "getQuestStartFinishTime", 
    "getQuestTimeInterval", 
    "getTimeFromGroupStart", 
    "setGroup", 
    "setPostRewardObtained", 
    "setQuest", 
    "setRewardObtained", 
    "setState", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer._override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer.getGroupStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer.getGroupTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer.getQuestStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEventContainer.getQuestTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEventContainer.getTimeFromGroupStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.MarathonEventContainer.setPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEventContainer.setQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests, currentStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.example_marathon.MarathonEventContainer.setRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.example_marathon.MarathonEventContainer.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.example_marathon.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.QUESTS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.QUESTS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.QUESTS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.QUESTS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.example_marathon.QUESTS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.marathon.example_marathon.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.marathon.example_marathon.marathonCreator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event=<class 'gui.marathon.marathon_event.MarathonEvent'>, resourceManager=<class 'gui.marathon.marathon_resource_manager.MarathonResourceManager'>)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.marathon.example_marathon.ExampleMarathonEvent - **INHERITS** -> gui.marathon.marathon_event.MarathonEvent (Runtime class __bases__)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.grindPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.ExampleMarathonEvent.createMarathonWebHandlers (Runtime class dictionary)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.tokenPrefix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.isNeedHandlingEscape (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.label (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.packageTemplate (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.finishedPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.entryTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.packagePrefix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.ExampleMarathonEvent.proPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathon - **INHERITS** -> gui.marathon.marathon_event_container.MarathonEventContainer (Runtime class __bases__)
- gui.marathon.example_marathon.ExampleMarathon - **DECLARES_METHOD** -> gui.marathon.example_marathon.ExampleMarathon._override (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.example_marathon.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.example_marathon.QUESTS - **DECLARES_METHOD** -> gui.marathon.example_marathon.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS - **DECLARES_METHOD** -> gui.marathon.example_marathon.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS - **DECLARES_METHOD** -> gui.marathon.example_marathon.QUESTS.getBonusName (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS - **DECLARES_METHOD** -> gui.marathon.example_marathon.QUESTS.getActionDescription (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS - **DECLARES_METHOD** -> gui.marathon.example_marathon.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.getGroupStartFinishTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.setGroup (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer._initialize (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.setRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.getTimeFromGroupStart (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer._override (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.setPostRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.getQuestTimeInterval (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.getQuestStartFinishTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.getGroupTimeInterval (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.setQuest (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.example_marathon.MarathonEventContainer.setState (Runtime class dictionary)