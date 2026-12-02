# gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages
- **Objects:** 29
- **Updated:** 2026-12-02 11:02:38

## Objects

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/wot_plus/wot_plus_browser_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "R", 
    "VEHICLE_RENTAL_SOUND_SPACE", 
    "VehicleRentalView", 
    "WOT_PLUS_INFO_SOUND_SPACE", 
    "WWISE", 
    "WebView", 
    "WotPlusInfoView", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.R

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

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VEHICLE_RENTAL_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WOT_PLUS_INFO_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__handleBrowserClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__loadBrowserAS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__updateSkipEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skipEscape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.getBackUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onCloseBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.webHandlersReplacements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WotPlusInfoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WotPlusInfoView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.getBackUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)