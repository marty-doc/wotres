# last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser
- **Objects:** 12
- **Updated:** 2026-12-02 11:21:26

## Objects

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/hangar/extension_browser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ABOUT_GAME_MODE_ENTER", 
    "ABOUT_GAME_MODE_EXIT", 
    "ExtensionBrowser", 
    "WebViewTransparent", 
    "absolute_import", 
    "playSound"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ABOUT_GAME_MODE_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_about_event_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ABOUT_GAME_MODE_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_about_event_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_dispose", 
    "_needToBeDisposed", 
    "_populate", 
    "onEscapePress", 
    "setParentWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._needToBeDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._needToBeDisposed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.onEscapePress (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.setParentWindow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser._dispose (Runtime class dictionary)