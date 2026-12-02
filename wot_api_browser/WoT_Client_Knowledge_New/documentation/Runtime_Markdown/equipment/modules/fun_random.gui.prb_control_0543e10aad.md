# fun_random.gui.prb_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control
- **Objects:** 49
- **Updated:** 2026-12-02 10:59:49

## Objects

### fun_random.gui.prb_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "FunAssetPacksMixin", 
    "FunBattleResultStatsCtrl", 
    "FunPrbInviteHtmlTextFormatter", 
    "FunRandomProgressionTooltipView", 
    "FunRandomStorage", 
    "ModeSelectorTooltipsConstants", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "absolute_import", 
    "entities", 
    "formatters", 
    "makeQueueName", 
    "registerBattleResultStatsCtrl", 
    "registerFunRandomOthersPrbParams", 
    "registerModeNameKwargsGetterByBonusType", 
    "registerModeNameKwargsGetterByPrb", 
    "registerModeNameKwargsGetterByQueue", 
    "registerModeSelectorTooltips", 
    "registerPrbInviteHtmlFormatter", 
    "registerPrbStorage", 
    "registerPrebattleConditionIconGetter", 
    "storages"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunPrbInviteHtmlTextFormatter__getDetailedModeName", 
    "_FunPrbInviteHtmlTextFormatter__hasAnyVehicle", 
    "_FunPrbInviteHtmlTextFormatter__itemsCache", 
    "_getTitle", 
    "canAcceptInvite", 
    "getIconPath", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication, Vehicles

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.updateTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite, canAccept, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.FunRandomProgressionTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FunRandomProgressionTooltipView__invalidateAll", 
    "_FunRandomProgressionTooltipView__invalidateTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Timers and Scheduling

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.prb_control.FunRandomProgressionTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### fun_random.gui.prb_control.FunRandomStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunRandomStorage__funRandomController", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.FunRandomStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.FunRandomStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.ModeSelectorTooltipsConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.ModeSelectorTooltipsConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.ModeSelectorTooltipsConstants"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.R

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

### fun_random.gui.prb_control.makeQueueName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.registerBattleResultStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.prb_control.registerFunRandomOthersPrbParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.registerModeNameKwargsGetterByBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, prbModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.registerModeNameKwargsGetterByPrb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, prbModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.registerModeNameKwargsGetterByQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.registerModeSelectorTooltips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (simpleTooltipIds, contentTooltipsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.registerPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, formatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.registerPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.registerPrebattleConditionIconGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, prebattleConditionIconGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.FunBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.FunRandomProgressionTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunRandomProgressionTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunRandomProgressionTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.prb_control.ModeSelectorTooltipsConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.prb_control.ModeSelectorTooltipsConstants - **DECLARES_METHOD** -> fun_random.gui.prb_control.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.prb_control.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control - **IMPORTS** -> fun_random.gui.prb_control.entities (Runtime module namespace reference)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomStorage - **DECLARES_METHOD** -> fun_random.gui.prb_control.FunRandomStorage.isModeSelected (Runtime class dictionary)
- fun_random.gui.prb_control - **IMPORTS** -> fun_random.gui.prb_control.storages (Runtime module namespace reference)
- fun_random.gui.prb_control - **IMPORTS** -> fun_random.gui.prb_control.formatters (Runtime module namespace reference)