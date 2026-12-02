# story_mode.gui.scaleform.daapi.view.battle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.battle
- **Objects:** 33
- **Updated:** 2026-12-02 11:23:00

## Objects

### story_mode.gui.scaleform.daapi.view.battle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "ComponentSettings", 
    "ConditionalStoryModeViewSettings", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "SMConsumablesPanel", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_StoryModeBattlePackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "consumables_panel", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "markers_components", 
    "shared"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### story_mode.gui.scaleform.daapi.view.battle.ComponentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.ConditionalStoryModeViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ComponentSettings"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.EVENT_BUS_SCOPE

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

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getActiveItemGlowType", 
    "_isNormalDifficultyMission", 
    "_updateEquipmentGlow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._getActiveItemGlowType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._isNormalDifficultyMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._updateEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS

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

### story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS"
}

### story_mode.gui.scaleform.daapi.view.battle.WindowLayer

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

### story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_loadPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler._loadPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.battle.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.battle.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.battle.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- story_mode.gui.scaleform.daapi.view.battle - **IMPORTS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._getActiveItemGlowType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._isNormalDifficultyMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.ConditionalStoryModeViewSettings - **INHERITS** -> gui.Scaleform.framework.ComponentSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getScope (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadView (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.fini (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.setApp (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.init (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle - **IMPORTS** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler._loadPage (Runtime class dictionary)