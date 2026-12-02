# notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.decorators
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:07

## Objects

### notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "BattleMattersReminderDecorator", 
    "BattlePassLockButtonDecorator", 
    "BattlePassSwitchChapterReminderDecorator", 
    "BigWorld", 
    "C11nMessageDecorator", 
    "C11nProgressiveItemDecorator", 
    "C2DProgressionStyleDecorator", 
    "CLAN_APPLICATION_STATES", 
    "CLAN_INVITE_STATES", 
    "ChallengesReminderDecorator", 
    "ChallengesStartDecorator", 
    "ClanAppActionDecorator", 
    "ClanAppActionHtmlTextFormatter", 
    "ClanAppsDecorator", 
    "ClanInvitesActionDecorator", 
    "ClanInvitesDecorator", 
    "ClanMultiNotificationsHtmlTextFormatter", 
    "ClanSingleAppDecorator", 
    "ClanSingleInviteDecorator", 
    "ClanSingleNotificationHtmlTextFormatter", 
    "CollectionCustomMessageDecorator", 
    "CollectionsLockButtonDecorator", 
    "CustomizationType", 
    "DEFAULT_HANGAR_SCENE", 
    "EVENT_BUS_SCOPE", 
    "EmailConfirmationReminderMessageDecorator", 
    "EventsHandler", 
    "ExchangeRateDiscountDecorator", 
    "FreeXPVehicleObtainedDecorator", 
    "FriendshipRequestDecorator", 
    "GUI_ITEM_TYPE", 
    "HangarSpacesSwitcherEvent", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "IGuiLoader", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMapboxController", 
    "INVITES", 
    "IPetSystemController", 
    "IWebController", 
    "IntegratedAuctionDecorator", 
    "IntegratedAuctionStageFinishDecorator", 
    "IntegratedAuctionStageStartDecorator", 
    "LOG_ERROR", 
    "LockButtonMessageDecorator", 
    "LootBoxSystemDecorator", 
    "LowPriorityDecorator", 
    "MapboxButtonDecorator", 
    "MessageDecorator", 
    "MissingEventsDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "PM3QuestDecorator", 
    "PM4QuestDecorator", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "POP_UP_CRITERIA", 
    "PROTO_TYPE", 
    "PetSystemDecorator", 
    "PostProgressionDecorator", 
    "PrbInviteDecorator", 
    "PrestigeFirstEntryDecorator", 
    "PrestigeLvlUpDecorator", 
    "ProgressiveRewardDecorator", 
    "R", 
    "RecruitReminderMessageDecorator", 
    "SearchCriteria", 
    "SeniorityAwardsDecorator", 
    "VIEW_ALIAS", 
    "VehSkillTreePerkAvailableDecorator", 
    "ViewEventType", 
    "WGNCPopUpDecorator", 
    "WGNC_DEFAULT_ICON", 
    "WGNC_POP_UP_BUTTON_WIDTH", 
    "WinbackSelectableRewardReminderDecorator", 
    "WindowLayer", 
    "XMPP_ITEM_TYPE", 
    "_ClanBaseDecorator", 
    "_ClanDecorator", 
    "_ClanMultiDecorator", 
    "_ClanSingleDecorator", 
    "_ClassBaseActionDecorator", 
    "_ICONS_FIELDS", 
    "_NotificationDecorator", 
    "_getClanName", 
    "_makeShowTime", 
    "absolute_import", 
    "backport", 
    "collectC11nMessageLockAliases", 
    "collectCustomizationHangarDecorator", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_settings", 
    "getNewRecruitsCounter", 
    "getPMAdvancedOperationAndQuest", 
    "getPrbInviteHtmlFormatter", 
    "isVehicleCanBeCustomized", 
    "makeFriendshipRequestText", 
    "makeIntCompactDescrByID", 
    "makePathToIcon", 
    "makeTooltip", 
    "pet_constants", 
    "prbInvitesProperty", 
    "proto_getter", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleMattersReminderDecorator__battleMattersController", 
    "_BattleMattersReminderDecorator__onStateChanged", 
    "_BattleMattersReminderDecorator__update", 
    "_BattleMattersReminderDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_getEvents", 
    "_make", 
    "_subscribe", 
    "_unsubscribe", 
    "clear", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Python API and Object Model

