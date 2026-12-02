# gui.impl.lobby.hangar.presenters.teaser_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.teaser_presenter
- **Objects:** 79
- **Updated:** 2026-12-02 11:12:14

## Objects

### gui.impl.lobby.hangar.presenters.teaser_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "IPromoController", 
    "IPromoLogger", 
    "ImageHelper", 
    "PROMO_SOUNDS", 
    "PromoLogActions", 
    "SoundGroups", 
    "TeaserModel", 
    "TeaserPresenter", 
    "Type", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getTextureLinkByID", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.GF_RES_PROTOCOL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Networking and Protocols

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Security and Validation

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.getMemoryTexturePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.removeTextureFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (textureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.requestImageByUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.teaser_presenter.PROMO_SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "INFO_TEASER", 
    "SALE_TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.PromoLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getFinishTime", 
    "getImage", 
    "getIsVideo", 
    "getPostCounter", 
    "getText", 
    "getType", 
    "onClick", 
    "onClose", 
    "setDescription", 
    "setFinishTime", 
    "setImage", 
    "setIsVideo", 
    "setPostCounter", 
    "setText", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getIsVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getPostCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setIsVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setPostCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onImageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedTeaserID, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, showCallback, closeCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, promoCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NEWS", 
    "NONE", 
    "SHOPPROMO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.Type._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.Type"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.getTextureLinkByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.teaser_presenter.partial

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.teaser_presenter.PromoLogActions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showPromo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getPromoCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showFieldPost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.teaser_presenter.GF_RES_PROTOCOL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.PROMO_SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.removeTextureFromMemory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setPostCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getText (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getPostCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setIsVideo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setImage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setText (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getIsVideo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getImage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.Type - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.Type - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.teaser_presenter.Type._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter - **IMPORTS** -> SoundGroups (Runtime module namespace reference)