# gui.game_control.GameSessionController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.GameSessionController
- **Objects:** 167
- **Updated:** 2026-12-02 11:05:08

## Objects

### gui.game_control.GameSessionController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/GameSessionController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BattleParams", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameSessionController", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_DEBUG", 
    "Notifiable", 
    "NotificationPriorityLevel", 
    "PeriodicNotifier", 
    "R", 
    "SECONDS_IN_DAY", 
    "SM_TYPE", 
    "SimpleNotifier", 
    "SystemMessages", 
    "_BAN_RESTR", 
    "_checkForNegative", 
    "_checkForThisDay", 
    "_getSevUtc", 
    "_getSvrLocal", 
    "_getSvrLocalToday", 
    "_getSvrUtcToday", 
    "absolute_import", 
    "account_shared", 
    "backport", 
    "constants", 
    "dependency", 
    "division", 
    "events", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "prbEntityProperty", 
    "sys", 
    "text_styles", 
    "time", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.AcyclicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.AcyclicNotifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.AcyclicNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.BattleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.EVENT_BUS_SCOPE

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

### gui.game_control.GameSessionController.GameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "NOTIFY_PERIOD", 
    "PLAY_TIME_LEFT_NOTIFY", 
    "TIME_RESERVE", 
    "_DEFAULT_TIME_KEY", 
    "_GameSessionController__clearBanCallback", 
    "_GameSessionController__getBlockTimeLeft", 
    "_GameSessionController__getClosestNewDayNotification", 
    "_GameSessionController__getClosestPremiumNotification", 
    "_GameSessionController__getClosestSessionTimeNotification", 
    "_GameSessionController__getClosestTimeTillKickNotification", 
    "_GameSessionController__getCurfewBlockTime", 
    "_GameSessionController__getLockTimeBeforeBattle", 
    "_GameSessionController__getNearestCurfew", 
    "_GameSessionController__hangarGuiCtrl", 
    "_GameSessionController__loadBanCallback", 
    "_GameSessionController__notifyClient", 
    "_GameSessionController__notifyNewDay", 
    "_GameSessionController__notifyParentControlChanged", 
    "_GameSessionController__notifyPremiumTime", 
    "_GameSessionController__notifyTimeTillKick", 
    "_GameSessionController__onAccountChanged", 
    "_GameSessionController__onBanNotifyHandler", 
    "_GameSessionController__onParentControlChanged", 
    "_GameSessionController__onPlayLimitsChanged", 
    "_GameSessionController__onRestrictionsChanged", 
    "_GameSessionController__playLimits", 
    "_GameSessionController__regionals", 
    "_QUEUE_TYPE_TO_CONFIG_TIME_KEY", 
    "_gameRestrictions", 
    "_getDailyPlayHours", 
    "_getWeeklyPlayHours", 
    "_stats", 
    "_stop", 
    "battlesCount", 
    "fini", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getPlayTimeNotify", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "init", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "itemsCache", 
    "lastBanMsg", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onClientNotify", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onStrongholdDataChanged", 
    "onTimeTillBan", 
    "prbEntity", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameSessionController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__clearBanCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getBlockTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestNewDayNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestPremiumNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestSessionTimeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestTimeTillKickNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getLockTimeBeforeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getNearestCurfew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__loadBanCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyNewDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyParentControlChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLimit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyPremiumTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyTimeTillKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onAccountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onBanNotifyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onParentControlChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onPlayLimitsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onRestrictionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__playLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__regionals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._gameRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._getDailyPlayHours

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._getWeeklyPlayHours

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._stats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController._stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.GameSessionController.getPlayTimeNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.GameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onClientNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onNewDayNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController.onNotifyTimeTillKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController.onParentControlNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.GameSessionController.GameSessionController.onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.GameSessionController.GameSessionController.onStrongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.onTimeTillBan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.GameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.GameSessionController.IHangarGuiController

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.GameSessionController.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.GameSessionController.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.GameSessionController.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.ILobbyContext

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

### gui.game_control.GameSessionController.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.GameSessionController.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.GameSessionController.Notifiable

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.NotificationPriorityLevel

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

### gui.game_control.GameSessionController.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController.PeriodicNotifier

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.GameSessionController.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.PeriodicNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### gui.game_control.GameSessionController.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.GameSessionController.SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GameSessionController.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.GameSessionController._BAN_RESTR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._checkForNegative

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._checkForThisDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._getSevUtc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._getSvrLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._getSvrLocalToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController._getSvrUtcToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.GameSessionController.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.GameSessionController.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.GameSessionController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.GameSessionController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.game_control.GameSessionController.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- gui.game_control.GameSessionController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.GameSessionController.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.GameSessionController.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.GameSessionController - **IMPORTS** -> time (Runtime module namespace reference)
- gui.game_control.GameSessionController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.GameSessionController.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.GameSessionController.PeriodicNotifier - **DECLARES_METHOD** -> gui.game_control.GameSessionController.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameSessionController (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyTimeTillKick (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.sessionDuration (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__onAccountChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onPremiumNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.fini (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onNewDayNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onTimeTillBan (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._getDailyPlayHours (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onLobbyInited (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onParentControlNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController._gameRestrictions (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.init (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyPremiumTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.lastBanMsg (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyParentControlChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getBlockTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestSessionTimeNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__playLimits (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.battlesCount (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onDisconnected (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__regionals (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isParentControlActive (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__clearBanCallback (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestPremiumNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__onParentControlChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestNewDayNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyNewDay (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getPlayTimeNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onStrongholdDataChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__onBanNotifyHandler (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._stop (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onNotifyTimeTillKick (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController._stats (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__loadBanCallback (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getNearestCurfew (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__onRestrictionsChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyClient (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onPremiumTypeChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isAdult (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestTimeTillKickNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getKickAtTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__onPlayLimitsChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._GameSessionController__getLockTimeBeforeBattle (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.onClientNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.GameSessionController._getWeeklyPlayHours (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.GameSessionController.prbEntity (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.GameSessionController - **IMPORTS** -> account_shared (Runtime module namespace reference)
- gui.game_control.GameSessionController.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.GameSessionController.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.GameSessionController.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.GameSessionController.AcyclicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.game_control.GameSessionController.AcyclicNotifier - **DECLARES_METHOD** -> gui.game_control.GameSessionController.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.Notifiable - **DECLARES_METHOD** -> gui.game_control.GameSessionController.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable - **DECLARES_METHOD** -> gui.game_control.GameSessionController.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable - **DECLARES_METHOD** -> gui.game_control.GameSessionController.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable - **DECLARES_METHOD** -> gui.game_control.GameSessionController.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable - **DECLARES_METHOD** -> gui.game_control.GameSessionController.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.GameSessionController.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.GameSessionController.IGameSessionController.isAdult (Runtime property descriptor)
- gui.game_control.GameSessionController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.GameSessionController - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.GameSessionController - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.GameSessionController.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.game_control.GameSessionController.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.GameSessionController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.GameSessionController - **IMPORTS** -> Event (Runtime module namespace reference)