### notification.decorators.BattleMattersReminderDecorator._getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.decrementCounterOnHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.BattleMattersReminderDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Python API and Object Model, Social Features and Communication

### notification.decorators.CLAN_INVITE_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.CLAN_INVITE_STATES"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesActionDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getName", 
    "getType", 
    "setUserName", 
    "update"
  ], 
  "bases": [
    "notification.decorators._ClassBaseActionDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesActionDecorator._getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesActionDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesActionDecorator.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesActionDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFormatter", 
    "_getTemplateId", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanMultiDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesDecorator._getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesDecorator._getTemplateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanInvitesDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanInvitesDecorator"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Python API and Object Model

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getComment", 
    "getTitle"
  ], 
  "bases": [
    "gui.clans.formatters._BaseClanAppHtmlTextFormatter"
  ]
}

**Additional Topics:** Clans and Team Play, Localization and Text, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanMultiNotificationsHtmlTextFormatter"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanMultiNotificationsHtmlTextFormatter"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getButtonsStates", 
    "_getDefState", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "getAccountID", 
    "getApplicationID", 
    "getType", 
    "getUserName", 
    "setClanEnterCooldown", 
    "setUserName"
  ], 
  "bases": [
    "notification.decorators._ClanSingleDecorator"
  ]
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator._getButtonsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator._getDefState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator._getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator._getTemplateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.getApplicationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.setClanEnterCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.ClanSingleAppDecorator.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators.CollectionsLockButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectionsLockButtonDecorator__collectionsSystem", 
    "_CollectionsLockButtonDecorator__update", 
    "_CollectionsLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.CollectionsLockButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.CollectionsLockButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Python API and Object Model, Social Features and Communication

### notification.decorators.DEFAULT_HANGAR_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

DEFAULT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Hangar and Garage, Python API and Object Model, Social Features and Communication

### notification.decorators.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers

### notification.decorators.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers

### notification.decorators.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers

### notification.decorators.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.EventsHandler"
}

**Additional Topics:** Events and Handlers

### notification.decorators.ExchangeRateDiscountDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.ExchangeRateDiscountDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.ExchangeRateDiscountDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.ExchangeRateDiscountDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.ExchangeRateDiscountDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.HangarSpacesSwitcherEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SWITCH_TO_HANGAR_SPACE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Resources and Configuration

### notification.decorators.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Python API and Object Model

### notification.decorators.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Python API and Object Model

### notification.decorators.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Localization and Text, Python API and Object Model

### notification.decorators.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Resources and Configuration

### notification.decorators.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Python API and Object Model

### notification.decorators.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Python API and Object Model

### notification.decorators.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Python API and Object Model

### notification.decorators.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Python API and Object Model

### notification.decorators.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Python API and Object Model

### notification.decorators.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Python API and Object Model

### notification.decorators.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Python API and Object Model

### notification.decorators.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Python API and Object Model

### notification.decorators.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Python API and Object Model

### notification.decorators.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Progression and Economy, Python API and Object Model

### notification.decorators.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Platform and System Integration, Python API and Object Model

### notification.decorators.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Platform and System Integration, Python API and Object Model

### notification.decorators.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Python API and Object Model

### notification.decorators.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Resources and Configuration

### notification.decorators.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Python API and Object Model

