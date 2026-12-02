# notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/notification.listeners
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:08

## Objects

### notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 251, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AUCTION_FINISH_EVENT_TYPE", 
    "AUCTION_FINISH_STAGE_SEEN", 
    "AUCTION_STAGE_START_SEEN", 
    "AUCTION_START_EVENT_TYPE", 
    "AUTO_MAINTENANCE_RESULT", 
    "AccountSettings", 
    "BaseExchangeRateWithDiscountsListener", 
    "BaseReminderListener", 
    "BattleMatters", 
    "BattleMattersReminderDecorator", 
    "BattleMattersTaskReminderListener", 
    "BattlePassListener", 
    "BattlePassLockButtonDecorator", 
    "BattlePassSwitchChapterReminder", 
    "BattlePassSwitchChapterReminderDecorator", 
    "C11nMessageDecorator", 
    "C11nProgressiveItemDecorator", 
    "C2DProgressionStyleDecorator", 
    "CHALLENGES_REMINDER_SEEN_NOTIFICATION", 
    "CHALLENGES_START_SEEN_NOTIFICATION", 
    "CLANS", 
    "CLAN_APPLICATION_STATES", 
    "COLLECTIONS_RENEW_EVENT_TYPE", 
    "COLLECTIONS_UPDATED_ENTRY_EVENT_TYPE", 
    "COLLECTION_START_EVENT_TYPE", 
    "ChallengesListener", 
    "ChallengesReminderDecorator", 
    "ChallengesStartDecorator", 
    "ClanAppActionDecorator", 
    "ClanAppsDecorator", 
    "ClanInvitesActionDecorator", 
    "ClanInvitesDecorator", 
    "ClanListener", 
    "ClanSingleAppDecorator", 
    "ClanSingleInviteDecorator", 
    "CoinsNotificationLogger", 
    "CollectionCustomMessageDecorator", 
    "CollectionsListener", 
    "CollectionsLockButtonDecorator", 
    "CollectorVehicleConsts", 
    "Configs", 
    "DAILY_QUESTS_CONFIG", 
    "DOG_TAGS_CONFIG", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EasyTankEquipStateListener", 
    "EmailConfirmationReminderListener", 
    "EmailConfirmationReminderMessageDecorator", 
    "EventsHandler", 
    "ExchangeRateDiscountDecorator", 
    "ExchangeRateShowFormat", 
    "FreeXPVehicleObtainedDecorator", 
    "FreeXpReserveSwitcherListener", 
    "FreeXpVehicleListener", 
    "FriendshipRequestDecorator", 
    "FriendshipRqsListener", 
    "GFNotificationTemplates", 
    "GetClanInfoCtx", 
    "GoldExchangeRatesDiscountsListener", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "IEasyTankEquipController", 
    "IEventsCache", 
    "IEventsNotificationsController", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ILoginManager", 
    "ILootBoxSystemController", 
    "INTEGRATED_AUCTION_NOTIFICATIONS", 
    "INotificationWindowController", 
    "IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN", 
    "IS_BATTLE_PASS_START_NOTIFICATION_SEEN", 
    "ISeniorityAwardsController", 
    "ISettingsCache", 
    "ISteamCompletionController", 
    "IWGNPSteamAccRequestController", 
    "IWinbackController", 
    "IntegratedAuctionListener", 
    "IntegratedAuctionStageFinishDecorator", 
    "IntegratedAuctionStageStartDecorator", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOOT_BOXES_WAS_FINISHED", 
    "LOOT_BOXES_WAS_STARTED", 
    "LUI_RULES", 
    "LockButtonMessageDecorator", 
    "LootBoxSystemDecorator", 
    "LootBoxSystemListener", 
    "LowPriorityDecorator", 
    "MAPS_TRAINING_ENABLED_KEY", 
    "MAX_GRADE_ID", 
    "MapboxButtonDecorator", 
    "MessageDecorator", 
    "MessengerEntry", 
    "MissingEventsDecorator", 
    "MissingEventsListener", 
    "NDQSwitcherListener", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPathPart", 
    "NotificationPriorityLevel", 
    "NotificationsListeners", 
    "OWNS_FREE_XP_VEHICLE_NOTIFICATION", 
    "PERSONAL_EXCHANGE_RATES", 
    "PLAYER_SUBSCRIPTIONS_CONFIG", 
    "PM3NotificationListener", 
    "PM3QuestDecorator", 
    "PM4QuestDecorator", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PROGRESSIVE_REWARD_VISITED", 
    "PROTO_TYPE", 
    "PetSystemDecorator", 
    "PostProgressionDecorator", 
    "PrbInviteDecorator", 
    "PrbInvitesListener", 
    "PremiumConfigs", 
    "PrestigeFirstEntryDecorator", 
    "PrestigeListener", 
    "PrestigeLvlUpDecorator", 
    "ProgressiveRewardDecorator", 
    "ProgressiveRewardListener", 
    "R", 
    "RECRUITS_NOTIFICATIONS", 
    "RecertificationFormStateListener", 
    "RecruitReminderListener", 
    "RecruitReminderMessageDecorator", 
    "RewardNotificationLogger", 
    "SCH_CLIENT_MSG_TYPE", 
    "SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP", 
    "SERVER_CMD_BP_EXTRA_FINISH", 
    "SERVER_CMD_BP_EXTRA_WILL_END_SOON", 
    "SERVER_CMD_BP_GAMEMODE_ENABBLED", 
    "SM_TYPE", 
    "SYNC_KEYS", 
    "SYSTEM_MESSAGES", 
    "SYS_MESSAGE_TYPE", 
    "SeniorityAwardsDecorator", 
    "SeniorityAwardsLogSpaces", 
    "SeniorityAwardsManualClaimListener", 
    "SeniorityAwardsStateListener", 
    "SeniorityAwardsStorageKeys", 
    "SeniorityAwardsTokenListener", 
    "SeniorityAwardsVehicleSelectionListener", 
    "ServiceChannelListener", 
    "SimpleNotifier", 
    "SkillTreePerkAvailableListener", 
    "StatusTypes", 
    "SwitchState", 
    "SwitcherListener", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "TankPremiumListener", 
    "TimeFormatter", 
    "USER_ACTION_ID", 
    "UpgradeTrophyDeviceListener", 
    "UsersInfoHelper", 
    "VEH_SKILL_TREE_POPUP_SHOWN", 
    "VEH_SKILL_TREE_RECORDED_NOFITICATION_NODE", 
    "VIEW_ALIAS", 
    "VehSkillTreePerkAvailableDecorator", 
    "VehiclePostProgressionUnlockListener", 
    "VehicleSelectionNotificationLogger", 
    "ViewKey", 
    "WDR_CURRENCY", 
    "WGNCPopUpDecorator", 
    "WGNC_DATA_PROXY_TYPE", 
    "WinbackSelectableRewardReminder", 
    "WinbackSelectableRewardReminderDecorator", 
    "XMPP_ITEM_TYPE", 
    "XpTranslationRatesDiscountsListener", 
    "_ClanAppsListener", 
    "_ClanNotificationsCommonListener", 
    "_ClanPersonalInvitesListener", 
    "_FEATURES_DATA", 
    "_FUNCTION", 
    "_FeatureState", 
    "_NotificationListener", 
    "_StateExtractor", 
    "_WGNCListener", 
    "_WGNCListenersContainer", 
    "_WGNCNotificationListener", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "collectAllNotificationsListeners", 
    "defaultdict", 
    "dependency", 
    "events", 
    "findActiveWindow", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_wgncEvents", 
    "g_wgncProvider", 
    "getAllRecruitsInfo", 
    "getCache", 
    "getCheapestAvailablePerk", 
    "getFreeXpEarningVehicles", 
    "getIsStartFinishNotificationsVisible", 
    "getTextResource", 
    "getTimestampByStrDate", 
    "i18n", 
    "isCollectionRenewSeen", 
    "isCollectionStartedSeen", 
    "isCollectionsUpdatedEntrySeen", 
    "isFirstEntryNotificationShown", 
    "isInClanEnterCooldown", 
    "isSeniorityAwardsSystemNotificationShowed", 
    "json", 
    "logging", 
    "mapGradeIDToUI", 
    "partial", 
    "prbInvitesProperty", 
    "proto_getter", 
    "range", 
    "registerNotificationsListeners", 
    "serverSettingsChangeListener", 
    "setCollectionStartedSeen", 
    "setFirstEntryNotificationShown", 
    "setSeniorityAwardEventStateSetting", 
    "showInvitationInWindowsBar", 
    "text_styles", 
    "time", 
    "time_utils", 
    "uuid", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "weeklyQuestsSchema", 
    "wg_async", 
    "wg_await", 
    "wgnc_settings"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.AUTO_MAINTENANCE_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BUY_NOT_AUTO_EQUIP", 
    "DISABLED_OPTION", 
    "NOT_ENOUGH_ASSETS", 
    "NOT_PERFORMED", 
    "OK", 
    "RENT_IS_ALMOST_OVER", 
    "RENT_IS_OVER"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### notification.listeners.BattleMattersReminderDecorator._getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.decrementCounterOnHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Python API and Object Model

