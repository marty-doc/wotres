# story_mode.gui.shared.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.shared.utils
- **Objects:** 64
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.gui.shared.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/shared/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AsyncEvent", 
    "AwardsPacker", 
    "EntityState", 
    "IAppLoader", 
    "POP_UP_CRITERIA", 
    "RewardModel", 
    "StoryModeBonusesAwardsComposer", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "formatAndFillRewards", 
    "getImgPath", 
    "getRewardList", 
    "getSMFormattersMap", 
    "getTasksCount", 
    "missionsSchema", 
    "typing", 
    "viewitems", 
    "waitForLobby", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.utils.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.utils.AwardsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.AwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.AwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.AwardsPacker.getFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.EntityState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CREATED", 
    "CREATING", 
    "DISPOSED", 
    "DISPOSING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### story_mode.gui.shared.utils.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.shared.utils.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.POP_UP_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.RewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIconType", 
    "getName", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "icon", 
    "setName", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.getIconType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.RewardModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_bonusesSortFunction", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._bonusesSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.shared.utils.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.utils.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.shared.utils.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.shared.utils.formatAndFillRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, rewardsModel, idGenerator, bonusCache, maxBonusesInView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.getImgPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.utils.getRewardList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.utils.getSMFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.getTasksCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progressInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.shared.utils.waitForLobby

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.shared.utils.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.shared.utils.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.AwardsPacker - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AwardsPacker.getFormatters (Runtime class dictionary)
- story_mode.gui.shared.utils.AwardsPacker - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AwardsPacker.format (Runtime class dictionary)
- story_mode.gui.shared.utils.AwardsPacker - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._bonusesSortFunction (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonuses (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonus (Runtime class dictionary)
- story_mode.gui.shared.utils.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.shared.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.shared.utils.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent.set (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent.clear (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent._cancel (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent.is_set (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent.destroy (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent - **DECLARES_METHOD** -> story_mode.gui.shared.utils.AsyncEvent.wait (Runtime class dictionary)
- story_mode.gui.shared.utils.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.shared.utils.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.shared.utils.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.shared.utils.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.shared.utils.EntityState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.shared.utils.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.shared.utils.RewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.getTooltipId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.setValue (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.setName (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.getName (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.getTooltipContentId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.getValue (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.setTooltipId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.setTooltipContentId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel.getIconType (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_METHOD** -> story_mode.gui.shared.utils.RewardModel._initialize (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel - **DECLARES_PROPERTY** -> story_mode.gui.shared.utils.RewardModel.icon (Runtime property descriptor)
- story_mode.gui.shared.utils.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.shared.utils.IAppLoader.destroyBattle (Runtime class dictionary)