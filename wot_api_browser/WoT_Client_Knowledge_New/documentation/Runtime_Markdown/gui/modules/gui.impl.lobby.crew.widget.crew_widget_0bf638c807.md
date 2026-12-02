# gui.impl.lobby.crew.widget.crew_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.widget.crew_widget
- **Objects:** 350
- **Updated:** 2026-12-02 11:11:39

## Objects

### gui.impl.lobby.crew.widget.crew_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/widget/crew_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "AccountSettings", 
    "BackportContextMenuWindow", 
    "BackportPopOverContent", 
    "BuildedMessage", 
    "ButtonType", 
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CREW_BOOKS_VIEWED", 
    "CrewConstants", 
    "CrewHeaderTooltipView", 
    "CrewWidget", 
    "CrewWidgetModel", 
    "CrewWidgetSlotModel", 
    "DOG", 
    "EmptySkillTooltip", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "Generator", 
    "IAppLoader", 
    "IGlobalListener", 
    "IItemsCache", 
    "IWotPlusController", 
    "IdleCrewBonusEnum", 
    "MAX_SKILL_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "NamedTuple", 
    "OrderedDict", 
    "PyResAccessor", 
    "QuickTrainingCrewWidget", 
    "R", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillLvlFormatter", 
    "SkillsTrainingCrewWidget", 
    "SlotSizeMode", 
    "SystemMessages", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "Tankman", 
    "ToggleState", 
    "TooltipConstants", 
    "VEHICLE_TAGS", 
    "VIEW_ALIAS", 
    "VehicleTmenXPAccelerator", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "chain", 
    "checkForTags", 
    "createBackportTooltipContent", 
    "createContextMenuData", 
    "createPopOverData", 
    "crewBooksViewedCache", 
    "decorators", 
    "dependency", 
    "descriptor", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getIconResourceName", 
    "getLessMasteredIDX", 
    "getLowEfficiencyCrew", 
    "getSkillsLevelsForXp", 
    "getTankmanSkill", 
    "getTmanNewSkillCount", 
    "int2roman", 
    "isTagsSetOk", 
    "renewableSubscriptionsConfigSchema", 
    "setTmanBonusSkillsModel", 
    "setTmanMajorSkillsModel", 
    "setTmanSkillsModel", 
    "sortTankmanRoles", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BuildedMessage(text, iconFrom, iconTo, vehFromCD, vehToCD)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconFrom", 
    "iconTo", 
    "text", 
    "vehFromCD", 
    "vehToCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BuildedMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BuildedMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconFrom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconTo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehFromCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehToCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCELERATEDTRAINING", 
    "CREWBOOKS", 
    "CREWOPERATIONS", 
    "WOTPLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ButtonType"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CONTEXT_MENU_HANDLER_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.CrewConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idleCrewBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "DEFAULT_SLOT_MODE", 
    "LAYOUT_DYN_ACCESSOR", 
    "PREBATTLE_TYPE_TO_SLOT_MODE", 
    "_CrewWidget__buildConfirmationMessage", 
    "_CrewWidget__checkDog", 
    "_CrewWidget__checkIsTankmanUpdated", 
    "_CrewWidget__currentSlotIdx", 
    "_CrewWidget__currentTankman", 
    "_CrewWidget__currentVehicle", 
    "_CrewWidget__currentViewID", 
    "_CrewWidget__fillSlotsList", 
    "_CrewWidget__fillVehicleInfo", 
    "_CrewWidget__findTmanData", 
    "_CrewWidget__getIdleCrewState", 
    "_CrewWidget__getSlotIdxByTankmanID", 
    "_CrewWidget__idleCrewXPUpdated", 
    "_CrewWidget__isButtonBarVisible", 
    "_CrewWidget__onAccelerateCrewTrainingConfirmed", 
    "_CrewWidget__onAcceleratedTrainingClick", 
    "_CrewWidget__onAccountSettingsChanging", 
    "_CrewWidget__onCacheResync", 
    "_CrewWidget__onChangeCrewClick", 
    "_CrewWidget__onCrewBooksClick", 
    "_CrewWidget__onDogMoreInfoClick", 
    "_CrewWidget__onVehicleDossierUpdate", 
    "_CrewWidget__onWotPlusClick", 
    "_CrewWidget__previousViewID", 
    "_CrewWidget__setSlotMode", 
    "_CrewWidget__toolTipMgr", 
    "_CrewWidget__updateCrewBooksAmount", 
    "_CrewWidget__updateCrewBooksDiscount", 
    "_CrewWidget__updateTankmen", 
    "_CrewWidget__updateWidgetModel", 
    "_CrewWidget__updateWidgetModelByTankman", 
    "_CrewWidget__updateWidgetModelByVehicle", 
    "_CrewWidget__updateWotPlusButtonModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillTankmanModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getContextMenuType", 
    "_getEvents", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "appLoader", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "currentViewID", 
    "getSlotIdxByTankmanID", 
    "getWidgetData", 
    "itemsCache", 
    "onChangeCrewClick", 
    "onPrbEntitySwitched", 
    "onSlotClick", 
    "onSlotTrySelect", 
    "setCurrentViewID", 
    "updateDisableState", 
    "updateSlotIdx", 
    "updateTankmanId", 
    "updateVehicleInvID", 
    "updateVmSlotsData", 
    "viewModel", 
    "wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkDog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkIsTankmanUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillSlotsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlotsList, lessMastered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__findTmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getSlotIdxByTankmanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAcceleratedTrainingClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onChangeCrewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCrewBooksClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onVehicleDossierUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onWotPlusClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__setSlotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmCrewBooks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmCrewBooks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWotPlusButtonModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmWotPlusButton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._fillTankmanModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getContextMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getLastSkillLevelFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSkillLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getTankmanSkillProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._updateButtonsBar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.currentViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getSlotIdxByTankmanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.setCurrentViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateDisableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVmSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlotsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "buttonsBar", 
    "getButtonsBarType", 
    "getCurrentLayoutID", 
    "getHasDog", 
    "getIsCrewLocked", 
    "getIsDisabled", 
    "getNation", 
    "getPreviousLayoutID", 
    "getSelectedSlotIdx", 
    "getSlotSizeMode", 
    "getSlots", 
    "getSlotsType", 
    "getVehicleName", 
    "getVehicleType", 
    "onChangeCrewClick", 
    "onDogMoreInfoClick", 
    "onSlotClick", 
    "setCurrentLayoutID", 
    "setHasDog", 
    "setIsCrewLocked", 
    "setIsDisabled", 
    "setNation", 
    "setPreviousLayoutID", 
    "setSelectedSlotIdx", 
    "setSlotSizeMode", 
    "setSlots", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.buttonsBar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getButtonsBarType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getCurrentLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getHasDog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsCrewLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getPreviousLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSelectedSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotSizeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setCurrentLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setHasDog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsCrewLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setPreviousLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSelectedSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlotSizeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getRoles", 
    "getRolesType", 
    "getSlotIdx", 
    "getTankmanType", 
    "setRoles", 
    "setSlotIdx", 
    "tankman"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRolesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getTankmanType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.DOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_skillIndex", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.widget.crew_widget.Generator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Iterator"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Generator._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Generator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVEONANOTHERVEHICLE", 
    "ACTIVEONCURRENTVEHICLE", 
    "DISABLED", 
    "ENABLED", 
    "INCOMPATIBLEWITHCURRENTVEHICLE", 
    "INVISIBLE", 
    "POSTPROGRESSIONREACHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_QuickTrainingCrewWidget__updatePossibleSkillsEfficiency", 
    "_QuickTrainingCrewWidget__updatePossibleSkillsViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cachePossibleSkillsEfficiency", 
    "_cachePossibleSkillsLevels", 
    "_finalize", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "clearPossibleSkillsLevelCache", 
    "updatePossibleSkillsLevel", 
    "updateVmSlotsData"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getLastSkillLevelFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSkillLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getTankmanSkillProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._onSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._updateButtonsBar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updatePossibleSkillsLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, possibleSkillsLevels, skillsEffLevels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updateVmSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlotsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.R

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

