# gui.impl.lobby.achievements.achievements_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.achievements.achievements_main_view
- **Objects:** 92
- **Updated:** 2026-12-02 11:10:26

## Objects

### gui.impl.lobby.achievements.achievements_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/achievements_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AchievementMainView", 
    "AchievementsMainViewModel", 
    "AchievementsViewCtx", 
    "AchievementsViews", 
    "BaseAchievementView", 
    "EVENT_BUS_SCOPE", 
    "R", 
    "SubModelPresenter", 
    "VIEW_ALIAS", 
    "ViewImpl", 
    "ViewSettings", 
    "_PresentersMap", 
    "_SubModelInfo", 
    "events", 
    "g_eventBus", 
    "namedtuple", 
    "partial", 
    "typing", 
    "uniprof", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_AchievementMainView__contentPresentersMap", 
    "_AchievementMainView__regionName", 
    "_AchievementMainView__registerSubModels", 
    "_AchievementMainView__switchSubView", 
    "_AchievementMainView__switchSubViewEventHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onClose", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__registerSubModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubViewEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "achievementsModel", 
    "getAchievementsModelType", 
    "getIsOtherPlayer", 
    "getSummaryModelType", 
    "getViewType", 
    "onClose", 
    "setIsOtherPlayer", 
    "setViewType", 
    "summaryModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.achievementsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getAchievementsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getIsOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getSummaryModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setIsOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.summaryModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AchievementsViewCtx(menuName, userID, closeCallback)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "closeCallback", 
    "menuName", 
    "userID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AchievementsViewCtx object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AchievementsViewCtx object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.closeCallback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.menuName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.userID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "SUMMARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_ctx", 
    "_finalize", 
    "_getEvents", 
    "_onClose", 
    "currentPresenter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PresentersMap__loadAchievements", 
    "_PresentersMap__loadSummary", 
    "_PresentersMap__makeSubModel", 
    "_PresentersMap__tryToLoadPresenter", 
    "clear", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__makeSubModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__tryToLoadPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SubModelInfo(ID, presenter, canBeLoaded)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "canBeLoaded", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SubModelInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SubModelInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.canBeLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.achievements_main_view.partial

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.achievements.achievements_main_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._onClose (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._getEvents (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getSummaryModelType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.summaryModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getViewType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getAchievementsModelType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setViewType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.achievementsModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadSummary (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.menuName (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._make (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.userID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.closeCallback (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **INHERITS** -> gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onClose (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubViewEventHandler (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__registerSubModels (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubView (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.canBeLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.achievements_main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViews - **DECLARES_METHOD** -> gui.impl.lobby.achievements.achievements_main_view.AchievementsViews._member_type_ (Runtime class dictionary)