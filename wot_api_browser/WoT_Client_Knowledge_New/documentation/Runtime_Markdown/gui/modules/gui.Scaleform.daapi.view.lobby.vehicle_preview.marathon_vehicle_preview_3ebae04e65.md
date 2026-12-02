# gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview
- **Objects:** 54
- **Updated:** 2026-12-02 11:02:33

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/marathon_vehicle_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IMarathonEventsController", 
    "ItemPackTypeGroup", 
    "MarathonVehiclePreview", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "absolute_import", 
    "dependency", 
    "showMissionsMarathon", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MarathonVehiclePreview__marathonCtrl", 
    "_onRegisterFlashComponent", 
    "_processBackClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onCompareClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.showMissionsMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.MarathonVehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.marathon_vehicle_preview.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)