# grinch.gui.impl.lobby.page.lobby_header

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.impl.lobby.page.lobby_header
- **Objects:** 11
- **Updated:** 2026-12-02 11:00:30

## Objects

### grinch.gui.impl.lobby.page.lobby_header

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/page/lobby_header.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "GrinchLobbyHeader", 
    "LobbyHeader", 
    "R", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader"
}

**Additional Topics:** User Interface, Entities and Components

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getPopOverLayer", 
    "_onLoading", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Entities and Components

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Vehicle Customization

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### grinch.gui.impl.lobby.page.lobby_header.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

## Relationships

- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader - **INHERITS** -> gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader - **DECLARES_METHOD** -> grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader._getChildComponents (Runtime class dictionary)