### notification.listeners.BattleMattersReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattleMattersReminderDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.BattlePassListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_BattlePassListener__arenaBonusTypesEnabledState", 
    "_BattlePassListener__arenaBonusTypesHandlers", 
    "_BattlePassListener__battlePass", 
    "_BattlePassListener__checkAndNotify", 
    "_BattlePassListener__checkAndNotifyOtherBattleTypes", 
    "_BattlePassListener__initArenaBonusTypeEnabledStates", 
    "_BattlePassListener__isFinished", 
    "_BattlePassListener__isStarted", 
    "_BattlePassListener__itemsCache", 
    "_BattlePassListener__notificationCtrl", 
    "_BattlePassListener__notifyExtraWillEndSoon", 
    "_BattlePassListener__notifyFinishExtra", 
    "_BattlePassListener__notifyGamemodeEnabled", 
    "_BattlePassListener__notifyStartExtra", 
    "_BattlePassListener__onBattlePassSettingsChange", 
    "_BattlePassListener__onEventNotification", 
    "_BattlePassListener__onSeasonStateChange", 
    "_BattlePassListener__pushBattleRoyaleEnableChange", 
    "_BattlePassListener__pushComp7LightModeChanged", 
    "_BattlePassListener__pushComp7ModeChanged", 
    "_BattlePassListener__pushEnableChangeRanked", 
    "_BattlePassListener__pushEnableChangedForArenaBonusType", 
    "_BattlePassListener__pushEnabled", 
    "_BattlePassListener__pushEpicBattleModeChanged", 
    "_BattlePassListener__pushFinished", 
    "_BattlePassListener__pushPause", 
    "_BattlePassListener__pushStarted", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__checkAndNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__checkAndNotifyOtherBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__initArenaBonusTypeEnabledStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__notifyExtraWillEndSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__notifyFinishExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__notifyGamemodeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__notifyStartExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__onBattlePassSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode, oldMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__onEventNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__onSeasonStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushBattleRoyaleEnableChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushComp7LightModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushComp7ModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangeRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangedForArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushEpicBattleModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener._BattlePassListener__pushStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.BattlePassListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.BattlePassListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.CLANS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 514, 
  "attribute_names": [
    "CLANINVITESWINDOW_DATAUPDATED", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_LINK", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOEXPIREDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESACTUAL_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESEXPIRED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESPROCESSED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_INVITE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOPROCESSEDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TEXT", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TITLE", 
    "CLANINVITESWINDOW_FILTERS_ACTUAL", 
    "CLANINVITESWINDOW_FILTERS_ALL", 
    "CLANINVITESWINDOW_FILTERS_EXPIRED", 
    "CLANINVITESWINDOW_FILTERS_HASANSWER", 
    "CLANINVITESWINDOW_FILTERS_PROCESSED", 
    "CLANINVITESWINDOW_HEADER_FREEPLACESINCLAN", 
    "CLANINVITESWINDOW_HEADER_INVITEINCLAN", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_INFO", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_NOPLACES", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_RECRUITEMENTSTOPPED", 
    "CLANINVITESWINDOW_STATUS_ACCEPTED", 
    "CLANINVITESWINDOW_STATUS_DAYSLEFT", 
    "CLANINVITESWINDOW_STATUS_DECLINED", 
    "CLANINVITESWINDOW_STATUS_ERROR", 
    "CLANINVITESWINDOW_STATUS_EXPIRED", 
    "CLANINVITESWINDOW_STATUS_HOURSLEFT", 
    "CLANINVITESWINDOW_STATUS_MINUTESLEFT", 
    "CLANINVITESWINDOW_STATUS_SENT", 
    "CLANINVITESWINDOW_TABINVITES", 
    "CLANINVITESWINDOW_TABLE_ACTIONS", 
    "CLANINVITESWINDOW_TABLE_INVITEBUTTON", 
    "CLANINVITESWINDOW_TABLE_SENT", 
    "CLANINVITESWINDOW_TABLE_SHOWMORE", 
    "CLANINVITESWINDOW_TABLE_STATUS", 
    "CLANINVITESWINDOW_TABLE_USERNAME", 
    "CLANINVITESWINDOW_TABREQUESTS", 
    "CLANINVITESWINDOW_TITLE", 
    "CLANINVITESWINDOW_TOOLTIPS_HEADER_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITESENT", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_SENDER", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLEDTRYTOREFRESH", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTEXPIRED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTSENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUEST_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTSENDINVITE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_HEADER", 
    "CLANINVITE_NOTIFICATION_USERNAMEERROR", 
    "CLANLANDING_NOTIFICATION_ARCHIVED", 
    "CLANLANDING_NOTIFICATION_COMMONERROR", 
    "CLANLANDING_NOTIFICATION_DELETED", 
    "CLANLANDING_NOTIFICATION_EDITED", 
    "CLANLANDING_NOTIFICATION_LENGTHEXCEEDED", 
    "CLANLANDING_NOTIFICATION_LIMITREACHED", 
    "CLANLANDING_NOTIFICATION_NOPERMISSION", 
    "CLANLANDING_NOTIFICATION_NOTEXIST", 
    "CLANLANDING_NOTIFICATION_RULESVIOLATED", 
    "CLANPERSONALINVITESWINDOW_ACTUALINVITES", 
    "CLANPERSONALINVITESWINDOW_DECLINESELECTED", 
    "CLANPERSONALINVITESWINDOW_HEADERTEXT", 
    "CLANPERSONALINVITESWINDOW_LOADING", 
    "CLANPERSONALINVITESWINDOW_NOINVITES", 
    "CLANPERSONALINVITESWINDOW_SELECTALL", 
    "CLANPERSONALINVITESWINDOW_TABLE_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TABLE_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TABLE_STATUS", 
    "CLANPERSONALINVITESWINDOW_TITLE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANPROFILE_CLANJOINAWARD_BTNACTION", 
    "CLANPROFILE_CLANJOINAWARD_BTNCLOSE", 
    "CLANPROFILE_CLANJOINAWARD_HEADER", 
    "CLANPROFILE_CLANJOINAWARD_SECONDARYTEXT", 
    "CLANPROFILE_CLANJOINAWARD_TITLE", 
    "CLANPROFILE_CLANJOINAWARD_YOURCLAN", 
    "CLANPROFILE_FORTIFICATIONINFO_DUMMY_BODY", 
    "CLANPROFILE_FORTIFICATIONINFO_DUMMY_HEADER", 
    "CLANPROFILE_MAINWINDOWTAB_FORTIFICATION", 
    "CLANPROFILE_MAINWINDOWTAB_GLOBALMAP", 
    "CLANPROFILE_MAINWINDOWTAB_PERSONNEL", 
    "CLANPROFILE_MAINWINDOWTAB_STRONGHOLDS", 
    "CLANPROFILE_MAINWINDOWTAB_SUMMARY", 
    "CLANPROFILE_MAINWINDOW_DUMMY_BODY", 
    "CLANPROFILE_MAINWINDOW_DUMMY_HEADER", 
    "CLANPROFILE_MAINWINDOW_TITLE", 
    "CLANPROFILE_SENDINVITESWINDOW_TITLE", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED_ATTENTION", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_BATTLESCOUNT", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_BATTLESPERDAY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_COMMANDER", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_EMPTYFORT", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_EMPTYGLOBALMAP", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_ENUM", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_FORTLEVEL", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_GOLD", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_HASNOBATTLES", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_PROVINCES", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL10", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL6", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL8", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_SORTIESPERDAY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_TOTALPLAYERS", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_DETAILS", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_NAVIGATION", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_REQUEST", 
    "CLANPROFILE_SUMMARYVIEW_DEFAULTCLANDESCR", 
    "CLANPROFILE_SUMMARYVIEW_LINKS_DETAILSMAP", 
    "CLANPROFILE_SUMMARYVIEW_LINKS_GOTOMAP", 
    "CLANPROFILE_SUMMARYVIEW_NODATA", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_BANNED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_DETAILSCONDITIONS", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_ENUM", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INANOTHERCLAN", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INVITATIONSUBMITTED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INVITELIMIT", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTLIMIT", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTNOTBECONSIDERED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTSUBMITTED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_RESYNCHRONIZE", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_BATTLES_COUNT_28_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_BATTLES_COUNT_28_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_10_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_10_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_6_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_6_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_8_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_8_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_LEVEL_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_LEVEL_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_SORTIE_COUNT_28_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_SORTIE_COUNT_28_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_BATTLES_COUNT_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_BATTLES_COUNT_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_10_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_10_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_6_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_6_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_8_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_8_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_PROVINCE_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_PROVINCE_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_LIMITHASBEENREACHED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_LIMITHASBEENREACHED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_RATINGOUTDATED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_RATINGOUTDATED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOTALRAGE", 
    "CLAN_HEADER_CHATCHANNELBTN", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP_BODY", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP_HEADER", 
    "CLAN_HEADER_CREATIONDATE", 
    "CLAN_HEADER_INVITESANDREQUESTS", 
    "CLAN_HEADER_REQUESTSENT", 
    "CLAN_HEADER_SENDREQUESTBTN", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP_BODY", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP_HEADER", 
    "CLAN_POST_COMBATOFFICER", 
    "CLAN_POST_COMMANDER", 
    "CLAN_POST_EXECUTIVEOFFICER", 
    "CLAN_POST_INTELLIGENCEOFFICER", 
    "CLAN_POST_JUNIOROFFICER", 
    "CLAN_POST_PERSONNELOFFICER", 
    "CLAN_POST_PRIVATE", 
    "CLAN_POST_QUARTERMASTER", 
    "CLAN_POST_RECRUIT", 
    "CLAN_POST_RECRUITER", 
    "CLAN_POST_RESERVIST", 
    "FORT_HEADER_CLANPROFILEBTNLBL", 
    "GLOBALMAPVIEW_LEVEL10", 
    "GLOBALMAPVIEW_LEVEL6", 
    "GLOBALMAPVIEW_LEVEL8", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_NOPROVINCE", 
    "GLOBALMAPVIEW_POPULARPRIMETIME", 
    "GLOBALMAPVIEW_PROMO_DESCRIPTION", 
    "GLOBALMAPVIEW_PROMO_HEADER", 
    "GLOBALMAPVIEW_PROMO_INFOLINK", 
    "GLOBALMAPVIEW_PROMO_MAPLINK", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_ENUM", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_WINS", 
    "GLOBALMAPVIEW_STATISTICS10_WINS_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_WINS_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_ENUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### notification.listeners.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.CLANS"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### notification.listeners.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.CLANS"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### notification.listeners.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.CLANS"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### notification.listeners.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.CLANS"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### notification.listeners.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.CLANS"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### notification.listeners.ChallengesStartDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChallengesStartDecorator__challenges", 
    "_ChallengesStartDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Python API and Object Model

### notification.listeners.ChallengesStartDecorator._getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator.decrementCounterOnHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ChallengesStartDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ChallengesStartDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator._getButtonsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator._getDefState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator._getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator._getTemplateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Python API and Object Model

### notification.listeners.ClanSingleAppDecorator.getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator.getApplicationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator.setClanEnterCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ClanSingleAppDecorator.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ClanSingleAppDecorator"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.ExchangeRateShowFormat

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ExchangeRateShowFormat._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ExchangeRateShowFormat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.FreeXpVehicleListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXpVehicleListener__DEFAULT_ENTITY_ID", 
    "_FreeXpVehicleListener__TEMPLATE", 
    "_FreeXpVehicleListener__TYPE", 
    "_FreeXpVehicleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.FreeXpVehicleListener._FreeXpVehicleListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.FreeXpVehicleListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.FreeXpVehicleListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.FreeXpVehicleListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.FreeXpVehicleListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.FreeXpVehicleListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication, Store and Purchases

### notification.listeners.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Social Features and Communication

### notification.listeners.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### notification.listeners.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Networking and Protocols

### notification.listeners.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.IS_BATTLE_PASS_START_NOTIFICATION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isBattlePassStarted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### notification.listeners.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### notification.listeners.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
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

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.MessageDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.NOTIFICATION_TYPE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

NotificationData(entityID, savedData, priorityLevel, entity)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData.entity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData.entityID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData.priorityLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.NotificationData.savedData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.PM3NotificationListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PM3NotificationListener__allCampaignsSwitcherNotify", 
    "_PM3NotificationListener__campaignSwitcherNotify", 
    "_PM3NotificationListener__eventsCache", 
    "_PM3NotificationListener__getCampaignName", 
    "_PM3NotificationListener__lobbyContext", 
    "_PM3NotificationListener__missionSwitcherNotify", 
    "_PM3NotificationListener__onServerSettingsChange", 
    "_PM3NotificationListener__onSettingsCacheSynced", 
    "_PM3NotificationListener__operationSwitcherNotify", 
    "_PM3NotificationListener__pushMessage", 
    "_PM3NotificationListener__settingsCache", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__allCampaignsSwitcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__campaignSwitcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__getCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__missionSwitcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__onSettingsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__operationSwitcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### notification.listeners.PM3NotificationListener._PM3NotificationListener__pushMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (text, priority, messageType, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.PM3NotificationListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.PM3NotificationListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3NotificationListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.PM3QuestDecorator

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### notification.listeners.PM3QuestDecorator._getBtnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PM3QuestDecorator._getButtonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PM3QuestDecorator._updateButtonsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PM3QuestDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PM3QuestDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PM3QuestDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### notification.listeners.PrbInvitesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PrbInvitesListener__addInvites", 
    "_PrbInvitesListener__onInventoryUpdated", 
    "_PrbInvitesListener__onInviteListInited", 
    "_PrbInvitesListener__onInviteListModified", 
    "_PrbInvitesListener__updateInvites", 
    "onDequeued", 
    "onEnqueued", 
    "onPrbEntitySwitched", 
    "onTeamStatesReceived", 
    "onUnitFlagsChanged", 
    "prbInvites", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener._PrbInvitesListener__addInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInventoryUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener._PrbInvitesListener__updateInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Matchmaker and Matchmaking

### notification.listeners.PrbInvitesListener.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Matchmaker and Matchmaking

### notification.listeners.PrbInvitesListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Equipment and Consumables

### notification.listeners.PrbInvitesListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.PrbInvitesListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.PrbInvitesListener"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.ProgressiveRewardListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ProgressiveRewardListener__lobbyContext", 
    "_ProgressiveRewardListener__onServerSettingsChange", 
    "_ProgressiveRewardListener__update", 
    "_ProgressiveRewardListener__widgetWasShown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ProgressiveRewardListener"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ProgressiveRewardListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__widgetWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ProgressiveRewardListener"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### notification.listeners.ProgressiveRewardListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ProgressiveRewardListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.ProgressiveRewardListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.ProgressiveRewardListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### notification.listeners.SeniorityAwardsManualClaimListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SeniorityAwardsManualClaimListener__ENTITY_ID", 
    "_SeniorityAwardsManualClaimListener__NotifyHandler", 
    "_SeniorityAwardsManualClaimListener__TEMPLATE", 
    "_SeniorityAwardsManualClaimListener__TYPE", 
    "_SeniorityAwardsManualClaimListener__limitedUIController", 
    "_SeniorityAwardsManualClaimListener__seniorityAwardCtrl", 
    "_SeniorityAwardsManualClaimListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__NotifyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener"
}

### notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsManualClaimListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsManualClaimListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SeniorityAwardsTokenListener__DAYS_BETWEEN_NOTIFICATIONS", 
    "_SeniorityAwardsTokenListener__ENTITY_ID", 
    "_SeniorityAwardsTokenListener__TEMPLATE", 
    "_SeniorityAwardsTokenListener__TYPE", 
    "_SeniorityAwardsTokenListener__isFirstEntry", 
    "_SeniorityAwardsTokenListener__itemsCache", 
    "_SeniorityAwardsTokenListener__onBalanceUpdate", 
    "_SeniorityAwardsTokenListener__onUpdated", 
    "_SeniorityAwardsTokenListener__seniorityAwardCtrl", 
    "_SeniorityAwardsTokenListener__tryNotify", 
    "_SeniorityAwardsTokenListener__updateLastShownTimestamp", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__isFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__updateLastShownTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priority, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsTokenListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SeniorityAwardsVehicleSelectionListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SeniorityAwardsVehicleSelectionListener__ENTITY_ID", 
    "_SeniorityAwardsVehicleSelectionListener__PRIORITY", 
    "_SeniorityAwardsVehicleSelectionListener__TEMPLATE", 
    "_SeniorityAwardsVehicleSelectionListener__TYPE", 
    "_SeniorityAwardsVehicleSelectionListener__onUpdated", 
    "_SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged", 
    "_SeniorityAwardsVehicleSelectionListener__seniorityAwardCtrl", 
    "_SeniorityAwardsVehicleSelectionListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priority, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SeniorityAwardsVehicleSelectionListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.SwitchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.SwitchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.SwitchState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.listeners.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.UsersInfoHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### notification.listeners.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### notification.listeners.VehSkillTreePerkAvailableDecorator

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.VehSkillTreePerkAvailableDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.VehSkillTreePerkAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.VehSkillTreePerkAvailableDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.VehiclePostProgressionUnlockListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehiclePostProgressionUnlockListener__itemsCache", 
    "_VehiclePostProgressionUnlockListener__onVehicleBecomeElite", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication, Vehicles

