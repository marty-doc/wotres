# holiday_ops.messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.messenger
- **Objects:** 111
- **Updated:** 2026-12-02 11:19:47

## Objects

### holiday_ops.messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/messenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ChallengeProgressionRewardFormatter", 
    "HOBattleResultsFormatter", 
    "HOCelebrityGuestQuestRewardFormatter", 
    "HOCollectingFormatter", 
    "HOCollectionRewardFormatter", 
    "HOCurrencyFinancialOperationFormatter", 
    "HOErrorNotificationFormatter", 
    "HOEventFormatter", 
    "HOInvoiceReceivedFormatter", 
    "HOLevelUpRewardFormatter", 
    "HOLootBoxSystemAchievesFormatter", 
    "HOPiggyBankRewardFormatter", 
    "HOResourcesConvertedFormatter", 
    "HOSackBoughtFormatter", 
    "HOTokenQuestsFormatter", 
    "IHolidayOpsController", 
    "MasteryPurchasedFormatter", 
    "NewYearLootBoxes", 
    "SackBundleRewardsFormatter", 
    "_MSG", 
    "_SM_TYPE", 
    "_isHOLootBoxEvent", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "m_constants", 
    "registerHOFormatters", 
    "registerLootBoxSystemFormatter", 
    "registerMessengerClientFormatter", 
    "registerMessengerServerFormatter", 
    "registerTokenQuestsSubFormatters"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.ChallengeProgressionRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengeProgressionRewardFormatter__MARATHON_MASTERY_PREFIX", 
    "_ChallengeProgressionRewardFormatter__MESSAGE_TEMPLATE", 
    "_ChallengeProgressionRewardFormatter__QUEST_PREFIX", 
    "_ChallengeProgressionRewardFormatter__celebritySceneController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.ChallengeProgressionRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.ChallengeProgressionRewardFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### holiday_ops.messenger.ChallengeProgressionRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.ChallengeProgressionRewardFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOBattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOBattleResultsFormatter__celebritySceneController", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "getCelebrityMasteryRewardMessage", 
    "getCelebrityRewardsMessages"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### holiday_ops.messenger.HOBattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### holiday_ops.messenger.HOBattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fullRewardRawBonuses, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityRewardsMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOCelebrityGuestQuestRewardFormatter__getPriorityLevel", 
    "_TEMPLATE_NAME", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCollectingFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectingFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOCollectingFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOCollectingFormatter"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOCollectionRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectionRewardFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCollectionRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOCollectionRewardFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCurrencyFinancialOperationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCurrencyFinancialOperationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOCurrencyFinancialOperationFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOCurrencyFinancialOperationFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOErrorNotificationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOErrorNotificationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOErrorNotificationFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOErrorNotificationFormatter"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOEventFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getGuiSettings"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ClientSysMessageFormatter"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.messenger.HOEventFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOEventFormatter"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.messenger.HOInvoiceReceivedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOInvoiceReceivedFormatter__packToys", 
    "_composeOperations", 
    "getToysString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### holiday_ops.messenger.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### holiday_ops.messenger.HOInvoiceReceivedFormatter._composeOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Missions and Objectives, Social Features and Communication

### holiday_ops.messenger.HOInvoiceReceivedFormatter.getToysString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### holiday_ops.messenger.HOLevelUpRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_deleteColorAndFontAccentuation", 
    "_eventsCache", 
    "_getTemplateName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

**Additional Topics:** Localization and Text, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOLevelUpRewardFormatter._getTemplateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOLevelUpRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOLevelUpRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOLootBoxSystemAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.HOLootBoxSystemAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOLootBoxSystemAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.HOPiggyBankRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventsCache", 
    "_hoController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOPiggyBankRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOPiggyBankRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOPiggyBankRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOPiggyBankRewardFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.messenger.HOResourcesConvertedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOResourcesConvertedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.HOResourcesConvertedFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOResourcesConvertedFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.HOSackBoughtFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOSackBoughtFormatter__TEMPLATE_CREDITS", 
    "_HOSackBoughtFormatter__TEMPLATE_GOLD", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOSackBoughtFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.HOSackBoughtFormatter"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.HOTokenQuestsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.TokenQuestsFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components

### holiday_ops.messenger.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### holiday_ops.messenger.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components

### holiday_ops.messenger.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.messenger.MasteryPurchasedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MasteryPurchasedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### holiday_ops.messenger.MasteryPurchasedFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.MasteryPurchasedFormatter"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### holiday_ops.messenger.NewYearLootBoxes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.SackBundleRewardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_SackBundleRewardsFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### holiday_ops.messenger.SackBundleRewardsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, auxData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.SackBundleRewardsFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### holiday_ops.messenger._MSG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger._isHOLootBoxEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.messenger.registerHOFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.registerLootBoxSystemFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.registerMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### holiday_ops.messenger.registerMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### holiday_ops.messenger.registerTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

## Relationships

- holiday_ops.messenger.HOEventFormatter - **INHERITS** -> messenger.formatters.service_channel.ClientSysMessageFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOEventFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOEventFormatter._getGuiSettings (Runtime class dictionary)
- holiday_ops.messenger - **IMPORTS** -> holiday_ops.messenger.m_constants (Runtime module namespace reference)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel (Runtime class dictionary)
- holiday_ops.messenger.MasteryPurchasedFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.MasteryPurchasedFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.MasteryPurchasedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOSackBoughtFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOSackBoughtFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOSackBoughtFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOErrorNotificationFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOErrorNotificationFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOErrorNotificationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCollectingFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCollectingFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOCollectingFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOPiggyBankRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOPiggyBankRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOPiggyBankRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.HOPiggyBankRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOPiggyBankRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.ChallengeProgressionRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.ChallengeProgressionRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.ChallengeProgressionRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.ChallengeProgressionRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.ChallengeProgressionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger._MSG - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.messenger._MSG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.messenger.HOResourcesConvertedFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOResourcesConvertedFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOResourcesConvertedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOLootBoxSystemAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.LootBoxSystemAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOLootBoxSystemAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOLootBoxSystemAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOBattleResultsFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityRewardsMessages (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOBattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOBattleResultsFormatter._formatMessages (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter - **INHERITS** -> messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOInvoiceReceivedFormatter.getToysString (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOInvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.messenger.NewYearLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.messenger.HOTokenQuestsFormatter - **INHERITS** -> messenger.formatters.service_channel.TokenQuestsFormatter (Runtime class __bases__)
- holiday_ops.messenger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.messenger.HOCollectionRewardFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCollectionRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOCollectionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.SackBundleRewardsFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.SackBundleRewardsFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.SackBundleRewardsFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCurrencyFinancialOperationFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCurrencyFinancialOperationFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOCurrencyFinancialOperationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOLevelUpRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOLevelUpRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.HOLevelUpRewardFormatter._getTemplateName (Runtime class dictionary)
- holiday_ops.messenger - **IMPORTS** -> holiday_ops.messenger.formatters (Runtime module namespace reference)