# holiday_ops.gui.game_control.gift_machine_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.gift_machine_controller
- **Objects:** 185
- **Updated:** 2026-12-02 11:18:32

## Objects

### holiday_ops.gui.game_control.gift_machine_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Configs", 
    "Event", 
    "EventManager", 
    "GiftMachineController", 
    "GuestsQuestsTokens", 
    "HolidayOps", 
    "HolidayOpsAtmospherePresenter", 
    "ICelebrityController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "ISystemMessages", 
    "MachineState", 
    "NotificationPriorityLevel", 
    "SCH_CLIENT_MSG_TYPE", 
    "SyncDataKeys", 
    "SystemMessages", 
    "_CAN_APPLY_COIN_STATES", 
    "_CAN_SKIP_ANIM_STATES", 
    "_LOOTBOXES_TOOLTIP_CONFIG_NAME", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getCoinID", 
    "getHolidayOpsSetting", 
    "logging", 
    "server_settings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_GiftMachineController__canApplyCoin", 
    "_GiftMachineController__canBuy", 
    "_GiftMachineController__canRedButtonPress", 
    "_GiftMachineController__canSkipAnim", 
    "_GiftMachineController__celebrityController", 
    "_GiftMachineController__clear", 
    "_GiftMachineController__hoController", 
    "_GiftMachineController__lobbyContext", 
    "_GiftMachineController__onDataUpdated", 
    "_GiftMachineController__onSettingsChanged", 
    "_GiftMachineController__showSysMessageMachineAvailable", 
    "_GiftMachineController__systemMessages", 
    "_GiftMachineController__updateApplyCoinState", 
    "_GiftMachineController__updateLootListInfo", 
    "_GiftMachineController__updateRedButtonState", 
    "_GiftMachineController__updateState", 
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "fini", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IGiftMachineController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canApplyCoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canRedButtonPress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canSkipAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__showSysMessageMachineAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateApplyCoinState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateRedButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canApplyCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canRedButtonPress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canSkipAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.getLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.goToBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyCoinVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyingCoinsAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isGiftMachineBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.machineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setInRequestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInRequest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.updateGiftMachineBusyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBusy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canApplyCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canRedButtonPress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canSkipAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.getLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.goToBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyCoinVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyingCoinsAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isGiftMachineBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.machineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setInRequestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInRequest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.updateGiftMachineBusyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBusy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.gift_machine_controller.MachineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BUYTOKENS", 
    "ERROR", 
    "IDLE", 
    "RAREREWARD", 
    "RAREREWARDPREQUEL", 
    "REWARD", 
    "REWARDPREQUEL", 
    "SKIPRAREREWARDPREQUEL", 
    "SKIPREWARDPREQUEL", 
    "SKIPSPECIALREWARDPREQUEL", 
    "SPECIALREWARD", 
    "SPECIALREWARDPREQUEL", 
    "SPECIALREWARDPREVIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.MachineState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.MachineState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller._LOOTBOXES_TOOLTIP_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootboxes_tooltip_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.gift_machine_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### holiday_ops.gui.game_control.gift_machine_controller.getCoinID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.gift_machine_controller.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.gift_machine_controller - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.MachineState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.MachineState - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.MachineState._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.Event - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.Event.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **INHERITS** -> holiday_ops.skeletons.game_control.IGiftMachineController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canRedButtonPress (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canBuy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateApplyCoinState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canSkipAnim (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__showSysMessageMachineAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateRedButtonState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canApplyCoin (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.Configs - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.Configs._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)