### notification.listeners.VehiclePostProgressionUnlockListener._VehiclePostProgressionUnlockListener__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicleIntCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication, Vehicles

### notification.listeners.VehiclePostProgressionUnlockListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication, Vehicles

### notification.listeners.VehiclePostProgressionUnlockListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication, Vehicles

### notification.listeners.WGNCPopUpDecorator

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator._makeButtonsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners.WGNCPopUpDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.WGNCPopUpDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### notification.listeners._ClanPersonalInvitesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanPersonalInvitesListener__updateNotificationsByTypes", 
    "_INVITES_ENTITY_ID", 
    "_addMultiNotification", 
    "_addSingleNotification", 
    "_canBeShown", 
    "_getMultiNotification", 
    "_getNewReceivedItemType", 
    "_onProxyDataItemShow", 
    "_removeAllNotifications", 
    "_updateAllNotifications", 
    "onAccountClanProfileChanged", 
    "onAccountWebVitalInfoChanged", 
    "onClanInvitesStateChanged"
  ], 
  "bases": [
    "notification.listeners._ClanNotificationsCommonListener"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._ClanPersonalInvitesListener__updateNotificationsByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._addMultiNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._addSingleNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._getMultiNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._getNewReceivedItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._onProxyDataItemShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._removeAllNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener._updateAllNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener.onAccountWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._ClanPersonalInvitesListener.onClanInvitesStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteIds, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### notification.listeners._FUNCTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

function

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.findActiveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### notification.listeners.getFreeXpEarningVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### notification.listeners.isSeniorityAwardsSystemNotificationShowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.listeners.partial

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.listeners.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

## Relationships

- notification.listeners.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.writePreferences (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.getWgcPublication (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_PROPERTY** -> notification.listeners.ILoginManager.servers (Runtime property descriptor)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.fini (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_PROPERTY** -> notification.listeners.ILoginManager.isWgcSteam (Runtime property descriptor)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.tryWgcLogin (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.clearToken2Preference (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_PROPERTY** -> notification.listeners.ILoginManager.wgcAvailable (Runtime property descriptor)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.clearPreferences (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.initiateRelogin (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.init (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.stopWgc (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.getPreference (Runtime class dictionary)
- notification.listeners.ILoginManager - **DECLARES_METHOD** -> notification.listeners.ILoginManager.initiateLogin (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.config (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.listeners.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.listeners.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- notification.listeners.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.PrbInvitesListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PrbInvitesListener - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener._PrbInvitesListener__updateInvites (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener._PrbInvitesListener__addInvites (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_PROPERTY** -> notification.listeners.PrbInvitesListener.prbInvites (Runtime property descriptor)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListModified (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.stop (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener._PrbInvitesListener__onInventoryUpdated (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.onTeamStatesReceived (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.start (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListInited (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.onEnqueued (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.onUnitFlagsChanged (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.onPrbEntitySwitched (Runtime class dictionary)
- notification.listeners.PrbInvitesListener - **DECLARES_METHOD** -> notification.listeners.PrbInvitesListener.onDequeued (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator._make (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator.getType (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator._getButtonState (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- notification.listeners.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- notification.listeners.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- notification.listeners.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- notification.listeners.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- notification.listeners.IGlobalListener - **DECLARES_METHOD** -> notification.listeners.IGlobalListener.startGlobalListening (Runtime class dictionary)
- notification.listeners.IGlobalListener - **DECLARES_METHOD** -> notification.listeners.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- notification.listeners.IGlobalListener - **DECLARES_METHOD** -> notification.listeners.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- notification.listeners.IGlobalListener - **DECLARES_METHOD** -> notification.listeners.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener.start (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener.stop (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__onSettingsCacheSynced (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__allCampaignsSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__getCampaignName (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__pushMessage (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__operationSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__campaignSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener - **DECLARES_METHOD** -> notification.listeners.PM3NotificationListener._PM3NotificationListener__missionSwitcherNotify (Runtime class dictionary)
- notification.listeners.NotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- notification.listeners.NotificationData - **DECLARES_PROPERTY** -> notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- notification.listeners.NotificationData - **DECLARES_METHOD** -> notification.listeners.NotificationData._make (Runtime class dictionary)
- notification.listeners.NotificationData - **DECLARES_PROPERTY** -> notification.listeners.NotificationData.entity (Runtime property descriptor)
- notification.listeners.NotificationData - **DECLARES_METHOD** -> notification.listeners.NotificationData._replace (Runtime class dictionary)
- notification.listeners.NotificationData - **DECLARES_METHOD** -> notification.listeners.NotificationData._asdict (Runtime class dictionary)
- notification.listeners.NotificationData - **DECLARES_PROPERTY** -> notification.listeners.NotificationData.savedData (Runtime property descriptor)
- notification.listeners.NotificationData - **DECLARES_PROPERTY** -> notification.listeners.NotificationData.entityID (Runtime property descriptor)
- notification.listeners.PM3QuestDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator._getButtonType (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator.clear (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator._getBtnState (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator - **DECLARES_METHOD** -> notification.listeners.PM3QuestDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- notification.listeners.range - **DECLARES_METHOD** -> notification.listeners.range.count (Runtime class dictionary)
- notification.listeners.range - **DECLARES_METHOD** -> notification.listeners.range.index (Runtime class dictionary)
- notification.listeners.range - **DECLARES_PROPERTY** -> notification.listeners.range.stop (Runtime property descriptor)
- notification.listeners.range - **DECLARES_PROPERTY** -> notification.listeners.range.start (Runtime property descriptor)
- notification.listeners.range - **DECLARES_PROPERTY** -> notification.listeners.range.step (Runtime property descriptor)
- notification.listeners.range - **DECLARES_METHOD** -> notification.listeners.range._newrange__getitem_slice (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._createDecorator (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__updateLastShownTimestamp (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__isFirstEntry (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onUpdated (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__tryNotify (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onBalanceUpdate (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsTokenListener._createNotificationData (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.ProgressiveRewardListener - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__widgetWasShown (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardListener.stop (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardListener.start (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__update (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> uuid (Runtime module namespace reference)
- notification.listeners.BattleMattersReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._make (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._getEvents (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._unsubscribe (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.isPinned (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator.clear (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._subscribe (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattleMattersReminderDecorator._getButtonState (Runtime class dictionary)
- notification.listeners.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> notification.listeners.IEventsCache.dailyQuests (Runtime property descriptor)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getGroups (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> notification.listeners.IEventsCache.prefetcher (Runtime property descriptor)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.fini (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getActiveQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getAllQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> notification.listeners.IEventsCache.questsProgress (Runtime property descriptor)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getCompensation (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getBattleQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> notification.listeners.IEventsCache.isStarted (Runtime property descriptor)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getCurrentEvents (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.start (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getPremiumQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getMotiveQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getDailyQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> notification.listeners.IEventsCache.waitForSync (Runtime property descriptor)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.stop (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getActionEntities (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getRankedQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.init (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getAllEvents (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.clear (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getHiddenQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuestByID (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getAffectedAction (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getProgressiveReward (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getRentAction (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getEvents (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getEconomicsAction (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getActions (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.update (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getPersonalMissions (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getItemAction (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getBoosterAction (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- notification.listeners.IEventsCache - **DECLARES_METHOD** -> notification.listeners.IEventsCache.getFutureEvents (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator._make (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator.getType (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator.update (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator._makeButtonsLayout (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator.getOrder (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator - **DECLARES_METHOD** -> notification.listeners.WGNCPopUpDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ExchangeRateShowFormat - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.listeners.ExchangeRateShowFormat - **DECLARES_METHOD** -> notification.listeners.ExchangeRateShowFormat._member_type_ (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.fini (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getUserName (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.clear (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getUserTags (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getUserRating (Runtime class dictionary)
- notification.listeners.UsersInfoHelper - **DECLARES_METHOD** -> notification.listeners.UsersInfoHelper.getContact (Runtime class dictionary)
- notification.listeners.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.CLANS - **DECLARES_METHOD** -> notification.listeners.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- notification.listeners.CLANS - **DECLARES_METHOD** -> notification.listeners.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- notification.listeners.CLANS - **DECLARES_METHOD** -> notification.listeners.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- notification.listeners.CLANS - **DECLARES_METHOD** -> notification.listeners.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- notification.listeners.CLANS - **DECLARES_METHOD** -> notification.listeners.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsManualClaimListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__tryNotify (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__NotifyHandler (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsManualClaimListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsManualClaimListener.start (Runtime class dictionary)
- notification.listeners.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter - **DECLARES_METHOD** -> notification.listeners.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.VehiclePostProgressionUnlockListener - **DECLARES_METHOD** -> notification.listeners.VehiclePostProgressionUnlockListener.start (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener - **DECLARES_METHOD** -> notification.listeners.VehiclePostProgressionUnlockListener._VehiclePostProgressionUnlockListener__onVehicleBecomeElite (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener - **DECLARES_METHOD** -> notification.listeners.VehiclePostProgressionUnlockListener.stop (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **INHERITS** -> notification.listeners._ClanNotificationsCommonListener (Runtime class __bases__)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener.onClanInvitesStateChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._getMultiNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener - **DECLARES_METHOD** -> notification.listeners._ClanPersonalInvitesListener._ClanPersonalInvitesListener__updateNotificationsByTypes (Runtime class dictionary)
- notification.listeners.SwitchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.listeners.SwitchState - **DECLARES_METHOD** -> notification.listeners.SwitchState._member_type_ (Runtime class dictionary)
- notification.listeners.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator._make (Runtime class dictionary)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator.getType (Runtime class dictionary)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator.update (Runtime class dictionary)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator.getOrder (Runtime class dictionary)
- notification.listeners.MessageDecorator - **DECLARES_METHOD** -> notification.listeners.MessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- notification.listeners.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.listeners.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.ClanSingleAppDecorator - **INHERITS** -> notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator._getText (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.setUserName (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.getApplicationID (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator._getButtonsStates (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator._getDefState (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.setClanEnterCooldown (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.getAccountID (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleAppDecorator.getUserName (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onUpdated (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener._createDecorator (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener._createNotificationData (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__tryNotify (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.FreeXpVehicleListener - **DECLARES_METHOD** -> notification.listeners.FreeXpVehicleListener.start (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener - **DECLARES_METHOD** -> notification.listeners.FreeXpVehicleListener.stop (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener - **DECLARES_METHOD** -> notification.listeners.FreeXpVehicleListener._FreeXpVehicleListener__tryNotify (Runtime class dictionary)
- notification.listeners.BattlePassListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangeRanked (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__notifyExtraWillEndSoon (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushEpicBattleModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushEnabled (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushBattleRoyaleEnableChange (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__checkAndNotify (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener.stop (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__checkAndNotifyOtherBattleTypes (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangedForArenaBonusType (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushComp7ModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__notifyStartExtra (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__onEventNotification (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushFinished (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushComp7LightModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__initArenaBonusTypeEnabledStates (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushStarted (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener.start (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__onBattlePassSettingsChange (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__onSeasonStateChange (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__pushPause (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__notifyGamemodeEnabled (Runtime class dictionary)
- notification.listeners.BattlePassListener - **DECLARES_METHOD** -> notification.listeners.BattlePassListener._BattlePassListener__notifyFinishExtra (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.listeners.VehSkillTreePerkAvailableDecorator.isPinned (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.listeners.VehSkillTreePerkAvailableDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.listeners.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.listeners.VehSkillTreePerkAvailableDecorator.getType (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator - **DECLARES_METHOD** -> notification.listeners.VehSkillTreePerkAvailableDecorator.getGroup (Runtime class dictionary)
- notification.listeners.GoldExchangeRatesDiscountsListener - **INHERITS** -> notification.listeners.BaseExchangeRateWithDiscountsListener (Runtime class __bases__)
- notification.listeners.GoldExchangeRatesDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.GoldExchangeRatesDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.BaseReminderListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onEventNotification (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__clearNotifiers (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isNotificationNeeded (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener.stop (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onNotifierUpdate (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotification (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isFinishNotificationActive (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__removeNotifier (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener.start (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__tryNotify (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__getTimeToStart (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__setNotificationShown (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotifier (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassLockButtonDecorator._make (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassLockButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener._RecruitReminderListener__onAccountSettingsChanging (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener.stop (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener._RecruitReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener.start (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener._cmpNotifications (Runtime class dictionary)
- notification.listeners.RecruitReminderListener - **DECLARES_METHOD** -> notification.listeners.RecruitReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners._FeatureState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.SeniorityAwardsDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.isPinned (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.getType (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsDecorator.getGroup (Runtime class dictionary)
- notification.listeners.C11nProgressiveItemDecorator - **INHERITS** -> notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.listeners.C11nProgressiveItemDecorator - **DECLARES_METHOD** -> notification.listeners.C11nProgressiveItemDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.C11nProgressiveItemDecorator - **DECLARES_METHOD** -> notification.listeners.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip (Runtime class dictionary)
- notification.listeners._WGNCListener - **INHERITS** -> notification.listeners._WGNCNotificationListener (Runtime class __bases__)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener.onProviderEnabled (Runtime class dictionary)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener._WGNCListener__onItemShowByAction (Runtime class dictionary)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener.stop (Runtime class dictionary)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener.start (Runtime class dictionary)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener._WGNCListener__onItemUpdatedByAction (Runtime class dictionary)
- notification.listeners._WGNCListener - **DECLARES_METHOD** -> notification.listeners._WGNCListener._WGNCListener__onItemShowByDefault (Runtime class dictionary)
- notification.listeners.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- notification.listeners.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.parseOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isFinished (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_PROPERTY** -> notification.listeners.IWinbackController.winbackPromoURL (Runtime property descriptor)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.getQuestType (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.getQuestIdx (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_PROPERTY** -> notification.listeners.IWinbackController.winbackConfig (Runtime property descriptor)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isEnabled (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_PROPERTY** -> notification.listeners.IWinbackController.winbackQuests (Runtime property descriptor)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isWinbackQuest (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isPromoEnabled (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isModeAvailable (Runtime class dictionary)
- notification.listeners.IWinbackController - **DECLARES_METHOD** -> notification.listeners.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.fini (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isEnabled (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.init (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isFinished (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_PROPERTY** -> notification.listeners.IBattleMattersController.progressWatcher (Runtime property descriptor)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isActive (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.showAwardView (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isPaused (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController - **DECLARES_METHOD** -> notification.listeners.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- notification.listeners.FreeXPVehicleObtainedDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator._make (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator.getType (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator._getEvents (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator - **DECLARES_METHOD** -> notification.listeners.FreeXPVehicleObtainedDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- notification.listeners.ClanListener - **DECLARES_METHOD** -> notification.listeners.ClanListener.startClanListening (Runtime class dictionary)
- notification.listeners.ClanListener - **DECLARES_METHOD** -> notification.listeners.ClanListener.stopClanListening (Runtime class dictionary)
- notification.listeners.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ISteamCompletionController - **DECLARES_METHOD** -> notification.listeners.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- notification.listeners.ISteamCompletionController - **DECLARES_METHOD** -> notification.listeners.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- notification.listeners.ISteamCompletionController - **DECLARES_PROPERTY** -> notification.listeners.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- notification.listeners.ISteamCompletionController - **DECLARES_PROPERTY** -> notification.listeners.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- notification.listeners.ISteamCompletionController - **DECLARES_PROPERTY** -> notification.listeners.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- notification.listeners.ISteamCompletionController - **DECLARES_PROPERTY** -> notification.listeners.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- notification.listeners.ProgressiveRewardDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardDecorator._make (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardDecorator.getType (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardDecorator.update (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator - **DECLARES_METHOD** -> notification.listeners.ProgressiveRewardDecorator.getGroup (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **INHERITS** -> notification.listeners._WGNCNotificationListener (Runtime class __bases__)
- notification.listeners._ClanNotificationsCommonListener - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._getNotMarkedItemsByType (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener.stop (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._getStoredReceivedItems (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener.start (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener.onClanEnableChanged (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._removeNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener - **DECLARES_METHOD** -> notification.listeners._ClanNotificationsCommonListener._getMultiNotification (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onUserActionReceived (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequests (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener.stop (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsUpdated (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onPluginDisconnected (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener.start (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__setRequest (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequest (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener - **DECLARES_METHOD** -> notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsAdded (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionsLockButtonDecorator._make (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionsLockButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- notification.listeners.RecertificationFormStateListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.RecertificationFormStateListener - **DECLARES_METHOD** -> notification.listeners.RecertificationFormStateListener.start (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener - **DECLARES_METHOD** -> notification.listeners.RecertificationFormStateListener.stop (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener - **DECLARES_METHOD** -> notification.listeners.RecertificationFormStateListener._RecertificationFormStateListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener - **DECLARES_METHOD** -> notification.listeners.RecertificationFormStateListener._getState (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsStateListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsStateListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__checkLastEventState (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPauseFinished (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsStateListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPause (Runtime class dictionary)
- notification.listeners.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- notification.listeners.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- notification.listeners.defaultdict - **DECLARES_METHOD** -> notification.listeners.defaultdict.copy (Runtime class dictionary)
- notification.listeners.CLAN_APPLICATION_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.EmailConfirmationReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.EmailConfirmationReminderListener - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__removeNotify (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderListener.stop (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderListener.start (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.RecruitReminderMessageDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.RecruitReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.RecruitReminderMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.RecruitReminderMessageDecorator.update (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.RecruitReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.setSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.update (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.fini (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.getVersion (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.setVersion (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_PROPERTY** -> notification.listeners.ISettingsCache.waitForSync (Runtime property descriptor)
- notification.listeners.ISettingsCache - **DECLARES_PROPERTY** -> notification.listeners.ISettingsCache.settings (Runtime property descriptor)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.clear (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.setSectionSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.getSetting (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.isSynced (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.getSectionSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.init (Runtime class dictionary)
- notification.listeners.ISettingsCache - **DECLARES_METHOD** -> notification.listeners.ISettingsCache.delSettings (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._onEqueued (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._getButtonType (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._updateButtons (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._make (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator.clear (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._onDequeued (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._getBtnState (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator.update (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._viewLoaded (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator - **DECLARES_METHOD** -> notification.listeners.LockButtonMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.listeners.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.BattleMatters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.VehicleSelectionNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> notification.listeners.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> notification.listeners.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeFirstEntryDecorator.getType (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IEventsNotificationsController - **DECLARES_METHOD** -> notification.listeners.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageFinishDecorator - **INHERITS** -> notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.listeners.IntegratedAuctionStageFinishDecorator - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionStageFinishDecorator.getType (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageFinishDecorator - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionStageFinishDecorator._makeEntity (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.EasyTankEquipStateListener - **DECLARES_METHOD** -> notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPause (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener - **DECLARES_METHOD** -> notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__checkLastState (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener - **DECLARES_METHOD** -> notification.listeners.EasyTankEquipStateListener.stop (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener - **DECLARES_METHOD** -> notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPauseFinished (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener - **DECLARES_METHOD** -> notification.listeners.EasyTankEquipStateListener.start (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> logging (Runtime module namespace reference)
- notification.listeners.PetSystemDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PetSystemDecorator - **DECLARES_METHOD** -> notification.listeners.PetSystemDecorator._make (Runtime class dictionary)
- notification.listeners.PetSystemDecorator - **DECLARES_METHOD** -> notification.listeners.PetSystemDecorator.clear (Runtime class dictionary)
- notification.listeners.PetSystemDecorator - **DECLARES_METHOD** -> notification.listeners.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PetSystemDecorator - **DECLARES_METHOD** -> notification.listeners.PetSystemDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PetSystemDecorator - **DECLARES_METHOD** -> notification.listeners.PetSystemDecorator._changeHangarSpace (Runtime class dictionary)
- notification.listeners.CoinsNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.CoinsNotificationLogger - **DECLARES_METHOD** -> notification.listeners.CoinsNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.CoinsNotificationLogger - **DECLARES_METHOD** -> notification.listeners.CoinsNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.sessionDuration (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.getKickAtTime (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isParentControlActive (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.battlesCount (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.lastBanMsg (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_METHOD** -> notification.listeners.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- notification.listeners.IGameSessionController - **DECLARES_PROPERTY** -> notification.listeners.IGameSessionController.isAdult (Runtime property descriptor)
- notification.listeners.ChallengesReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._make (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__update (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator - **DECLARES_METHOD** -> notification.listeners.ChallengesReminderDecorator._getEvents (Runtime class dictionary)
- notification.listeners.LowPriorityDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners - **IMPORTS** -> weakref (Runtime module namespace reference)
- notification.listeners.MapboxButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__update (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.listeners.MapboxButtonDecorator._make (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.listeners.MapboxButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator - **DECLARES_METHOD** -> notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator - **INHERITS** -> notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.listeners.ClanAppsDecorator - **DECLARES_METHOD** -> notification.listeners.ClanAppsDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator - **DECLARES_METHOD** -> notification.listeners.ClanAppsDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator - **DECLARES_METHOD** -> notification.listeners.ClanAppsDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener._createDecorator (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener.stop (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._exchangeRate (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountInformation (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._discountPercent (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener.start (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener._createNotificationData (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__tryNotify (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountShowFormat (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_METHOD** -> notification.listeners.BaseExchangeRateWithDiscountsListener._onUpdate (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountEndTime (Runtime property descriptor)
- notification.listeners.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ILimitedUIController - **DECLARES_PROPERTY** -> notification.listeners.ILimitedUIController.isInited (Runtime property descriptor)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.stopObserves (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.completeRule (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.completeAllRules (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_PROPERTY** -> notification.listeners.ILimitedUIController.isEnabled (Runtime property descriptor)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.startObserves (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_PROPERTY** -> notification.listeners.ILimitedUIController.version (Runtime property descriptor)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.stopObserve (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_PROPERTY** -> notification.listeners.ILimitedUIController.configVersion (Runtime property descriptor)
- notification.listeners.ILimitedUIController - **DECLARES_METHOD** -> notification.listeners.ILimitedUIController.startObserve (Runtime class dictionary)
- notification.listeners.ILimitedUIController - **DECLARES_PROPERTY** -> notification.listeners.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.listeners.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.changeSpace (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getWaitingWorker (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.createBattle (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.switchAccountEntity (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.attachCursor (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getAppStateID (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.fini (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.createLobby (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.detachCursor (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.showLobby (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getSpaceID (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.syncCursor (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.destroyLobby (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getDefBattleApp (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.init (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.getApp (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.handleKey (Runtime class dictionary)
- notification.listeners.IAppLoader - **DECLARES_METHOD** -> notification.listeners.IAppLoader.destroyBattle (Runtime class dictionary)
- notification.listeners.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_PROPERTY** -> notification.listeners.IChallengesController.systemConfig (Runtime property descriptor)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_PROPERTY** -> notification.listeners.IChallengesController.isEnabled (Runtime property descriptor)
- notification.listeners.IChallengesController - **DECLARES_PROPERTY** -> notification.listeners.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController - **DECLARES_METHOD** -> notification.listeners.IChallengesController.getChallenge (Runtime class dictionary)
- notification.listeners.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- notification.listeners.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isPaused (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getState (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isActive (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isBought (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.isVisible (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController - **DECLARES_METHOD** -> notification.listeners.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.listeners.ExchangeRateDiscountDecorator.isPinned (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.listeners.ExchangeRateDiscountDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.listeners.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.listeners.ExchangeRateDiscountDecorator.getType (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator - **DECLARES_METHOD** -> notification.listeners.ExchangeRateDiscountDecorator.getGroup (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageStartDecorator - **INHERITS** -> notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.listeners.IntegratedAuctionStageStartDecorator - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionStageStartDecorator.getType (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageStartDecorator - **DECLARES_METHOD** -> notification.listeners.IntegratedAuctionStageStartDecorator._makeEntity (Runtime class dictionary)
- notification.listeners.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners - **IMPORTS** -> gui.wgnc.settings (Runtime module namespace reference)
- notification.listeners.ClanInvitesDecorator - **INHERITS** -> notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.listeners.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanInvitesDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator - **INHERITS** -> notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.listeners.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesActionDecorator.setUserName (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesActionDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesActionDecorator._getName (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanInvitesActionDecorator.update (Runtime class dictionary)
- notification.listeners.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners._WGNCNotificationListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners._WGNCNotificationListener - **DECLARES_METHOD** -> notification.listeners._WGNCNotificationListener.onProviderEnabled (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__makeNotification (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener.stop (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__getMessageDecorator (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener.start (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSysMessageTypes (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSMType (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__onMessageReceived (Runtime class dictionary)
- notification.listeners.ServiceChannelListener - **DECLARES_METHOD** -> notification.listeners.ServiceChannelListener._ServiceChannelListener__needToLowerPriority (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator.isPinned (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator._make (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator.getType (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator.update (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator - **DECLARES_METHOD** -> notification.listeners.MissingEventsDecorator.getGroup (Runtime class dictionary)
- notification.listeners.SeniorityAwardsLogSpaces - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- notification.listeners.SeniorityAwardsLogSpaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.listeners.SeniorityAwardsLogSpaces - **DECLARES_METHOD** -> notification.listeners.SeniorityAwardsLogSpaces._member_type_ (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.all (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES - **DECLARES_METHOD** -> notification.listeners.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- notification.listeners.PrestigeListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener.stop (Runtime class dictionary)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener._PrestigeListener__tryNotify (Runtime class dictionary)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener._PrestigeListener__PRESTIGE_MESSAGES (Runtime class dictionary)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener.start (Runtime class dictionary)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener._PrestigeListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PrestigeListener - **DECLARES_METHOD** -> notification.listeners.PrestigeListener._PrestigeListener__onVehicleBecomeElite (Runtime class dictionary)
- notification.listeners.ClanAppActionDecorator - **INHERITS** -> notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.listeners.ClanAppActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanAppActionDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanAppActionDecorator - **DECLARES_METHOD** -> notification.listeners.ClanAppActionDecorator._getName (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.fini (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getDemountKits (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.clear (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getDiscount (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getDiscounts (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getDemountKit (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.init (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getGoodie (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- notification.listeners.IGoodiesCache - **DECLARES_METHOD** -> notification.listeners.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__update (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._make (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._getEvents (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.NotificationsListeners - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.NotificationsListeners - **DECLARES_METHOD** -> notification.listeners.NotificationsListeners.start (Runtime class dictionary)
- notification.listeners.NotificationsListeners - **DECLARES_METHOD** -> notification.listeners.NotificationsListeners.stop (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> json (Runtime module namespace reference)
- notification.listeners.UpgradeTrophyDeviceListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.UpgradeTrophyDeviceListener - **DECLARES_METHOD** -> notification.listeners.UpgradeTrophyDeviceListener.start (Runtime class dictionary)
- notification.listeners.UpgradeTrophyDeviceListener - **DECLARES_METHOD** -> notification.listeners.UpgradeTrophyDeviceListener.stop (Runtime class dictionary)
- notification.listeners.UpgradeTrophyDeviceListener - **DECLARES_METHOD** -> notification.listeners.UpgradeTrophyDeviceListener._UpgradeTrophyDeviceListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.listeners.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- notification.listeners.StatusTypes - **DECLARES_METHOD** -> notification.listeners.StatusTypes._member_type_ (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.releasePostponed (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.lock (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.clear (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.isExecuting (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.hasLock (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_PROPERTY** -> notification.listeners.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.unlock (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.append (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_PROPERTY** -> notification.listeners.INotificationWindowController.postponedCount (Runtime property descriptor)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.isEnabled (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.postponeActive (Runtime class dictionary)
- notification.listeners.INotificationWindowController - **DECLARES_METHOD** -> notification.listeners.INotificationWindowController.hasWindow (Runtime class dictionary)
- notification.listeners.PM4QuestDecorator - **INHERITS** -> notification.decorators.PM3QuestDecorator (Runtime class __bases__)
- notification.listeners.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._getRestrictions (Runtime class dictionary)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._getListeners (Runtime class dictionary)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._getCallbacks (Runtime class dictionary)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._unsubscribe (Runtime class dictionary)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._subscribe (Runtime class dictionary)
- notification.listeners.EventsHandler - **DECLARES_METHOD** -> notification.listeners.EventsHandler._getEvents (Runtime class dictionary)
- notification.listeners.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IEasyTankEquipController - **DECLARES_PROPERTY** -> notification.listeners.IEasyTankEquipController.config (Runtime property descriptor)
- notification.listeners.IEasyTankEquipController - **DECLARES_METHOD** -> notification.listeners.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- notification.listeners.ChallengesListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener._ChallengesListener__pushNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener.stop (Runtime class dictionary)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener._ChallengesListener__pushReminderNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener.start (Runtime class dictionary)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener._ChallengesListener__pushStartNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener - **DECLARES_METHOD** -> notification.listeners.ChallengesListener._ChallengesListener__hasReminderNotification (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.listeners.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.listeners.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.listeners.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController - **DECLARES_METHOD** -> notification.listeners.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._removeNotification (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicle (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__getCurrentViewVehicleCD (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicles (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__tryNotify (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._createDecorator (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener.stop (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener.start (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._createNotificationData (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__onVehicleXPUpdated (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener - **DECLARES_METHOD** -> notification.listeners.SkillTreePerkAvailableListener._notifyOrRemove (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.NDQSwitcherListener - **DECLARES_METHOD** -> notification.listeners.NDQSwitcherListener.start (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener - **DECLARES_METHOD** -> notification.listeners.NDQSwitcherListener._NDQSwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener - **DECLARES_METHOD** -> notification.listeners.NDQSwitcherListener.stop (Runtime class dictionary)
- notification.listeners.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getNotifications (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getFilterDefault (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setManualData (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getNotificationDefault (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setUIFlag (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getFilterDefaults (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._getValue (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.completeVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setCounters (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getFavorites (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.clearCache (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getCounters (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setNotifications (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._readSection (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getNewbieHints (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setNewbieHints (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._readUserSection (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.isCleanPC (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getBattleHints (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getUIFlag (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getFilter (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.rebindKey (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.convert (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setFavorites (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getSettingsDefault (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setBattleHints (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setFilter (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getManualData (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings._setValue (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.onSettingsChanging (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.clearVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings - **DECLARES_METHOD** -> notification.listeners.AccountSettings.setSessionSettings (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- notification.listeners.PostProgressionDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PostProgressionDecorator - **DECLARES_METHOD** -> notification.listeners.PostProgressionDecorator._make (Runtime class dictionary)
- notification.listeners.SYNC_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.GetClanInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- notification.listeners.GetClanInfoCtx - **DECLARES_METHOD** -> notification.listeners.GetClanInfoCtx.isCaching (Runtime class dictionary)
- notification.listeners.GetClanInfoCtx - **DECLARES_METHOD** -> notification.listeners.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- notification.listeners.GetClanInfoCtx - **DECLARES_METHOD** -> notification.listeners.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- notification.listeners.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.PrbInviteDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator._make (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.clear (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.getType (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_PROPERTY** -> notification.listeners.PrbInviteDecorator.prbInvites (Runtime property descriptor)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.update (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.getOrder (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator - **DECLARES_METHOD** -> notification.listeners.PrbInviteDecorator.getGroup (Runtime class dictionary)
- notification.listeners.CollectionsListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.CollectionsListener - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__pushCollectionsCustomMessage (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onCollectionsUpdatedEntryEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener.stop (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onCollectionsRenewEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._getEvents (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onEventNotification (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__NOTIFICATIONS (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__pushEnabled (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onCollectionStartEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__pushStarted (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener.start (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onCollectionsEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__pushDisabled (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__tryNotify (Runtime class dictionary)
- notification.listeners.CollectionsListener - **DECLARES_METHOD** -> notification.listeners.CollectionsListener._CollectionsListener__onAvailabilityChanged (Runtime class dictionary)
- notification.listeners.PERSONAL_EXCHANGE_RATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- notification.listeners.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> notification.listeners.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- notification.listeners.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> notification.listeners.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- notification.listeners.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> notification.listeners.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- notification.listeners.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> notification.listeners.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- notification.listeners.LootBoxSystemListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesDisabled (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onAvailabilityChanged (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushStarted (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onStatusChanged (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener.stop (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__tryNotify (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener.start (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushFinished (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener - **DECLARES_METHOD** -> notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesEnabled (Runtime class dictionary)
- notification.listeners.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.listeners.proto_getter - **DECLARES_METHOD** -> notification.listeners.proto_getter.get (Runtime class dictionary)
- notification.listeners.XpTranslationRatesDiscountsListener - **INHERITS** -> notification.listeners.BaseExchangeRateWithDiscountsListener (Runtime class __bases__)
- notification.listeners.XpTranslationRatesDiscountsListener - **DECLARES_PROPERTY** -> notification.listeners.XpTranslationRatesDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.C11nMessageDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._getIsLocked (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._updateButtons (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator.clear (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._getVehicle (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._onDequeued (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._changeHangarSpace (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator - **DECLARES_METHOD** -> notification.listeners.C11nMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- notification.listeners.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> notification.listeners.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- notification.listeners.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.listeners.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.listeners.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> notification.listeners.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- notification.listeners.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.listeners.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- notification.listeners.NotificationPathPart - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- notification.listeners.NotificationPathPart - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.listeners.NotificationPathPart - **DECLARES_METHOD** -> notification.listeners.NotificationPathPart._member_type_ (Runtime class dictionary)
- notification.listeners._NotificationListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners._NotificationListener - **DECLARES_METHOD** -> notification.listeners._NotificationListener.start (Runtime class dictionary)
- notification.listeners._NotificationListener - **DECLARES_METHOD** -> notification.listeners._NotificationListener.request (Runtime class dictionary)
- notification.listeners._NotificationListener - **DECLARES_METHOD** -> notification.listeners._NotificationListener.stop (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.FreeXpReserveSwitcherListener - **DECLARES_METHOD** -> notification.listeners.FreeXpReserveSwitcherListener._FreeXpReserveSwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener - **DECLARES_METHOD** -> notification.listeners.FreeXpReserveSwitcherListener.stop (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener - **DECLARES_METHOD** -> notification.listeners.FreeXpReserveSwitcherListener.start (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- notification.listeners.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_PROPERTY** -> notification.listeners.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController - **DECLARES_METHOD** -> notification.listeners.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.listeners.CollectionCustomMessageDecorator - **INHERITS** -> notification.decorators.CollectionsLockButtonDecorator (Runtime class __bases__)
- notification.listeners.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionCustomMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator - **DECLARES_METHOD** -> notification.listeners.CollectionCustomMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- notification.listeners.XMPP_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners._ClanAppsListener - **INHERITS** -> notification.listeners._ClanNotificationsCommonListener (Runtime class __bases__)
- notification.listeners._ClanAppsListener - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener.stop (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._ClanAppsListener__updateNotificationState (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener.onClanAppStateChanged (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener.onUserNamesReceived (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._getStoredReceivedItems (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._ClanAppsListener__addUserNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener - **DECLARES_METHOD** -> notification.listeners._ClanAppsListener._getMultiNotification (Runtime class dictionary)
- notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- notification.listeners.MissingEventsListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.MissingEventsListener - **DECLARES_METHOD** -> notification.listeners.MissingEventsListener.start (Runtime class dictionary)
- notification.listeners.MissingEventsListener - **DECLARES_METHOD** -> notification.listeners.MissingEventsListener._MissingEventsListener__onQueueUpdated (Runtime class dictionary)
- notification.listeners.MissingEventsListener - **DECLARES_METHOD** -> notification.listeners.MissingEventsListener.stop (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__removeListeners (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__addListeners (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder._createDecorator (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder.stop (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder.start (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__tryNotify (Runtime class dictionary)
- notification.listeners.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.listeners.Configs - **DECLARES_METHOD** -> notification.listeners.Configs._member_type_ (Runtime class dictionary)
- notification.listeners.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- notification.listeners.SimpleNotifier - **DECLARES_METHOD** -> notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator - **INHERITS** -> notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeLvlUpDecorator._make (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeLvlUpDecorator.clear (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeLvlUpDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator - **DECLARES_METHOD** -> notification.listeners.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator - **DECLARES_METHOD** -> notification.listeners.WinbackSelectableRewardReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.TankPremiumListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.TankPremiumListener - **DECLARES_METHOD** -> notification.listeners.TankPremiumListener._TankPremiumListener__onTankPremiumActiveChanged (Runtime class dictionary)
- notification.listeners.TankPremiumListener - **DECLARES_METHOD** -> notification.listeners.TankPremiumListener.stop (Runtime class dictionary)
- notification.listeners.TankPremiumListener - **DECLARES_METHOD** -> notification.listeners.TankPremiumListener._TankPremiumListener__removeListeners (Runtime class dictionary)
- notification.listeners.TankPremiumListener - **DECLARES_METHOD** -> notification.listeners.TankPremiumListener._TankPremiumListener__addListeners (Runtime class dictionary)
- notification.listeners.TankPremiumListener - **DECLARES_METHOD** -> notification.listeners.TankPremiumListener.start (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> notification.listeners.IItemsCache.items (Runtime property descriptor)
- notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- notification.listeners.IItemsCache - **DECLARES_METHOD** -> notification.listeners.IItemsCache.update (Runtime class dictionary)
- notification.listeners.IItemsCache - **DECLARES_METHOD** -> notification.listeners.IItemsCache.fini (Runtime class dictionary)
- notification.listeners.IItemsCache - **DECLARES_METHOD** -> notification.listeners.IItemsCache.init (Runtime class dictionary)
- notification.listeners.IItemsCache - **DECLARES_METHOD** -> notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator - **DECLARES_METHOD** -> notification.listeners.EmailConfirmationReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.BattleMattersTaskReminderListener - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isLongTimeWithoutProgress (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener.stop (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._getEvents (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onProgressReset (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onStateChanged (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isToday (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener.start (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onBackFromBattle (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isShowedToday (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener - **DECLARES_METHOD** -> notification.listeners.BattleMattersTaskReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.listeners.FriendshipRequestDecorator._make (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.listeners.FriendshipRequestDecorator.getType (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.listeners.FriendshipRequestDecorator.update (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.listeners.FriendshipRequestDecorator.getOrder (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator - **DECLARES_METHOD** -> notification.listeners.FriendshipRequestDecorator.getGroup (Runtime class dictionary)
- notification.listeners.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.RewardNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.RewardNotificationLogger - **DECLARES_METHOD** -> notification.listeners.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.RewardNotificationLogger - **DECLARES_METHOD** -> notification.listeners.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.SwitcherListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SwitcherListener - **DECLARES_METHOD** -> notification.listeners.SwitcherListener._SwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.SwitcherListener - **DECLARES_METHOD** -> notification.listeners.SwitcherListener.stop (Runtime class dictionary)
- notification.listeners.SwitcherListener - **DECLARES_METHOD** -> notification.listeners.SwitcherListener._SwitcherListener__fillCurrentStates (Runtime class dictionary)
- notification.listeners.SwitcherListener - **DECLARES_METHOD** -> notification.listeners.SwitcherListener.start (Runtime class dictionary)
- notification.listeners.SwitcherListener - **DECLARES_METHOD** -> notification.listeners.SwitcherListener._SwitcherListener__addMessage (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__tryNotify (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__removeListeners (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder._createDecorator (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__addListeners (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder.stop (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder - **DECLARES_METHOD** -> notification.listeners.BattlePassSwitchChapterReminder.start (Runtime class dictionary)
- notification.listeners.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- notification.listeners.C2DProgressionStyleDecorator - **INHERITS** -> notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.listeners.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.listeners.C2DProgressionStyleDecorator._getIsLocked (Runtime class dictionary)
- notification.listeners.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.listeners.C2DProgressionStyleDecorator.clear (Runtime class dictionary)
- notification.listeners.C2DProgressionStyleDecorator - **DECLARES_METHOD** -> notification.listeners.C2DProgressionStyleDecorator._getVehicle (Runtime class dictionary)
- notification.listeners._StateExtractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getDailyQuestsState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getDogTagsUnlockingState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getPlayerSubscriptionsState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getMapsTrainingState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getNDQState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getFreeXpReserveState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getPreferredMapsState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getPiggyBankState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getAdditionalBonusState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getCollectorVehicleState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getSquadPremiumState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getPremQuestsState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getW2gtState (Runtime class dictionary)
- notification.listeners._StateExtractor - **DECLARES_METHOD** -> notification.listeners._StateExtractor.getWeeklyQuestsState (Runtime class dictionary)
- notification.listeners._WGNCListenersContainer - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners._WGNCListenersContainer - **DECLARES_METHOD** -> notification.listeners._WGNCListenersContainer.start (Runtime class dictionary)
- notification.listeners._WGNCListenersContainer - **DECLARES_METHOD** -> notification.listeners._WGNCListenersContainer.stop (Runtime class dictionary)
- notification.listeners.WGNC_DATA_PROXY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.SeniorityAwardsStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.ClanSingleInviteDecorator - **INHERITS** -> notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._getText (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._getButtonsStates (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._getDefState (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator.getClanAbbrev (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator.getInviteID (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator - **DECLARES_METHOD** -> notification.listeners.ClanSingleInviteDecorator.getClanID (Runtime class dictionary)
- notification.listeners - **IMPORTS** -> time (Runtime module namespace reference)
- notification.listeners.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_PROPERTY** -> notification.listeners.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.update (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.clear (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext - **DECLARES_PROPERTY** -> notification.listeners.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.listeners.ILobbyContext - **DECLARES_METHOD** -> notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)