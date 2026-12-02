# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter
- **Objects:** 210
- **Updated:** 2026-12-02 11:12:18

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "CustomizationEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "ItemTags", 
    "REQ_CRITERIA", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "isVehicleUnavailable", 
    "server_settings"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Hangar and Garage, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationEntrySubPresenter__customizationService", 
    "_CustomizationEntrySubPresenter__itemsCache", 
    "_CustomizationEntrySubPresenter__lobbyContext", 
    "_CustomizationEntrySubPresenter__onCameraEnabledChange", 
    "_CustomizationEntrySubPresenter__onPlatoonMembersUpdate", 
    "_CustomizationEntrySubPresenter__onPrbEntitySwitched", 
    "_CustomizationEntrySubPresenter__onServerSettingChanged", 
    "_CustomizationEntrySubPresenter__platoonCtrl", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Camera and View, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** User Interface, Hangar and Garage, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Hangar and Garage, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Hangar and Garage, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ItemTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Logic, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Ballistics and Shells, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.isVehicleUnavailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)