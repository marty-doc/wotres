# gui.impl.lobby.vehicle_compare.skills_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.skills_panel
- **Objects:** 97
- **Updated:** 2026-12-02 11:14:04

## Objects

### gui.impl.lobby.vehicle_compare.skills_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/skills_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CompareSkillsPanelView", 
    "CompareSkillsPanelViewModel", 
    "IAppLoader", 
    "IGuiLoader", 
    "ModelProps", 
    "R", 
    "SKILL_INDICES_ORDERED", 
    "SkillSimpleModel", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipConstants", 
    "VehCmpSkillsTooltip", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "cmp_helpers", 
    "compareIconGetter", 
    "compareLevelGetter", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "getRoleBySkillName", 
    "propsGetters", 
    "showSkillSelectWindow", 
    "skillSimpleModelSetup", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_CompareSkillsPanelView__appLoader", 
    "_CompareSkillsPanelView__cmpConf", 
    "_CompareSkillsPanelView__guiLoader", 
    "_CompareSkillsPanelView__onClick", 
    "_CompareSkillsPanelView__onReset", 
    "_CompareSkillsPanelView__toolTipMgr", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "onCrewSkillUpdated", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._CompareSkillsPanelView__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._CompareSkillsPanelView__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.onCrewSkillUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getSkills", 
    "getSkillsType", 
    "onClick", 
    "onReset", 
    "setSkills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.vehicle_compare.skills_panel.ModelProps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "ICON_NAME", 
    "IS_IRRELEVANT", 
    "IS_ZERO", 
    "LEVEL", 
    "NAME", 
    "ROLE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getLevel", 
    "getName", 
    "getRoleName", 
    "setIconName", 
    "setLevel", 
    "setName", 
    "setRoleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getRoleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setRoleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.skills_panel.compareIconGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.compareLevelGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, skillName, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.getRoleBySkillName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.skills_panel.showSkillSelectWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.vehicle_compare.skills_panel.skillSimpleModelSetup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ModelProps - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.setSkills (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.getSkills (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelViewModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.VehCmpSkillsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.skills_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.skills_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getRoleName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.setRoleName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.SkillSimpleModel.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.onCrewSkillUpdated (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._CompareSkillsPanelView__onClick (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._CompareSkillsPanelView__onReset (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.skills_panel.CompareSkillsPanelView._getEvents (Runtime class dictionary)