### notification.decorators.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IMapboxController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.INVITES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "CLANS_STATE_APP_ACCEPTED", 
    "CLANS_STATE_APP_DECLINED", 
    "CLANS_STATE_APP_ERROR_INCLANENTERCOOLDOWN", 
    "CLANS_STATE_INVITE_ACCEPTED", 
    "CLANS_STATE_INVITE_DECLINED", 
    "CLANS_STATE_INVITE_ERROR_INCLANENTERCOOLDOWN", 
    "CLAN_APPLICATIONS_BUTTONS_DETAILS", 
    "CLAN_APPLICATIONS_COMMENT", 
    "CLAN_APPLICATIONS_TITLE", 
    "CLAN_APPLICATION_COMMENT", 
    "CLAN_APPLICATION_TITLE", 
    "CLAN_INVITE_COMMENT", 
    "CLAN_INVITE_TITLE", 
    "CLAN_PERSONAL_INVITES_BUTTONS_DETAILS", 
    "CLAN_PERSONAL_INVITES_TITLE", 
    "ERRORS_CREATIONNOTALLOWED", 
    "ERRORS_INVALID", 
    "ERRORS_INVITENOTSUPPORTED", 
    "ERRORS_RECEIVERIGNORESENDER", 
    "ERRORS_SELFINVITE", 
    "ERRORS_UNKNOWNUSER", 
    "ERRORS_USEROFFLINE", 
    "ERRORS_VEHICLEBROKENORLOCKED", 
    "FRIENDSHIP_NOTE_APPROVED", 
    "FRIENDSHIP_NOTE_CANCELED", 
    "FRIENDSHIP_NOTE_MAXROSTER", 
    "FRIENDSHIP_NOTE_NOTCONNECTED", 
    "FRIENDSHIP_NOTE_PROCESS", 
    "FRIENDSHIP_REQUEST_TEXT", 
    "GUI_BUTTONS_ACCEPT", 
    "GUI_BUTTONS_CANCEL", 
    "GUI_BUTTONS_REJECT", 
    "GUI_BUTTONS_SEND", 
    "GUI_LABELS_ADDITIONALTEXT", 
    "GUI_LABELS_INVITETEXT", 
    "GUI_LABELS_RECEIVER", 
    "GUI_TITLES_BARTER", 
    "GUI_TITLES_CLAN", 
    "GUI_TITLES_INVITE", 
    "GUI_TITLES_RECEIVEDINVITES", 
    "INVITES_COMMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_SERVERSELECTIONISREMEMBERED", 
    "INVITES_NOTE_SERVER_CHANGE", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_OTHERPERIPHERY", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_UNDEFINEDPERIPHERY", 
    "INVITES_PREBATTLE_ALREADYJOINED_BATTLE_ROYALE", 
    "INVITES_PREBATTLE_ALREADYJOINED_CLAN", 
    "INVITES_PREBATTLE_ALREADYJOINED_EPIC_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_FALLOUT", 
    "INVITES_PREBATTLE_ALREADYJOINED_MAPBOX", 
    "INVITES_PREBATTLE_ALREADYJOINED_SORTIE", 
    "INVITES_PREBATTLE_ALREADYJOINED_SQUAD", 
    "INVITES_PREBATTLE_ALREADYJOINED_TOURNAMENT", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING_COMP7", 
    "INVITES_PREBATTLE_ALREADYJOINED_UNIT", 
    "INVITES_STATE_ACCEPTED", 
    "INVITES_STATE_DECLINED", 
    "INVITES_STATE_ERROR", 
    "INVITES_STATE_EXPIRED", 
    "INVITES_STATE_REVOKED", 
    "INVITES_TEXT_BATTLE_ROYALE", 
    "INVITES_TEXT_COMP7", 
    "INVITES_TEXT_COMP7_LIGHT", 
    "INVITES_TEXT_CREATORNAME", 
    "INVITES_TEXT_EPIC", 
    "INVITES_TEXT_EPIC_TRAINING", 
    "INVITES_TEXT_EVENT", 
    "INVITES_TEXT_FALLOUT", 
    "INVITES_TEXT_FALLOUT_FALLOUT_CLASSIC", 
    "INVITES_TEXT_FALLOUT_FALLOUT_MULTITEAM", 
    "INVITES_TEXT_FORT_BATTLE", 
    "INVITES_TEXT_FORT_DEFENCE", 
    "INVITES_TEXT_FORT_DIRECTION", 
    "INVITES_TEXT_FORT_OFFENCE", 
    "INVITES_TEXT_MAPBOX", 
    "INVITES_TEXT_MAPS_TRAINING", 
    "INVITES_TEXT_SORTIE", 
    "INVITES_TEXT_SQUAD", 
    "INVITES_TEXT_STRONGHOLD", 
    "INVITES_TEXT_TRAINING", 
    "INVITES_TEXT_UNIT", 
    "INVITES_WARNING_ANONYMIZED", 
    "STRONGHOLD_INVITE_SENDINVITETOUSERNAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### notification.decorators.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Resources and Configuration

### notification.decorators.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Resources and Configuration

### notification.decorators.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Resources and Configuration

### notification.decorators.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Resources and Configuration

### notification.decorators.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Resources and Configuration

### notification.decorators.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### notification.decorators.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration, Python API and Object Model

### notification.decorators.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Platform and System Integration

### notification.decorators.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### notification.decorators.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### notification.decorators.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Security and Validation, Social Features and Communication

