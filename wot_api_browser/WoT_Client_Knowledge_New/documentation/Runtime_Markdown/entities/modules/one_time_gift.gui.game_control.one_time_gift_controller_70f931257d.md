# one_time_gift.gui.game_control.one_time_gift_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/one_time_gift.gui.game_control.one_time_gift_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:09

## Objects

### one_time_gift.gui.game_control.one_time_gift_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "BattleReplay", 
    "BranchListType", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "FUNCTIONAL_FLAG", 
    "GUI_NATIONS", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOneTimeGiftController", 
    "ISeniorityAwardsController", 
    "ISettingsCore", 
    "MAX_OTG_VEH_LEVEL", 
    "Notifiable", 
    "OTGEvent", 
    "OTG_ERROR_CODES", 
    "OTG_GAME_PARAMS_KEY", 
    "OTG_LOCK_SOURCE_NAME", 
    "OneTimeGiftConfig", 
    "OneTimeGiftController", 
    "OneTimeGiftStateMachine", 
    "OrderedDict", 
    "REQ_CRITERIA", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "SYS_MESSAGE_TYPE", 
    "SimpleNotifier", 
    "StringEvent", 
    "TRAINING_FLAGS", 
    "TechTreeBranch", 
    "UI_STORAGE_KEYS", 
    "WDRRewardHelper", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_messengerEvents", 
    "g_techTreeDP", 
    "getOneTimeGiftBranchesCfg", 
    "getWDRSeniorityAwardsEventBanner", 
    "lockNotificationManager", 
    "logging", 
    "nations", 
    "nextTick", 
    "one_time_gift_token", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.BranchListType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.BranchListType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.Event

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

### one_time_gift.gui.game_control.one_time_gift_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager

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

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### one_time_gift.gui.game_control.one_time_gift_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener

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

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache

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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext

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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable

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

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.OTGEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OTG_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "_OneTimeGiftController__areBaseRewardsReceived", 
    "_OneTimeGiftController__areWDRRewardsReceived", 
    "_OneTimeGiftController__c11nService", 
    "_OneTimeGiftController__getAccountCreationTime", 
    "_OneTimeGiftController__getBranchSets", 
    "_OneTimeGiftController__getBranches", 
    "_OneTimeGiftController__getEntryPointTimerDelta", 
    "_OneTimeGiftController__getRewardNotificationDelta", 
    "_OneTimeGiftController__groupAndSortBranches", 
    "_OneTimeGiftController__hasOTGToken", 
    "_OneTimeGiftController__isCustomizationState", 
    "_OneTimeGiftController__itemsCache", 
    "_OneTimeGiftController__lobbyContext", 
    "_OneTimeGiftController__onC11nVisibilityChanged", 
    "_OneTimeGiftController__onChatMessageReceived", 
    "_OneTimeGiftController__onServerSettingsChanged", 
    "_OneTimeGiftController__onTokensUpdated", 
    "_OneTimeGiftController__readBranchesFromConfig", 
    "_OneTimeGiftController__resetTimer", 
    "_OneTimeGiftController__seniorityAwardsCtrl", 
    "_OneTimeGiftController__settingsCore", 
    "_OneTimeGiftController__startStateMachine", 
    "_OneTimeGiftController__timerUpdate", 
    "_OneTimeGiftController__updateOTGSettings", 
    "_OneTimeGiftController__validateBranchToReceive", 
    "_getCallbacks", 
    "_getEvents", 
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "fini", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "init", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onEntryPointClicked", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onShowInfoClicked", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onViewError"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "one_time_gift.skeletons.gui.game_control.IOneTimeGiftController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranchSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (branches)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__hasOTGToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mapping)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__isCustomizationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__startStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__updateOTGSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict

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

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.SENIORITY_AWARDS_RECEIVED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SeniorityAwards2026

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier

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

### one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.StringEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TRAINING_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4202496

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TechTreeBranch(branchId, vehCDs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branchId", 
    "vehCDs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TechTreeBranch object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TechTreeBranch object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.branchId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.vehCDs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WDRRewardHelper__exitWDRFlow", 
    "_WDRRewardHelper__onWDRBranchReceived", 
    "_WDRRewardHelper__onWDRBranchRequestError", 
    "_WDRRewardHelper__onWDRBranchSelectionClosed", 
    "_WDRRewardHelper__onWDRCompensationRequestError", 
    "_WDRRewardHelper__onWDRCompensationScreenClosed", 
    "_WDRRewardHelper__otgCtrl", 
    "_WDRRewardHelper__processWDRBranchSelection", 
    "_WDRRewardHelper__processWDRCompensation", 
    "_WDRRewardHelper__requestWDRCompensation", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__exitWDRFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.game_control.one_time_gift_controller._logger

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

### one_time_gift.gui.game_control.one_time_gift_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.getOneTimeGiftBranchesCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.getWDRSeniorityAwardsEventBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### one_time_gift.gui.game_control.one_time_gift_controller.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.one_time_gift_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.one_time_gift_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.config (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.keys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iteritems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.pop (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.move_to_end (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.popitem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.copy (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iterkeys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.fromkeys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.setdefault (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.items (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.values (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.itervalues (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **INHERITS** -> one_time_gift.skeletons.gui.game_control.IOneTimeGiftController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__resetTimer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__updateOTGSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__startStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerRemoved (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__isCustomizationState (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__timerUpdate (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranchSets (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onTokensUpdated (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerStateChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomeNonPlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onLobbyInited (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__hasOTGToken (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.buyItems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.createCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyles (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPaints (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.sellItem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.OTGEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getListeners (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._subscribe (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.branchId (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._make (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._replace (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._asdict (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.vehCDs (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__exitWDRFlow (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper.process (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.BranchListType - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.items (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.StringEvent - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.StringEvent.token (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isReady (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.packSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getSetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.storages (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.options (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> one_time_gift_common.one_time_gift_token (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.startNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificators (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.clearNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.stopNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.Event - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.Event.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller - **IMPORTS** -> nations (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.EventManager.hasAnyListener (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventManager.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.EventManager.register (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig - **INHERITS** -> one_time_gift.helpers.server_settings.OneTimeGiftConfig (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.asDict (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.defaults (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.replace (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OTG_ERROR_CODES - **INHERITS** -> __builtin__.object (Runtime class __bases__)