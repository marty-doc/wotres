# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view
- **Objects:** 140
- **Updated:** 2026-12-02 11:02:31

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "CrewTabInject", 
    "CrewTabModel", 
    "CrewTabView", 
    "DOG", 
    "EmptySkillTooltip", 
    "IAppLoader", 
    "IItemsCache", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LOG_DEBUG_DEV", 
    "OFFER_CHANGED_EVENT", 
    "PreviewTankman", 
    "R", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TankmanPreviewModel", 
    "TooltipConstants", 
    "VehiclePreviewCrewTabInjectMeta", 
    "ViewEvent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "createAndLoadBackportTooltipWindow", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "first", 
    "g_currentPreviewVehicle", 
    "getCrewPreviewTitle", 
    "getCustomHeader", 
    "getPreviewCrewMemberArgs", 
    "getRoleBySkillName", 
    "isValidCrewForVehicle", 
    "setTmanSkillsModel", 
    "sortCrew", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView", 
    "updateInjectData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewCrewTabInjectMeta.VehiclePreviewCrewTabInjectMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject.updateInjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, vehicleItems, crewItemPack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getHasDog", 
    "getHeaderModelType", 
    "getIsLockedCrew", 
    "getNation", 
    "getTankmen", 
    "getTankmenType", 
    "headerModel", 
    "setHasDog", 
    "setIsLockedCrew", 
    "setNation", 
    "setTankmen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getHasDog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getHeaderModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getIsLockedCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getTankmenType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.headerModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setHasDog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setIsLockedCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_CrewTabView__appLoader", 
    "_CrewTabView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_crew", 
    "_crewItemPack", 
    "_fillExtraInfo", 
    "_fillTankmen", 
    "_fillViewModel", 
    "_finalize", 
    "_getListeners", 
    "_getVehicle", 
    "_isCustomCrew", 
    "_onLoading", 
    "_onOfferChanged", 
    "_subscribe", 
    "_title", 
    "_toolTipMgr", 
    "_unsubscribe", 
    "_update", 
    "_vehicle", 
    "createToolTip", 
    "createToolTipContent", 
    "updateData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewStr, vehicleItems, crewItemPack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.DOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip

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

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader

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

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ItemPackTypeGroup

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.OFFER_CHANGED_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offerChanged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_previewData", 
    "backportSkillList", 
    "bigIconPath", 
    "extensionLessIcon", 
    "fullUserName", 
    "previewVehicleName"
  ], 
  "bases": [
    "gui.shared.gui_items.Tankman.Tankman"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.backportSkillList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.bigIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.previewVehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getName", 
    "getRoles", 
    "getRolesType", 
    "getSkillsType", 
    "getSlotIdx", 
    "setIcon", 
    "setName", 
    "setRoles", 
    "setSlotIdx", 
    "skills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getRolesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.VehiclePreviewCrewTabInjectMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.bbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.contentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.decoratorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.hasArgument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.mouse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.targetViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.createAndLoadBackportTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.getCrewPreviewTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (title, itemCrew)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.getCustomHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customCrew)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.getPreviewCrewMemberArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isCustom, slotIdx, tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.getRoleBySkillName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.isValidCrewForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenItems, roles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.setTmanSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.sortCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItems, crewRoles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **INHERITS** -> gui.shared.gui_items.Tankman.Tankman (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.previewVehicleName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.backportSkillList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.bigIconPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.PreviewTankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getTankmenType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setHasDog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getIsLockedCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.headerModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.setIsLockedCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getHeaderModelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel.getHasDog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.VehiclePreviewCrewTabInjectMeta - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.direction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.getArgument (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.contentID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.decoratorID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.bbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.isOn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.hasArgument (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.eventType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.mouse (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewEvent.targetViewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillExtraInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._fillViewModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView._subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabView.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getRolesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getSkillsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.getRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel.setIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TankmanPreviewModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewCrewTabInjectMeta.VehiclePreviewCrewTabInjectMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject.updateInjectData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.CrewTabInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_view.TooltipConstants._initialize (Runtime class dictionary)