### gui.impl.lobby.crew.widget.crew_widget.SKILL_EFFICIENCY_UNTRAINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formatLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formattedSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.intSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.isSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.lvlCostXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.makeRealLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.realSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.residualXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.roundLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (realNumber, ndig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillTankmanModel", 
    "updateSelectedSkills"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget._fillTankmanModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget.updateSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman, selectedSkills, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.ToggleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DISABLED", 
    "HIDDEN", 
    "OFF", 
    "ON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.ToggleState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ToggleState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.TooltipConstants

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.TooltipConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.VIEW_ALIAS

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

### gui.impl.lobby.crew.widget.crew_widget.ViewFlags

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

### gui.impl.lobby.crew.widget.crew_widget.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewFlags"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl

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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings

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

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_widget.createPopOverData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.widget.crew_widget.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_widget.getLessMasteredIDX

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.getLowEfficiencyCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.getSkillsLevelsForXp

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.getTmanNewSkillCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.isTagsSetOk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_widget.setTmanBonusSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.setTmanMajorSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.setTmanSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.sortTankmanRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roles, rolesOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_widget.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_widget.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ButtonType - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.num (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.values (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.items (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.length (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRolesType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.ROLES (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Generator - **INHERITS** -> typing.Iterator (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.Generator - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.Generator._gorg (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehFromCD (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._make (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.text (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._replace (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconTo (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehToCD (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconFrom (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **INHERITS** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updatePossibleSkillsLevel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ToggleState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ToggleState - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ToggleState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget - **INHERITS** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget._fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget.updateSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.buttonsBar (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setHasDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsCrewLocked (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setPreviousLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getCurrentLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getButtonsBarType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsCrewLocked (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getPreviousLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getHasDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlotSizeMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSelectedSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSelectedSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setCurrentLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotSizeMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onDogMoreInfoClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkIsTankmanUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getSlotIdxByTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCrewBooksClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateDisableState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAcceleratedTrainingClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksAmount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onWotPlusClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__buildConfirmationMessage (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWotPlusButtonModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.currentViewID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__findTmanData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getSlotIdxByTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.setCurrentViewID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget.LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillSlotsList (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getIdleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__idleCrewXPUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__setSlotMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getContextMenuType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onVehicleDossierUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SlotSizeMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SlotSizeMode - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.SlotSizeMode._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._successHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._errorHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.chain - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.chain - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_widget.chain.next (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)