# gui.game_control.BoostersController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.BoostersController
- **Objects:** 170
- **Updated:** 2026-12-02 11:05:07

## Objects

### gui.game_control.BoostersController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/BoostersController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BOOSTER_CATEGORY_TO_BONUS_CAPS", 
    "BonusCapsConst", 
    "BoosterCategory", 
    "BoostersController", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IBoostersController", 
    "IGlobalListener", 
    "IGoodiesCache", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISystemMessages", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PeriodicNotifier", 
    "PrbAction", 
    "REQ_CRITERIA", 
    "SCH_CLIENT_MSG_TYPE", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "isDevTraining", 
    "listvalues", 
    "logging", 
    "serverSettingsChangeListener", 
    "settings", 
    "time_utils", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BonusCapsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoosterCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoosterCategory"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BoostersController__hangarGuiCtrl", 
    "_BoostersController__notifyBoosterTime", 
    "_BoostersController__onServerSettingsChanged", 
    "_BoostersController__onServerSettingsUpdate", 
    "_BoostersController__processFirstExpirationsNotification", 
    "_BoostersController__processNotifications", 
    "_BoostersController__processSoonExpirationsNotification", 
    "_BoostersController__timeTillNextClanReserveTick", 
    "_BoostersController__timeTillNextPersonalReserveTick", 
    "_BoostersController__updateSettings", 
    "_stop", 
    "_update", 
    "fini", 
    "getExpirableBoosters", 
    "goodiesCache", 
    "isGameModeSupported", 
    "itemsCache", 
    "lobbyContext", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint", 
    "systemMessages", 
    "updateGameModeStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBoostersController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController._BoostersController__notifyBoosterTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.BoostersController.BoostersController._BoostersController__processFirstExpirationsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.BoostersController.BoostersController._BoostersController__processNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.BoostersController.BoostersController._BoostersController__processSoonExpirationsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextClanReserveTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextPersonalReserveTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.BoostersController.BoostersController._BoostersController__updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.BoostersController.BoostersController._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.game_control.BoostersController.BoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.BoostersController.updateGameModeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.BoostersController.Configs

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

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.BoostersController.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Configs"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.BoostersController.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.IBoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IBoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IBoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.BoostersController.IBoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.BoostersController.IBoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IBoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IGlobalListener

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, User Interface

### gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, User Interface

### gui.game_control.BoostersController.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.BoostersController.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.BoostersController.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.IItemsCache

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

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.BoostersController.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.BoostersController.ILobbyContext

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

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.BoostersController.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.BoostersController.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.BoostersController.ISystemMessages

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.Notifiable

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

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.BoostersController.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.BoostersController.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.BoostersController.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.BoostersController.PeriodicNotifier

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

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.BoostersController.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.PeriodicNotifier"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### gui.game_control.BoostersController.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.BoostersController.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.BoostersController.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.BoostersController.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.BoostersController.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController._logger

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

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.game_control.BoostersController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.BoostersController.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.BoostersController.isDevTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.BoostersController.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.BoostersController.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.BoostersController.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components

## Relationships

- gui.game_control.BoostersController.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.BoostersController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.BoostersController.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.BoostersController.PeriodicNotifier - **DECLARES_METHOD** -> gui.game_control.BoostersController.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.fini (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.clear (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.init (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **INHERITS** -> skeletons.gui.game_control.IBoostersController (Runtime class __bases__)
- gui.game_control.BoostersController.BoostersController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._update (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._stop (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__updateSettings (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.updateGameModeStatus (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.fini (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__processNotifications (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.selectRandomBattle (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__processFirstExpirationsNotification (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.isGameModeSupported (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsUpdate (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextPersonalReserveTick (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.onLobbyInited (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__notifyBoosterTime (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController.onDisconnected (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextClanReserveTick (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoostersController._BoostersController__processSoonExpirationsNotification (Runtime class dictionary)
- gui.game_control.BoostersController - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.BoostersController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.BoostersController.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.BoostersController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.BoostersController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.BoostersController.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.BoostersController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.BoostersController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.IBoostersController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BoostersController.IBoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController - **DECLARES_METHOD** -> gui.game_control.BoostersController.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.game_control.BoostersController - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.BoostersController.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.Notifiable - **DECLARES_METHOD** -> gui.game_control.BoostersController.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable - **DECLARES_METHOD** -> gui.game_control.BoostersController.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable - **DECLARES_METHOD** -> gui.game_control.BoostersController.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable - **DECLARES_METHOD** -> gui.game_control.BoostersController.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable - **DECLARES_METHOD** -> gui.game_control.BoostersController.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.BoostersController - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.BoostersController.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.BoostersController.BoosterCategory - **DECLARES_METHOD** -> gui.game_control.BoostersController.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.BoostersController.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.BoostersController.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.BoostersController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.BoostersController.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.BoostersController.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.BoostersController.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.BoostersController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.BoostersController - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.BoostersController.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.BoostersController.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.BoostersController.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.BoostersController.Configs - **DECLARES_METHOD** -> gui.game_control.BoostersController.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.BoostersController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController - **IMPORTS** -> Event (Runtime module namespace reference)