### notification.decorators.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### notification.decorators.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### notification.decorators.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.decorators.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LootBoxSystemDecorator__lootBoxes", 
    "_LootBoxSystemDecorator__makeEntity", 
    "_LootBoxSystemDecorator__makeSettings", 
    "_LootBoxSystemDecorator__update", 
    "_LootBoxSystemDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, savedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Platform and System Integration, Python API and Object Model

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** Platform and System Integration, Python API and Object Model, Resources and Configuration, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Platform and System Integration, Python API and Object Model

### notification.decorators.LootBoxSystemDecorator._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.LootBoxSystemDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.LootBoxSystemDecorator"
}

**Additional Topics:** Platform and System Integration, Python API and Object Model, Social Features and Communication

### notification.decorators.MapboxButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MapboxButtonDecorator__mapboxCtrl", 
    "_MapboxButtonDecorator__update", 
    "_MapboxButtonDecorator__updateButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.MapboxButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.MapboxButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.MapboxButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.MapboxButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.MapboxButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.MapboxButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.NotificationPriorityLevel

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.NotificationPriorityLevel"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PM3QuestDecorator__lobbyContext", 
    "_PM3QuestDecorator__onServerSettingsChange", 
    "_branchName", 
    "_getBtnState", 
    "_getButtonType", 
    "_updateButtonsState", 
    "clear", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Python API and Object Model, Resources and Configuration

### notification.decorators.PM3QuestDecorator._getBtnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator._getButtonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator._updateButtonsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM3QuestDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PM3QuestDecorator"
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM4QuestDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_branchName"
  ], 
  "bases": [
    "notification.decorators.PM3QuestDecorator"
  ]
}

**Additional Topics:** Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.decorators.PM_BRANCH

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.PostProgressionDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PostProgressionDecorator__appLoader", 
    "_make"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### notification.decorators.PostProgressionDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PostProgressionDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### notification.decorators.PrbInviteDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createdAt", 
    "_make", 
    "clear", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "prbInvites", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### notification.decorators.PrbInviteDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PrbInviteDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### notification.decorators.PrbInviteDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PrbInviteDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### notification.decorators.PrbInviteDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.PrbInviteDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### notification.decorators.R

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

**Additional Topics:** XML and Game Configuration, Python API and Object Model, Resources and Configuration, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.decrementCounterOnHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.SeniorityAwardsDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.VIEW_ALIAS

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

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_WGNCPopUpDecorator__receivedAt", 
    "_itemName", 
    "_make", 
    "_makeButtonsLayout", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator._makeButtonsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNCPopUpDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators.WGNCPopUpDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.WGNC_POP_UP_BUTTON_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

