# holiday_ops.notification.actions_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.notification.actions_handlers
- **Objects:** 186
- **Updated:** 2026-12-02 11:19:50

## Objects

### holiday_ops.notification.actions_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/notification/actions_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ActionHandler", 
    "FUNCTIONAL_FLAG", 
    "HOGiftMachineAvailableHandler", 
    "HOMarketplaceAvailableHandler", 
    "HOObjects", 
    "HolidayOpsNavigation", 
    "ICustomizationService", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "IPrbListener", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "absolute_import", 
    "createNavigationAction", 
    "dependency", 
    "getInstantlyFlag", 
    "isAcceptableState", 
    "showHangar", 
    "switchHolidayOpsView"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.ActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.ActionHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.ActionHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.ActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.FUNCTIONAL_FLAG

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOGiftMachineAvailableHandler__friendController", 
    "_HOGiftMachineAvailableHandler__gfNotificationController", 
    "_HOGiftMachineAvailableHandler__giftMachineCtrl", 
    "_HOGiftMachineAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOMarketplaceAvailableHandler__friendController", 
    "_HOMarketplaceAvailableHandler__gfNotificationController", 
    "_HOMarketplaceAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### holiday_ops.notification.actions_handlers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### holiday_ops.notification.actions_handlers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Progression and Economy

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.notification.actions_handlers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.notification.actions_handlers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.notification.actions_handlers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.notification.actions_handlers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Progression and Economy

### holiday_ops.notification.actions_handlers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Graphics and Rendering

### holiday_ops.notification.actions_handlers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Graphics and Rendering

### holiday_ops.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Resources and Configuration

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IGFNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGFNotificationsController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGFNotificationsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.canApplyCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.canRedButtonPress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.canSkipAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.getLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.goToBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyCoinVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyingCoinsAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.isGiftMachineBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.machineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.setInRequestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInRequest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### holiday_ops.notification.actions_handlers.IGiftMachineController.setMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IGiftMachineController.updateGiftMachineBusyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBusy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Maps and Environment, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Battle Interface and HUD, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### holiday_ops.notification.actions_handlers.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Resources and Configuration

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Battle Interface and HUD, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, User Interface

### holiday_ops.notification.actions_handlers.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Social Features and Communication

### holiday_ops.notification.actions_handlers.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.createNavigationAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.getInstantlyFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.isAcceptableState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.actions_handlers.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.actions_handlers.switchHolidayOpsView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

## Relationships

- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IPrbListener - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IPrbListener.stopPrbListening (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IPrbListener - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IPrbListener.prbEntity (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IPrbListener - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IPrbListener.prbDispatcher (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IPrbListener - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IPrbListener.startPrbListening (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IGFNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IGFNotificationsController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.actions_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.actions_handlers.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ActionHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ActionHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ActionHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> holiday_ops.notification.actions_handlers.ActionHandler.getNotType (Runtime class dictionary)