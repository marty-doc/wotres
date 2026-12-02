# last_stand.gui.register_additional_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.register_additional_params
- **Objects:** 89
- **Updated:** 2026-12-02 11:21:15

## Objects

### last_stand.gui.register_additional_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/register_additional_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ActionTypes", 
    "CONDITION_ICON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FUNCTIONAL_FLAG", 
    "HANGAR_TANK_SETUP_SLOT_CM", 
    "ILSController", 
    "LAZY_CHANNEL", 
    "LSConsumableTooltipBuilder", 
    "LSDailyQuestDecorationMap", 
    "LSFittingTypes", 
    "LSHitDirectionController", 
    "LSHitDirectionControllerPlayer", 
    "LSPrbInviteHtmlTextFormatter", 
    "LSTankSetupConstants", 
    "LS_CM_HANDLER_TYPE", 
    "LS_TOOLTIP_SET", 
    "LastStandEntity", 
    "OpenTabWebApi", 
    "PANEL_SLOT_TOOLTIPS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "QUEUE_TYPE", 
    "SoftException", 
    "TANK_SETUP_CARD_CM", 
    "TANK_SETUP_SLOT_CM", 
    "_ACTION_MAP", 
    "_CHANNEL_LAZY_ORDER", 
    "_LAZY_CLIENT_IDS", 
    "_SECTION_TO_FITTING_TYPE", 
    "_registerLSOpenTabWebApi", 
    "absolute_import", 
    "actions", 
    "addArenaGUITypeByQueueType", 
    "addQueueTypeToPrbSquadActionName", 
    "addQueueTypeToPrbType", 
    "addSupportedQueues", 
    "canSelectPrbEntity", 
    "checkAbilities", 
    "dependency", 
    "initAdditionalGuiTypes", 
    "registerAdditionalParams", 
    "registerConditionFormatterIcons", 
    "registerDailyQuestDecorationMap", 
    "registerHitDirectionController", 
    "registerIgnoredModeForAutoSelectVehicle", 
    "registerLazyChannelParam", 
    "registerLobbyTooltipsBuilders", 
    "registerPrbInviteHtmlFormatter", 
    "registerReadyVehicleChekers", 
    "registerTeamVoipSupport", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.register_additional_params.ActionTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### last_stand.gui.register_additional_params.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.register_additional_params.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.register_additional_params.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.register_additional_params.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.register_additional_params.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.register_additional_params.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.register_additional_params.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.register_additional_params.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.register_additional_params.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.register_additional_params.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.register_additional_params.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.register_additional_params.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.register_additional_params.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder"
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder"
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.register_additional_params.LSFittingTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.LSHitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addHit"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LSHitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSHitDirectionController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canAcceptInvite", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.register_additional_params.LSTankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.register_additional_params.LS_CM_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.register_additional_params.LastStandEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_LastStandEntity__difficultyLevelCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "_updateEntityType", 
    "_updateVehiclesWatcher", 
    "currentQueueType", 
    "doSelectAction", 
    "fini", 
    "init", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "queue", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity._accountComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine

### last_stand.gui.register_additional_params.LastStandEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Timers and Scheduling

### last_stand.gui.register_additional_params.LastStandEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.register_additional_params.LastStandEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity._updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.register_additional_params.LastStandEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.LastStandEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.LastStandEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.OpenTabWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### last_stand.gui.register_additional_params.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.register_additional_params.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi"
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.register_additional_params.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi"
}

**Additional Topics:** User Interface, Resources and Configuration

### last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.register_additional_params.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.register_additional_params.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### last_stand.gui.register_additional_params._registerLSOpenTabWebApi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.addArenaGUITypeByQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, arenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.addQueueTypeToPrbSquadActionName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbSquadActionName, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.addQueueTypeToPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.addSupportedQueues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbEntity, canSelectPrbEntityFun, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.register_additional_params.canSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.register_additional_params.checkAbilities

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.initAdditionalGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.registerAdditionalParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.registerConditionFormatterIcons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.registerDailyQuestDecorationMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.register_additional_params.registerHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.register_additional_params.registerIgnoredModeForAutoSelectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.register_additional_params.registerLazyChannelParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extChannelConst, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.registerLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.registerPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, formatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### last_stand.gui.register_additional_params.registerReadyVehicleChekers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, listCheckerFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.register_additional_params.registerTeamVoipSupport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.register_additional_params.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.register_additional_params.LSFittingTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LS_CM_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.LastStandEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity.fini (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._doQueue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_PROPERTY** -> last_stand.gui.register_additional_params.LastStandEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_PROPERTY** -> last_stand.gui.register_additional_params.LastStandEntity._accountComponent (Runtime property descriptor)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity.queue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity.init (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LastStandEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.register_additional_params - **IMPORTS** -> last_stand.gui.shared.gui_items.items_actions.actions (Runtime module namespace reference)
- last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer - **INHERITS** -> last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- last_stand.gui.register_additional_params.ActionTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSConsumableTooltipBuilder._getSlotItem (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getVehicle (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- last_stand.gui.register_additional_params.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.OpenTabWebApi.last_stand (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.OpenTabWebApi.getHandlers (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.OpenTabWebApi.resource_well (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.OpenTabWebApi.open_bundle (Runtime class dictionary)
- last_stand.gui.register_additional_params.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.register_additional_params.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.register_additional_params.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.register_additional_params.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSHitDirectionController - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSHitDirectionController - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSHitDirectionController.addHit (Runtime class dictionary)
- last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)