107

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators._ClanMultiDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getButtonsStates"
  ], 
  "bases": [
    "notification.decorators._ClanDecorator"
  ]
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._ClanMultiDecorator._getButtonsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators._ClanMultiDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._ClanSingleDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDefState", 
    "setState"
  ], 
  "bases": [
    "notification.decorators._ClanDecorator"
  ]
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._ClanSingleDecorator._getDefState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators._ClanSingleDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._ClanSingleDecorator.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators._ClanSingleDecorator"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._ClassBaseActionDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getName", 
    "_make"
  ], 
  "bases": [
    "notification.decorators._ClanBaseDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators._ClassBaseActionDecorator._getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators._ClassBaseActionDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators._ClassBaseActionDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.decorators._ClassBaseActionDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators._getClanName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication

### notification.decorators._makeShowTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.decorators.collectCustomizationHangarDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Python API and Object Model, Social Features and Communication

### notification.decorators.makeFriendshipRequestText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user, error)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Localization and Text, Missions and Objectives

### notification.decorators.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

## Relationships

- notification.decorators.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isPaused (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getState (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isActive (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isBought (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.isVisible (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController - **DECLARES_METHOD** -> notification.decorators.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.decorators.ExchangeRateDiscountDecorator.isPinned (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.decorators.ExchangeRateDiscountDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.decorators.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.decorators.ExchangeRateDiscountDecorator.getType (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.decorators.ExchangeRateDiscountDecorator.getGroup (Runtime class dictionary)
- notification.decorators.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.isMapboxMode (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.addProgressionListener (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.addVisitedMap (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getProgressionData (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getAlertBlock (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.isEnabled (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.isMapVisited (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.isActive (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.getModeSettings (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.showSurvey (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_METHOD** -> notification.decorators.IMapboxController.removeProgressionListener (Runtime class dictionary)
- notification.decorators.IMapboxController - **DECLARES_PROPERTY** -> notification.decorators.IMapboxController.surveyManager (Runtime property descriptor)
- notification.decorators.HangarSpacesSwitcherEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- notification.decorators.SeniorityAwardsDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.isPinned (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.getType (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.decorators.SeniorityAwardsDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator - **INHERITS** -> notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.decorators.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.storageProxy (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.petProxy (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.commandSender (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getStateBehavior (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getActiveEvent (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.sendFirstClick (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.isEnabled (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.addPetDev (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.onStorageExited (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.onStorageEntered (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getPetsConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getAvailableNames (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.showEventView (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.buyPet (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getBonusConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.requester (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getActivePet (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.petInHangar (Runtime property descriptor)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.selectPetName (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.addSynergyDev (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.selectActivePet (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_METHOD** -> notification.decorators.IPetSystemController.changePet (Runtime class dictionary)
- notification.decorators.IPetSystemController - **DECLARES_PROPERTY** -> notification.decorators.IPetSystemController.isInStorage (Runtime property descriptor)
- notification.decorators.ClanInvitesActionDecorator - **INHERITS** -> notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.decorators.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesActionDecorator.setUserName (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesActionDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesActionDecorator._getName (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanInvitesActionDecorator.update (Runtime class dictionary)
- notification.decorators - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- notification.decorators.PM3QuestDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator._getButtonType (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator.clear (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator._getBtnState (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator - **DECLARES_METHOD** -> notification.decorators.PM3QuestDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter - **INHERITS** -> gui.clans.formatters._BaseClanAppHtmlTextFormatter (Runtime class __bases__)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.CLAN_INVITE_STATES - **DECLARES_METHOD** -> notification.decorators.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.decorators.VehSkillTreePerkAvailableDecorator.isPinned (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.decorators.VehSkillTreePerkAvailableDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.decorators.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.decorators.VehSkillTreePerkAvailableDecorator.getType (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.decorators.VehSkillTreePerkAvailableDecorator.getGroup (Runtime class dictionary)
- notification.decorators._ClassBaseActionDecorator - **INHERITS** -> notification.decorators._ClanBaseDecorator (Runtime class __bases__)
- notification.decorators._ClassBaseActionDecorator - **DECLARES_METHOD** -> notification.decorators._ClassBaseActionDecorator._make (Runtime class dictionary)
- notification.decorators._ClassBaseActionDecorator - **DECLARES_METHOD** -> notification.decorators._ClassBaseActionDecorator._getName (Runtime class dictionary)
- notification.decorators._ClanSingleDecorator - **INHERITS** -> notification.decorators._ClanDecorator (Runtime class __bases__)
- notification.decorators._ClanSingleDecorator - **DECLARES_METHOD** -> notification.decorators._ClanSingleDecorator._getDefState (Runtime class dictionary)
- notification.decorators._ClanSingleDecorator - **DECLARES_METHOD** -> notification.decorators._ClanSingleDecorator.setState (Runtime class dictionary)
- notification.decorators.INVITES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.decorators.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.decorators.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.decorators.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController - **DECLARES_METHOD** -> notification.decorators.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._make (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._getEvents (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._unsubscribe (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.isPinned (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator.clear (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._subscribe (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattleMattersReminderDecorator._getButtonState (Runtime class dictionary)
- notification.decorators.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.MapboxButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__update (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.decorators.MapboxButtonDecorator._make (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.decorators.MapboxButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator._make (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator.getType (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator.update (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator._makeButtonsLayout (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator.getOrder (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.decorators.WGNCPopUpDecorator.getGroup (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__update (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._make (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._getEvents (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionsLockButtonDecorator._make (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionsLockButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationPriorityLevel - **DECLARES_METHOD** -> notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.decorators - **IMPORTS** -> typing (Runtime module namespace reference)
- notification.decorators.PostProgressionDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PostProgressionDecorator - **DECLARES_METHOD** -> notification.decorators.PostProgressionDecorator._make (Runtime class dictionary)
- notification.decorators.PM4QuestDecorator - **INHERITS** -> notification.decorators.PM3QuestDecorator (Runtime class __bases__)
- notification.decorators - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- notification.decorators.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._getRestrictions (Runtime class dictionary)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._getListeners (Runtime class dictionary)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._getCallbacks (Runtime class dictionary)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._unsubscribe (Runtime class dictionary)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._subscribe (Runtime class dictionary)
- notification.decorators.EventsHandler - **DECLARES_METHOD** -> notification.decorators.EventsHandler._getEvents (Runtime class dictionary)
- notification.decorators.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.invalidate (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.addListener (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getAccountProfile (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.requestUsers (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getClanCommonData (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.stop (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getClanDbID (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.isLoggedOn (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.fini (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.sendRequest (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.login (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.removeListener (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getLimits (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.isAvailable (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getClanDossier (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.resyncLogin (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getWebRequester (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_PROPERTY** -> notification.decorators.IWebController.isStarted (Runtime property descriptor)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.start (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.init (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.changeState (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getStateID (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.onStateUpdated (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.getAccessTokenData (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.isEnabled (Runtime class dictionary)
- notification.decorators.IWebController - **DECLARES_METHOD** -> notification.decorators.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- notification.decorators.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- notification.decorators._ClanMultiDecorator - **INHERITS** -> notification.decorators._ClanDecorator (Runtime class __bases__)
- notification.decorators._ClanMultiDecorator - **DECLARES_METHOD** -> notification.decorators._ClanMultiDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.decorators.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.ClanSingleAppDecorator - **INHERITS** -> notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator._getText (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.setUserName (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.getApplicationID (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator._getDefState (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.setClanEnterCooldown (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.getAccountID (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleAppDecorator.getUserName (Runtime class dictionary)
- notification.decorators.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.PrbInviteDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator._make (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.clear (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.getType (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_PROPERTY** -> notification.decorators.PrbInviteDecorator.prbInvites (Runtime property descriptor)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.update (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.getOrder (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator - **DECLARES_METHOD** -> notification.decorators.PrbInviteDecorator.getGroup (Runtime class dictionary)
- notification.decorators.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_PROPERTY** -> notification.decorators.IChallengesController.systemConfig (Runtime property descriptor)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_PROPERTY** -> notification.decorators.IChallengesController.isEnabled (Runtime property descriptor)
- notification.decorators.IChallengesController - **DECLARES_PROPERTY** -> notification.decorators.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController - **DECLARES_METHOD** -> notification.decorators.IChallengesController.getChallenge (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **INHERITS** -> notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._getText (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._getDefState (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator.getClanAbbrev (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator.getInviteID (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.decorators.ClanSingleInviteDecorator.getClanID (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator - **INHERITS** -> notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.decorators.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.decorators.C2DProgressionStyleDecorator._getIsLocked (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.decorators.C2DProgressionStyleDecorator.clear (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.decorators.C2DProgressionStyleDecorator._getVehicle (Runtime class dictionary)
- notification.decorators._ClanDecorator - **INHERITS** -> notification.decorators._ClanBaseDecorator (Runtime class __bases__)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator._getText (Runtime class dictionary)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator._make (Runtime class dictionary)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator._getFormatter (Runtime class dictionary)
- notification.decorators._ClanDecorator - **DECLARES_METHOD** -> notification.decorators._ClanDecorator.update (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassLockButtonDecorator._make (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassLockButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.decorators.proto_getter - **DECLARES_METHOD** -> notification.decorators.proto_getter.get (Runtime class dictionary)
- notification.decorators.SearchCriteria - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.SearchCriteria - **DECLARES_METHOD** -> notification.decorators.SearchCriteria.clear (Runtime class dictionary)
- notification.decorators.SearchCriteria - **DECLARES_METHOD** -> notification.decorators.SearchCriteria.getType (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator._make (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator.getType (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator._getButtonState (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- notification.decorators.C11nMessageDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._getIsLocked (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._updateButtons (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator.clear (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._getVehicle (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._onDequeued (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._changeHangarSpace (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator - **DECLARES_METHOD** -> notification.decorators.C11nMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.decorators.C11nProgressiveItemDecorator - **INHERITS** -> notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.decorators.C11nProgressiveItemDecorator - **DECLARES_METHOD** -> notification.decorators.C11nProgressiveItemDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.C11nProgressiveItemDecorator - **DECLARES_METHOD** -> notification.decorators.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator.isPinned (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator._make (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator.getType (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator.update (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator - **DECLARES_METHOD** -> notification.decorators.MissingEventsDecorator.getGroup (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- notification.decorators - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.decorators.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.decorators.WinbackSelectableRewardReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.decorators.WinbackSelectableRewardReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.IntegratedAuctionDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionDecorator._makeSettings (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionDecorator._IntegratedAuctionDecorator__getPriority (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_PROPERTY** -> notification.decorators.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController - **DECLARES_METHOD** -> notification.decorators.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.decorators - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- notification.decorators.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.fini (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isEnabled (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.init (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isFinished (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_PROPERTY** -> notification.decorators.IBattleMattersController.progressWatcher (Runtime property descriptor)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isActive (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.showAwardView (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isPaused (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController - **DECLARES_METHOD** -> notification.decorators.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.onlyNCList (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getPopUpVO (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator._make (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getType (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.isOrderChanged (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getID (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.update (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getSettings (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.isNotify (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getEntity (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getButtonLayout (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.onlyPopUp (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getGroup (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.isPinned (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getSavedData (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.clear (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getPriorityLevel (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getListVO (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getOrder (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.getCounterInfo (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.showAt (Runtime class dictionary)
- notification.decorators._NotificationDecorator - **DECLARES_METHOD** -> notification.decorators._NotificationDecorator.isAlert (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator - **INHERITS** -> notification.decorators.CollectionsLockButtonDecorator (Runtime class __bases__)
- notification.decorators.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionCustomMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.decorators.CollectionCustomMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- notification.decorators.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.ProgressiveRewardDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.decorators.ProgressiveRewardDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.decorators.ProgressiveRewardDecorator._make (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.decorators.ProgressiveRewardDecorator.getType (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.decorators.ProgressiveRewardDecorator.update (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.decorators.ProgressiveRewardDecorator.getGroup (Runtime class dictionary)
- notification.decorators.XMPP_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator._make (Runtime class dictionary)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator.update (Runtime class dictionary)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- notification.decorators.MessageDecorator - **DECLARES_METHOD** -> notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- notification.decorators.PrestigeLvlUpDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeLvlUpDecorator._make (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeLvlUpDecorator.clear (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeLvlUpDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter - **INHERITS** -> gui.clans.formatters._BaseClanAppHtmlTextFormatter (Runtime class __bases__)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanSingleNotificationHtmlTextFormatter._getStateText (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanSingleNotificationHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanSingleNotificationHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanSingleNotificationHtmlTextFormatter.getText (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.RecruitReminderMessageDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.RecruitReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.RecruitReminderMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.RecruitReminderMessageDecorator.update (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.RecruitReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.CLAN_APPLICATION_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassSwitchChapterReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.decorators.BattlePassSwitchChapterReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IHangarSpaceSwitchController - **DECLARES_METHOD** -> notification.decorators.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- notification.decorators.IHangarSpaceSwitchController - **DECLARES_METHOD** -> notification.decorators.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._onEqueued (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._getButtonType (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._updateButtons (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._make (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator.clear (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._onDequeued (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._getBtnState (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator.update (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._viewLoaded (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.decorators.LockButtonMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.decorators.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> notification.decorators.IItemsCache.waitForSync (Runtime property descriptor)
- notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> notification.decorators.IItemsCache.items (Runtime property descriptor)
- notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> notification.decorators.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- notification.decorators.IItemsCache - **DECLARES_METHOD** -> notification.decorators.IItemsCache.update (Runtime class dictionary)
- notification.decorators.IItemsCache - **DECLARES_METHOD** -> notification.decorators.IItemsCache.fini (Runtime class dictionary)
- notification.decorators.IItemsCache - **DECLARES_METHOD** -> notification.decorators.IItemsCache.init (Runtime class dictionary)
- notification.decorators.IItemsCache - **DECLARES_METHOD** -> notification.decorators.IItemsCache.onDisconnected (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageStartDecorator - **INHERITS** -> notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.decorators.IntegratedAuctionStageStartDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionStageStartDecorator.getType (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageStartDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionStageStartDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.changeSpace (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getWaitingWorker (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.createBattle (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.switchAccountEntity (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.attachCursor (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getAppStateID (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.fini (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.createLobby (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.detachCursor (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.showLobby (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getSpaceID (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.syncCursor (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.destroyLobby (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getDefBattleApp (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.init (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.getApp (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.handleKey (Runtime class dictionary)
- notification.decorators.IAppLoader - **DECLARES_METHOD** -> notification.decorators.IAppLoader.destroyBattle (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.EmailConfirmationReminderMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.decorators.EmailConfirmationReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.decorators.FriendshipRequestDecorator._make (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.decorators.FriendshipRequestDecorator.getType (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.decorators.FriendshipRequestDecorator.update (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.decorators.FriendshipRequestDecorator.getOrder (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.decorators.FriendshipRequestDecorator.getGroup (Runtime class dictionary)
- notification.decorators.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.ClanAppActionDecorator - **INHERITS** -> notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.decorators.ClanAppActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanAppActionDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanAppActionDecorator - **DECLARES_METHOD** -> notification.decorators.ClanAppActionDecorator._getName (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeFirstEntryDecorator.getType (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageFinishDecorator - **INHERITS** -> notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.decorators.IntegratedAuctionStageFinishDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionStageFinishDecorator.getType (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageFinishDecorator - **DECLARES_METHOD** -> notification.decorators.IntegratedAuctionStageFinishDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.PetSystemDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PetSystemDecorator - **DECLARES_METHOD** -> notification.decorators.PetSystemDecorator._make (Runtime class dictionary)
- notification.decorators.PetSystemDecorator - **DECLARES_METHOD** -> notification.decorators.PetSystemDecorator.clear (Runtime class dictionary)
- notification.decorators.PetSystemDecorator - **DECLARES_METHOD** -> notification.decorators.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.PetSystemDecorator - **DECLARES_METHOD** -> notification.decorators.PetSystemDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PetSystemDecorator - **DECLARES_METHOD** -> notification.decorators.PetSystemDecorator._changeHangarSpace (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.ClanAppActionHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanAppActionHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanAppActionHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter - **DECLARES_METHOD** -> notification.decorators.ClanAppActionHtmlTextFormatter.getText (Runtime class dictionary)
- notification.decorators.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.FreeXPVehicleObtainedDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator._make (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator.getType (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator._getEvents (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.decorators.FreeXPVehicleObtainedDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._make (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__update (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.decorators.ChallengesReminderDecorator._getEvents (Runtime class dictionary)
- notification.decorators.LowPriorityDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- notification.decorators._ClanBaseDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators._ClanBaseDecorator - **DECLARES_METHOD** -> notification.decorators._ClanBaseDecorator.getOrder (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator - **DECLARES_METHOD** -> notification.decorators._ClanBaseDecorator.getSavedData (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator - **DECLARES_METHOD** -> notification.decorators._ClanBaseDecorator.clear (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator - **DECLARES_METHOD** -> notification.decorators._ClanBaseDecorator.getGroup (Runtime class dictionary)
- notification.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.decorators.ClanAppsDecorator - **INHERITS** -> notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.decorators.ClanAppsDecorator - **DECLARES_METHOD** -> notification.decorators.ClanAppsDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanAppsDecorator - **DECLARES_METHOD** -> notification.decorators.ClanAppsDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanAppsDecorator - **DECLARES_METHOD** -> notification.decorators.ClanAppsDecorator._getFormatter (Runtime class dictionary)
- notification.decorators - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.decorators.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.entitiesFactory (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.scale (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.resourceManager (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.uiLogger (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.formatters (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_METHOD** -> notification.decorators.IGuiLoader.fini (Runtime class dictionary)
- notification.decorators.IGuiLoader - **DECLARES_METHOD** -> notification.decorators.IGuiLoader.init (Runtime class dictionary)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.layoutManager (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.windowsManager (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.systemLocale (Runtime property descriptor)
- notification.decorators.IGuiLoader - **DECLARES_PROPERTY** -> notification.decorators.IGuiLoader.tutorial (Runtime property descriptor)
- notification.decorators.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_PROPERTY** -> notification.decorators.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.update (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.clear (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext - **DECLARES_PROPERTY** -> notification.decorators.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.decorators.ILobbyContext - **DECLARES_METHOD** -> notification.decorators.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)