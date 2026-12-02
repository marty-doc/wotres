# holiday_ops.helpers.ho_notifications_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_notifications_helpers
- **Objects:** 133
- **Updated:** 2026-12-02 11:19:44

## Objects

### holiday_ops.helpers.ho_notifications_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HOFriendServiceDataTokens", 
    "HolidayOpsGFNotificationTemplates", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "LootBoxNotificationHelper", 
    "NewYearLootBoxes", 
    "Notifiable", 
    "NotificationPriorityLevel", 
    "PeriodicNotifier", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "TokensRequester", 
    "_TIME_DELAY_CONSTANT", 
    "absolute_import", 
    "backport", 
    "checkAndNotifyAllDecorationReceived", 
    "dependency", 
    "findFirst", 
    "itemgetter", 
    "pushGFNotification", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.HOFriendServiceDataTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL", 
    "ALL_DECORATIONS", 
    "CELEBRITY_QUEST_COMPLETED", 
    "GUEST_ANIMS", 
    "GUEST_A_DECORATIONS", 
    "GUEST_A_QUEST_ANIM_1", 
    "GUEST_A_QUEST_ANIM_2", 
    "GUEST_A_QUEST_ANIM_3", 
    "GUEST_A_QUEST_COMPLETED", 
    "GUEST_A_QUEST_DECORATION_1", 
    "GUEST_A_QUEST_DECORATION_2", 
    "GUEST_A_QUEST_DECORATION_3", 
    "GUEST_A_QUEST_DECORATION_4", 
    "GUEST_A_QUEST_DECORATION_5", 
    "GUEST_A_QUEST_STORY_1", 
    "GUEST_QUESTS", 
    "HANGAR_DECORATIONS", 
    "HANGAR_DECORATION_FAIR", 
    "HANGAR_DECORATION_FIR", 
    "HANGAR_DECORATION_INSTALLATION", 
    "HO_PIGGY_BANK_RESOURCE_COLLECTING", 
    "SACK_OWNER_UNLOCK", 
    "UNLOCKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.HolidayOpsGFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController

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

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache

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

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication, Vehicles

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LootBoxNotificationHelper__clear", 
    "_LootBoxNotificationHelper__hoController", 
    "_LootBoxNotificationHelper__itemsCache", 
    "_LootBoxNotificationHelper__notify", 
    "_LootBoxNotificationHelper__pushNewLootBoxesNotification", 
    "_LootBoxNotificationHelper__systemMessages", 
    "_LootBoxNotificationHelper__timeTillNextNotification", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "prepareNotifications"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__pushNewLootBoxesNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__timeTillNextNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.NewYearLootBoxes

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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier"
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### holiday_ops.helpers.ho_notifications_helpers.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__clearLootBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__createLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__requestTokensCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__updateLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokensCache, rerollHistory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterGuaranteedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getFreeLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLastViewedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxRerollHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesCountByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getRerollState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokensByPrefixAndPostfix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.hasTokenCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.isTokenAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.markTokenProgressAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.updateAllLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers._TIME_DELAY_CONSTANT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### holiday_ops.helpers.ho_notifications_helpers.checkAndNotifyAllDecorationReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.pushGFNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.helpers.ho_notifications_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.isTokenAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._requestCache (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokens (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getRerollState (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getToken (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByID (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers.HolidayOpsGFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__timeTillNextNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__clear (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__notify (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__pushNewLootBoxesNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.Notifiable.startNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificators (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.Notifiable.clearNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.Notifiable.stopNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificator (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.NewYearLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.HOFriendServiceDataTokens - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier - **DECLARES_METHOD** -> holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)