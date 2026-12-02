# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay
- **Objects:** 9
- **Updated:** 2026-12-02 11:01:19

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_browser_overlay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BrowserInViewComponent", 
    "EventBoardsBrowserOverlay", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BrowserInViewComponent__loadBrowser", 
    "_BrowserInViewComponent__showBrowser", 
    "_onRegisterFlashComponent", 
    "browserCtrl", 
    "setUrl", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserInViewComponentMeta.BrowserInViewComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.setUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setOpener"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component.BrowserInViewComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay.setOpener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component.BrowserInViewComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay.setOpener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.BrowserInViewComponentMeta.BrowserInViewComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.setUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__loadBrowser (Runtime class dictionary)